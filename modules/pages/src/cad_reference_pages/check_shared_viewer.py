"""Exercise shared Hextra shells without publishing or weakening existing layout tests."""
import argparse
import hashlib
from functools import partial
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import tempfile
import threading
from urllib.parse import urljoin

from playwright.sync_api import sync_playwright


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def native_url(site, base, lane, relative):
    """Resolve the expected raw file independently of the browser."""
    if not (site / "_native-index.json").is_file():
        return base + lane + relative, (site / lane / relative).read_bytes()
    backend, version, path = relative.split("/", 2)
    manifest = json.loads((site / lane / "_native-manifests" / backend / (version + ".json")).read_text())
    record = manifest["files"][path]
    raw = (site / record["object"]).read_bytes()
    assert len(raw) == record["bytes"]
    assert hashlib.sha256(raw).hexdigest() == record["sha256"]
    return base + record["object"], raw


def assert_local_anchors(page):
    missing = page.locator(".reference-markdown").evaluate("""body =>
        [...body.querySelectorAll('a[href^="#"]')].map(a => a.getAttribute('href'))
        .filter(href => href.length > 1 && !document.getElementById(decodeURIComponent(href.slice(1))))""")
    assert not missing, missing


def assert_native_anchor_parity(page, expected):
    known = sorted(set(expected["resolved_excerpt_fragments"]) |
                   set(expected["resolved_full_reference_fragments"]))
    missing = page.locator(".reference-markdown").evaluate("""(body, anchors) =>
        anchors.filter(id => !body.contains(document.getElementById(id)))""", known)
    assert not missing, (page.url, missing)
    unresolved = expected["unresolved_full_reference_fragments"]
    unexpected = page.locator(".reference-markdown").evaluate("""(body, anchors) =>
        anchors.filter(id => body.contains(document.getElementById(id)))""", unresolved)
    assert not unexpected, (page.url, "Unexpected targets for unresolved fragments", unexpected)
    # Compare links as well as target IDs: rendering must not silently drop
    # or redirect the unresolved links from the captured document.
    actual_links = page.locator(".reference-markdown").evaluate("""body =>
        [...new Set([...body.querySelectorAll('a[href^="#"]')]
        .map(a => a.getAttribute('href')).filter(href => href.length > 1)
        .map(href => decodeURIComponent(href.slice(1))))]""")
    expected_links = set(expected["resolved_full_reference_fragments"]) | set(unresolved)
    assert set(actual_links) == expected_links, (
        page.url, "Full native fragment links differ from Goldmark",
        sorted(expected_links - set(actual_links)), sorted(set(actual_links) - expected_links))
    return len(known)


