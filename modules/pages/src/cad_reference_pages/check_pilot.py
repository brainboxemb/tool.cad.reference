"""Browser smoke test for the non-publishing Markdown viewer experiment."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import tempfile
import threading

from playwright.sync_api import sync_playwright


def verify(site, out):
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as temp:
        (Path(temp) / "tool.cad.reference").symlink_to(site.resolve(), target_is_directory=True)
        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=temp))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_port}/tool.cad.reference/"
        try:
            with sync_playwright() as pw:
                browser = pw.chromium.launch()
                for lane in ("", "dev/"):
                    for width in (1440, 390):
                        page = browser.new_page(viewport={"width": width, "height": 900})
                        requested = []
                        page.on("request", lambda request: requested.append(request.url))
                        for route, heading in (
                            ("solidcraft/0.50.0/commands/solid.box.html", "Version history"),
                            ("mitcad/0.70.0/commands/add_feature.html", "Native command JSON Schema"),
                        ):
                            response = page.goto(base + lane + route)
                            assert response and response.ok, route
                            page.locator('[data-ready="true"]').wait_for()
                            assert page.get_by_role("heading", name=heading, exact=True).count() == 1
                            assert page.locator("#document table").count() > 0
                            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 2")
                            link = page.locator('#document a[href$=".json"]').first
                            href = link.evaluate("(e) => e.href")
                            assert href.startswith(base + lane), href
                            assert page.request.get(href).ok
                            label = lane.replace("/", "") or "main"
                            page.screenshot(path=str(out / f"{label}-{width}-{Path(route).stem}.png"))
                        page.goto(base + lane + "solidcraft/0.50.0/")
                        page.locator('[data-ready="true"]').wait_for()
                        page.locator('#document a[href$="/commands/solid.box.html"]').first.click()
                        page.locator('[data-ready="true"]').wait_for()
                        assert page.url == base + lane + "solidcraft/0.50.0/commands/solid.box.html"
                        assert not any(url.endswith("/_pilot/routes.json") for url in requested)
                        assert page.locator('#document a[href^="#input-json-schema-type-"]').count() > 0
                        target = page.locator('#document a[href^="#input-json-schema-type-"]').first
                        anchor = target.get_attribute("href")
                        assert page.locator(anchor).count() == 1
                        target.click()
                        assert page.url.endswith(anchor)
                        page.close()
                # Raw HTML, unsafe URLs and remote image requests cannot execute in a document.
                page = browser.new_page()
                page.route("**/_documents/*.md", lambda route: route.fulfill(
                    content_type="text/plain",
                    body='{"title":"Test"}\n\n<script>window.pilotInjected=true</script>\n\n'
                         '[unsafe](javascript:alert%281%29)\n\n'
                         '![remote](https://example.invalid/probe.png)'))
                response = page.goto(base + "solidcraft/0.50.0/commands/solid.box.html")
                assert response and response.ok
                page.locator('[data-ready="true"]').wait_for()
                assert page.locator("#document script, #document img").count() == 0
                assert page.locator('#document a[href^="javascript:"]').count() == 0
                assert page.evaluate("window.pilotInjected === undefined")
                page.close()
                page = browser.new_page(java_script_enabled=False)
                page.goto(base + "dev/solidcraft/0.50.0/commands/solid.box.html")
                original = page.get_by_role("link", name="Original Markdown")
                assert original.is_visible()
                assert page.request.get(original.evaluate("(e) => e.href")).ok
                page.close()
                browser.close()
        finally:
            server.shutdown()
            server.server_close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    verify(args.site, args.out)


if __name__ == "__main__":
    main()