def verify(site, out, *, native_anchor_audit=None, fallback_base=None):
    out.mkdir(parents=True, exist_ok=True)
    results = []
    parity = {}
    with tempfile.TemporaryDirectory() as temp:
        (Path(temp) / "tool.cad.reference").symlink_to(site.resolve(), target_is_directory=True)
        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=temp))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_port}/tool.cad.reference/"
        try:
            with sync_playwright() as pw:
                browser = pw.chromium.launch()
                if fallback_base is not None:
                    # Production entries provide a real build-commit URL. The
                    # qualification uses a synthetic URL and verifies its exact
                    # rendered destination without contacting GitHub.
                    page = browser.new_page(java_script_enabled=False)
                    for lane, scope_name in (("", "main"), ("dev/", "dev")):
                        for route in ("solidcraft/0.50.0/commands/solid.box.html",
                                      "mitcad/0.70.0/native-reference.html",
                                      "solidcraft/0.61.0/changes/schema-solid.box.html"):
                            entry = base + lane + route
                            page.goto(entry)
                            assert page.url == entry
                            link = page.get_by_role("link", name="Full Markdown from the published build revision")
                            expected = fallback_base.rstrip("/") + "/" + scope_name + "/content/" + route[:-5] + ".md"
                            assert link.is_visible()
                            assert link.get_attribute("href") == expected, (entry, link.get_attribute("href"), expected)
                            assert page.get_by_text("Enable JavaScript for the reference viewer").is_visible()
                    page.close()
                for lane in ("", "dev/"):
                    for width in (1440, 390):
                        page = browser.new_page(viewport={"width": width, "height": 900})
                        errors, requests = [], []
                        page.on("pageerror", lambda error: errors.append(error.stack or str(error)))
                        page.on("request", lambda request: requests.append(request.url))
                        scope = base + lane
                        catalog = scope + "solidcraft/0.50.0/"
                        command = catalog + "commands/solid.box.html"
                        page.goto(catalog, wait_until="networkidle")
                        page.locator('.reference-body[data-enhanced="true"]').wait_for()
                        registry = page.get_by_role('link', name='Full registry JSON', exact=True)
                        registry_url, registry_bytes = native_url(site, base, lane, 'solidcraft/0.50.0/commands.json')
                        assert registry.count() == 1
                        assert registry.evaluate('(e) => e.href') == registry_url
                        assert page.request.get(registry_url).body() == registry_bytes
                        if width == 390:
                            menu = page.locator(".hextra-hamburger-menu")
                            mobile = page.locator(".hextra-sidebar-container")
                            menu.click()
                            assert menu.get_attribute("aria-expanded") == "true"
                            assert mobile.get_attribute("aria-hidden") == "false"
                            assert mobile.get_by_role("link", name="Mitcad", exact=True).is_visible()
                            menu.click()
                            assert menu.get_attribute("aria-expanded") == "false"
                            assert mobile.get_attribute("aria-hidden") == "true"
                        page.locator("#filter").fill("solid.box")
                        page.locator('.command:visible a[href$="/commands/solid.box.html"]').click()
                        page.locator('[data-pilot-shell][data-enhanced="true"]').wait_for()
                        assert page.url == command, page.url
                        packed = page.locator("[data-pilot-shell]").get_attribute("data-pilot-packed") == "true"
                        pack_bytes = 0
                        if packed:
                            pack_requests = [url for url in requests if "/_packs/" in url]
                            assert sum(url.endswith(".json") for url in pack_requests) == 1
                            assert sum(url.endswith(".txt") for url in pack_requests) == 1
                            pack_bytes = sum((site / "_packs" / url.rsplit("/", 1)[-1]).stat().st_size
                                             for url in pack_requests)
                        manifest_requests = [url for url in requests if url.startswith(scope + "_native-manifests/")]
                        manifest_bytes = sum((site / lane / url.removeprefix(scope)).stat().st_size
                                             for url in manifest_requests)
                        assert page.locator(".reference-body h1").inner_text() == "solid.box"
                        assert page.locator("#input .field-table").count() > 0
                        assert page.locator("#history").count() == 1
                        assert_local_anchors(page)
                        assert page.locator(".reference-sidebar a[aria-current=true]").count() >= 2
                        raw = page.get_by_role("link", name="Exact engine.describe JSON", exact=True)
                        assert raw.count() == 1
                        expected_url, expected_bytes = native_url(site, base, lane, "solidcraft/0.50.0/describe/solid.box.json")
                        assert raw.evaluate("(e) => e.href") == expected_url
                        assert page.request.get(expected_url).body() == expected_bytes
                        if (site / "_native-index.json").is_file():
                            assert page.request.get(catalog + "describe/solid.box.json").status == 404
                            assert any(url == scope + "_native-manifests/solidcraft/0.50.0.json" for url in requests)
                        exact = page.locator("#input .raw-schema")
                        deferred = exact.locator("[data-native-block]").count() > 0
                        if deferred:
                            assert raw.evaluate("(e) => e.href") not in requests
                        exact.locator("summary").click()
                        exact.locator("pre code").wait_for(state="visible")
                        if deferred:
                            assert raw.evaluate("(e) => e.href") in requests
                            assert exact.locator('[data-loaded="true"]').count() == 1
                        assert "$defs" in exact.locator("pre code").inner_text()
                        target = page.locator('#input a[href^="#input-json-schema-type-"]').first
                        anchor = target.get_attribute("href")
                        target.click()
                        assert page.url == command + anchor, page.url
                        assert page.locator(anchor).is_visible()
                        # A reload of the original deep URL must resolve through its entry again.
                        page.reload()
                        page.locator('[data-pilot-shell][data-enhanced="true"]').wait_for()
                        assert page.url == command + anchor
                        assert page.locator(anchor).is_visible()
                        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 2")
                        label = lane.replace("/", "") or "main"
                        page.screenshot(path=str(out / f"hextra-{label}-{width}-solid-box.png"))
                        page.goto(scope + "mitcad/0.70.0/commands/add_feature.html")
                        page.locator('[data-pilot-shell][data-enhanced="true"]').wait_for()
                        assert page.url == scope + "mitcad/0.70.0/commands/add_feature.html"
                        assert page.locator("#native-schema .field-table").count() > 0
                        assert page.locator("#native-reference").count() == 1
                        assert_local_anchors(page)
                        native_route = scope + "mitcad/0.70.0/native-reference.html"
                        native_link = page.locator('.reference-markdown a[href$="/native-reference.html#fillet"]').first
                        assert native_link.count() == 1
                        assert native_link.evaluate("(e) => e.href") == native_route + "#fillet"
                        # The complete native resource is fetched only on demand.
                        reference_url, reference_bytes = native_url(site, base, lane, "mitcad/0.70.0/reference.md")
                        assert reference_url not in requests
                        mitcad = page.get_by_role("link", name="Native JSON", exact=True)
                        mitcad_url, mitcad_bytes = native_url(site, base, lane, "mitcad/0.70.0/commands/add_feature.json")
                        assert mitcad.count() == 1
                        assert mitcad.evaluate("(e) => e.href") == mitcad_url
                        assert page.request.get(mitcad_url).body() == mitcad_bytes
                        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 2")
                        page.screenshot(path=str(out / f"hextra-{label}-{width}-mitcad.png"))
                        native_link.click()
                        page.locator('[data-pilot-shell][data-enhanced="true"]').wait_for()
                        assert page.url == native_route + "#fillet"
                        assert reference_url in requests
                        assert page.locator(".reference-markdown #fillet").count() == 1
                        if native_anchor_audit is not None:
                            key = lane + "0.70.0"
                            parity[key] = assert_native_anchor_parity(page, native_anchor_audit[key])
                        assert page.locator(".native-anchor-notice").is_hidden()
                        assert page.request.get(reference_url).body() == reference_bytes
                        architecture = ("https://github.com/mitcad/Mitcad/blob/"
                                        "806a4210126ab977ba678708dd476496ddbd2968/docs/architecture.md")
                        assert page.locator(f'.reference-markdown a[href="{architecture}"]').count() > 0
                        page.evaluate("location.hash = 'cad-reference-qualification-missing-anchor'")
                        notice = page.locator(".native-anchor-notice")
                        notice.wait_for(state="visible")
                        assert "no replacement target has been inferred" in notice.inner_text()
                        page.evaluate("location.hash = 'fitting-the-face-to-the-thread-mitcad1632'")
                        upstream = notice.get_by_role("link", name="Inspect the recorded upstream source")
                        expected = ("https://github.com/mitcad/Mitcad/blob/"
                                    "806a4210126ab977ba678708dd476496ddbd2968/"
                                    "core/model-api/src/commands.md#fitting-the-face-to-the-thread-mitcad1632")
                        page.wait_for_function("(href) => document.querySelector(\'.native-anchor-notice a\')?.getAttribute(\'href\') === href", arg=expected)
                        assert upstream.get_attribute("href") == expected
                        page.evaluate("location.hash = 'fillet'")
                        notice.wait_for(state="hidden")
                        assert page.locator(".reference-markdown #fillet").is_visible()
                        change = scope + "solidcraft/0.61.0/changes/schema-solid.box.html"
                        page.goto(change)
                        page.locator('[data-pilot-shell][data-enhanced="true"]').wait_for()
                        assert page.url == change
                        assert "typed schema changes" in page.locator(".reference-body h1").inner_text()
                        assert page.locator(".reference-markdown .change-table").count() > 0
                        back = page.get_by_role("link", name="Back to version changes", exact=True)
                        assert back.evaluate("(e) => e.href") == scope + "solidcraft/0.61.0/changes.html"
                        previous = page.get_by_role("link", name="Previous command", exact=True)
                        assert previous.evaluate("(e) => e.href") == scope + "solidcraft/0.57.0/commands/solid.box.html"
                        current = page.get_by_role("link", name="Current command", exact=True)
                        assert current.evaluate("(e) => e.href") == scope + "solidcraft/0.61.0/commands/solid.box.html"
                        assert_local_anchors(page)
                        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 2")
                        assert not errors, errors
                        page.screenshot(path=str(out / f"hextra-{label}-{width}-change-detail.png"))
                        results.append({"lane": label, "width": width, "pages": 4,
                                        "first_command_pack_bytes": pack_bytes,
                                        "first_command_native_manifest_bytes": manifest_bytes})
                        page.close()
                # Audit every captured version in both lanes against its own
                # independently rendered Goldmark baseline.
                if native_anchor_audit is not None:
                    page = browser.new_page(viewport={"width": 1440, "height": 900})
                    for key, expected in sorted(native_anchor_audit.items()):
                        if key in parity:
                            continue
                        lane, separator, version = key.rpartition("/")
                        route = base + lane + separator + "mitcad/" + version + "/native-reference.html"
                        page.goto(route)
                        page.locator('[data-pilot-shell][data-enhanced="true"]').wait_for()
                        assert page.url == route
                        parity[key] = assert_native_anchor_parity(page, expected)
                    page.close()
                    assert set(parity) == set(native_anchor_audit), "Incomplete native anchor audit coverage"
                # A shell URL cannot select arbitrary objects from the shared store.
                page = browser.new_page()
                page.goto(base + "solidcraft/0.50.0/commands/solid.box.html")
                page.locator('[data-pilot-shell][data-enhanced="true"]').wait_for()
                shell = page.locator('[data-pilot-shell]')
                allowed = shell.get_attribute("data-pilot-allowed").split()
                assert allowed
                stub = page.request.get(base + "solidcraft/0.50.0/commands/solid.box.html").text()
                class Entry(HTMLParser):
                    href = None
                    def handle_starttag(self, tag, attrs):
                        attrs = dict(attrs)
                        if tag == "a" and attrs.get("id") == "open-reference":
                            self.href = attrs["href"]
                entry = Entry()
                entry.feed(stub)
                assert entry.href
                page.goto(urljoin(base, entry.href.split("?")[0]) + "?object=" + "0" * 64)
                page.locator('[data-viewer-pending="error"]').wait_for()
                assert "not part of this lane" in page.locator('[data-pilot-shell] [role="status"]').inner_text()
                page.close()
                # A corrupt response must never reach the Markdown renderer.
                if (site / "_packs").is_dir():
                    page = browser.new_page()
                    def corrupt(route):
                        response = route.fetch()
                        data = bytearray(response.body())
                        # Mutate every byte so the selected range is always corrupted,
                        # even when it starts well inside a shared pack.
                        for i in range(len(data)):
                            data[i] ^= 1
                        route.fulfill(status=200, content_type="text/plain", body=bytes(data))
                    page.route("**/_packs/*.txt", corrupt)
                    page.goto(base + "solidcraft/0.50.0/commands/solid.box.html")
                    page.locator('[data-viewer-pending="error"]').wait_for()
                    assert "Document digest mismatch" in page.locator('[data-pilot-shell] [role="status"]').inner_text()
                    assert page.locator(".reference-markdown").inner_text() == ""
                    page.close()
                # The full reference is a separate verified source fetch, not
                # merely trusted because its compact descriptor was verified.
                page = browser.new_page()
                reference_url, _ = native_url(site, base, "", "mitcad/0.70.0/reference.md")
                def corrupt_reference(route):
                    response = route.fetch()
                    raw = bytearray(response.body())
                    raw[0] ^= 1
                    route.fulfill(status=200, content_type="text/markdown", body=bytes(raw))
                page.route(reference_url, corrupt_reference)
                page.goto(base + "mitcad/0.70.0/native-reference.html")
                page.locator('[data-viewer-pending="error"]').wait_for()
                assert "Native reference digest mismatch" in page.locator('[data-pilot-shell] [role="status"]').inner_text()
                assert page.locator(".reference-markdown").inner_text() == ""
                page.close()
                browser.close()
        finally:
            server.shutdown()
            server.server_close()
    (out / "shared-viewer-results.json").write_text(json.dumps(results, indent=2) + "\n")
    if native_anchor_audit is not None:
        (out / "native-anchor-parity.json").write_text(json.dumps(parity, indent=2, sort_keys=True) + "\n")
        print("Native anchor parity:", json.dumps(parity, sort_keys=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--native-anchor-audit", type=Path)
    parser.add_argument("--fallback-base", help="Expected synthetic build URL; check entries without JavaScript")
    args = parser.parse_args()
    audit = json.loads(args.native_anchor_audit.read_text()) if args.native_anchor_audit else None
    verify(args.site, args.out, native_anchor_audit=audit, fallback_base=args.fallback_base)


if __name__ == "__main__":
    main()
