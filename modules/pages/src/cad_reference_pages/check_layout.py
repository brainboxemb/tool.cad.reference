"""Exercise the actual generated Pages site in Chromium, preserving review screenshots."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import tempfile
import threading

from playwright.sync_api import sync_playwright


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def check_classic_scrollbar_alignment(browser, base, out):
    """Use visible, classic scrollbars, unlike the default headless browser."""
    results = []
    context = browser.new_context(device_scale_factor=1, color_scheme="light")
    page = context.new_page()
    try:
        for width in (1440, 1100):
            for lane in ("", "dev/"):
                page.set_viewport_size({"width": width, "height": 960})
                page.goto(base + lane, wait_until="networkidle")
                page.add_style_tag(content="html::-webkit-scrollbar { width: 16px; }")
                page.evaluate("document.fonts.ready")
                height = max(1200, page.evaluate("document.documentElement.scrollHeight") + 80)
                page.set_viewport_size({"width": width, "height": height})
                landing = None
                for route in ("", "solidcraft/", "mitcad/", "solidcraft/0.53.0/"):
                    if route:
                        response = page.goto(base + lane + route, wait_until="networkidle")
                        assert response and response.ok, lane + route
                        page.add_style_tag(content="html::-webkit-scrollbar { width: 16px; }")
                    page.locator(".reference-body").wait_for()
                    page.evaluate("document.fonts.ready")
                    metrics = page.evaluate("""() => {
                        const root = document.documentElement;
                        const rect = selector => {
                            const r = document.querySelector(selector).getBoundingClientRect();
                            return {left:r.left, right:r.right, width:r.width};
                        };
                        return {viewport:innerWidth, clientWidth:root.clientWidth,
                                clientHeight:root.clientHeight, scrollHeight:root.scrollHeight,
                                header:rect('.hextra-max-navbar-width'),
                                shell:rect('.reference-shell'), body:rect('.reference-body')};
                    }""")
                    label = f"{lane or 'stable/'}{route}"
                    if not route:
                        landing = metrics
                        assert metrics["scrollHeight"] <= metrics["clientHeight"], (width, label, metrics)
                    if route == "solidcraft/0.53.0/":
                        assert metrics["scrollHeight"] > metrics["clientHeight"], (width, label, metrics)
                        assert metrics["viewport"] - metrics["clientWidth"] >= 16, (width, label, metrics)
                    for edge in ("left", "right"):
                        assert abs(metrics["header"][edge] - metrics["shell"][edge]) <= 1, (width, label, metrics)
                        assert abs(metrics["shell"][edge] - landing["shell"][edge]) <= 1, (width, label, metrics)
                    assert abs(metrics["shell"]["left"] + metrics["shell"]["right"] - width) <= 1, (width, label, metrics)
                    if route != "solidcraft/0.53.0/":
                        assert abs(metrics["body"]["left"] - landing["body"]["left"]) <= 1, (width, label, metrics)
                    results.append({"page": lane + route, "size": width, **metrics})
                    page.screenshot(path=str(out / f"classic-{width}-{label.strip('/').replace('/', '-')}.png"),
                                    animations="disabled")
    finally:
        context.close()
    (out / "classic-scrollbar-results.json").write_text(json.dumps(results, indent=2) + "\n")
    print("Classic scrollbar alignment:", json.dumps(results))


def verify(site, out):
    out.mkdir(parents=True, exist_ok=True)
    results = []
    with tempfile.TemporaryDirectory() as temp:
        (Path(temp) / "tool.cad.reference").symlink_to(site.resolve(), target_is_directory=True)
        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=temp))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_port}/tool.cad.reference/"
        try:
            with sync_playwright() as pw:
                browser = pw.chromium.launch()
                for size, width, height in (("desktop", 1440, 960), ("mobile", 390, 844)):
                    context = browser.new_context(viewport={"width":width,"height":height}, device_scale_factor=1, color_scheme="light")
                    page = context.new_page()
                    landing_edges = {}
                    def visit(route, label):
                        response = page.goto(base + route, wait_until="networkidle")
                        assert response and response.ok, route
                        page.locator(".reference-body").wait_for()
                        page.evaluate("document.fonts.ready")
                        metrics = page.evaluate("({viewport:innerWidth, content:document.documentElement.scrollWidth})")
                        assert metrics["content"] <= metrics["viewport"] + 2, (route, size, metrics)
                        edges = page.evaluate("""() => {
                            const rect = selector => {
                                const r = document.querySelector(selector).getBoundingClientRect();
                                return {left:r.left, right:r.right, width:r.width};
                            };
                            return {header:rect('.hextra-max-navbar-width'),
                                    shell:rect('.reference-shell'), body:rect('.reference-body')};
                        }""")
                        lane = "dev" if route.startswith("dev/") else "stable"
                        if route in ("", "dev/"):
                            landing_edges[lane] = edges["body"]
                        for edge in ("left", "right"):
                            assert abs(edges["header"][edge] - edges["shell"][edge]) <= 2, (route, size, edges)
                            assert abs(edges["shell"][edge] - landing_edges[lane][edge]) <= 2, (route, size, edges)
                        assert abs(edges["body"]["right"] - edges["shell"]["right"]) <= 2, (route, size, edges)
                        results.append({"page":route,"size":size,**metrics,"edges":edges})
                        page.screenshot(path=str(out / f"{size}-{label}.png"), animations="disabled")
                    def check_palette(label):
                        # Test both theme states independently of the OS preference.
                        for dark, canvas, header, ink in (
                            (False, "rgb(246, 248, 251)", "rgb(255, 255, 255)", "rgb(24, 34, 53)"),
                            (True, "rgb(12, 20, 32)", "rgb(16, 24, 39)", "rgb(226, 232, 240)"),
                        ):
                            page.evaluate("(dark) => document.documentElement.classList.toggle('dark', dark)", dark)
                            palette = page.evaluate("""() => ({
                                canvas: getComputedStyle(document.body).backgroundColor,
                                header: getComputedStyle(document.querySelector('.hextra-nav-container-blur')).backgroundColor,
                                ink: getComputedStyle(document.querySelector('.reference-body')).color,
                                width: document.documentElement.scrollWidth,
                                viewport: innerWidth
                            })""")
                            assert palette["canvas"] == canvas, (size, label, palette)
                            assert palette["header"] == header, (size, label, palette)
                            assert palette["ink"] == ink, (size, label, palette)
                            assert palette["width"] <= palette["viewport"] + 2, palette
                            page.screenshot(path=str(out / f"{size}-{label}-{'dark' if dark else 'light'}.png"), animations="disabled")
                        page.evaluate("document.documentElement.classList.remove('dark')")

                    for lane in ("", "dev/"):
                        scope = "dev" if lane else "stable"
                        for route in ("", "solidcraft/"):
                            visit(lane + route, scope + ("-overview" if route else "-home"))
                            matrix = page.locator(".release-table").filter(has_text="Registry changes from")
                            assert matrix.count() == 1
                            rows = matrix.locator("tbody tr")
                            assert rows.count() >= 6
                            historical = rows.filter(has=page.locator("td:first-child a", has_text="0.50.0"))
                            assert historical.count() == 1
                            assert historical.locator("td").nth(1).inner_text() == "930"
                            assert "864 / 862" in historical.inner_text()
                            assert "+44 / −0 / 72 changed" in historical.inner_text()
                            lane_index = json.loads((site / lane / "index.json").read_text())
                            solid_versions = [entry for entry in lane_index["solidcraft"] if entry["registry"]]
                            assert rows.first.locator("td").nth(0).inner_text() == solid_versions[-1]["version"]
                            if len(solid_versions) >= 2 and solid_versions[-1].get("describe"):
                                latest = solid_versions[-1]
                                assert latest["compared_to"] == solid_versions[-2]["version"]
                                assert latest["schema_compared_to"] == solid_versions[-2]["version"]
                                assert rows.first.locator("td").nth(1).inner_text() == str(latest["describe"]["command_count"])
                                for field in ("changes", "schema_changes"):
                                    delta = latest[field]
                                    assert f"+{delta['added']} / −{delta['removed']} / {delta['changed']} changed" in rows.first.inner_text()
                                assert page.request.get(base + lane + f"solidcraft/{latest['version']}/changes.html").ok
                            assert "Baseline" in rows.last.inner_text()
                            href = base + lane + "solidcraft/0.50.0/changes.html"
                            diff = historical.locator('a[href$="/0.50.0/changes.html"]').first
                            assert diff.evaluate("(e) => e.href") == href
                            assert page.request.get(href).ok
                            if route:
                                explanation = page.get_by_role("heading", name="Where does this information come from?")
                                assert explanation.count() == 1
                                assert page.locator('.reference-markdown a[href="https://docs.solidcraft.io/reference/commands.html"]').count() == 1
                                assert page.locator(".reference-markdown pre").filter(has_text="engine.describe").count() >= 1
                                explanation.scroll_into_view_if_needed()
                                page.screenshot(path=str(out / f"{size}-{scope}-solidcraft-sources.png"), animations="disabled")
                            if not lane and not route:
                                check_palette("family-home")
                        visit(lane + "mitcad/", scope + "-mitcad-overview")
                        native_rows = page.locator(".release-table tbody tr")
                        native = native_rows.filter(has=page.locator("td:first-child a", has_text="0.70.0"))
                        assert native.count() == 1
                        assert "345 / 343" in native.inner_text()
                        assert "Baseline" in native.inner_text()
                        mitcad_versions = [entry for entry in lane_index["mitcad"] if entry["native_reference"]]
                        assert native_rows.first.locator("td").nth(0).inner_text() == mitcad_versions[-1]["version"]
                        if len(mitcad_versions) >= 2:
                            latest = mitcad_versions[-1]
                            assert latest["native_compared_to"] == mitcad_versions[-2]["version"]
                            totals = {key: sum(delta[key] for delta in latest["native_changes"].values())
                                      for key in ("added", "removed", "changed")}
                            assert f"+{totals['added']} / −{totals['removed']} / {totals['changed']} changed" in native_rows.first.inner_text()
                            assert page.request.get(base + lane + f"mitcad/{latest['version']}/native-changes-from-{latest['native_compared_to']}.json").ok
                        explanation = page.get_by_role("heading", name="Where does this information come from?")
                        assert explanation.count() == 1
                        assert page.locator('.reference-markdown a[href="https://github.com/mitcad/Mitcad/blob/main/docs/mcp.md"]').count() == 1
                        assert "mitcad://reference/commands" in page.locator(".reference-markdown").inner_text()
                        explanation.scroll_into_view_if_needed()
                        page.screenshot(path=str(out / f"{size}-{scope}-mitcad-sources.png"), animations="disabled")
                    for lane in ("", "dev/"):
                        for backend, version, topic, record in (
                            ("solidcraft", "0.50.0", "box-dimensions", "describe/solid.box.json"),
                            ("mitcad", "0.70.0", "box-dimensions", "features/box.json"),
                            ("solidcraft", "0.52.0", "sketch-to-solid", "describe/solid.extrude.json"),
                            ("mitcad", "0.77.0", "sketch-to-solid", "features/extrude.json"),
                        ):
                            visit(lane + backend + "/", f"{lane.replace('/', '')}-{backend}-{topic}-research-index")
                            note = page.locator(f'.reference-markdown a[href$="/research/{version}-{topic}.html"]')
                            assert note.count() == 1
                            note.click()
                            page.wait_for_url(f"**/{backend}/research/{version}-{topic}.html")
                            assert page.locator('.reference-body[data-kind="research"]').count() == 1
                            assert page.get_by_role("heading", name="Interpretation and limitations").count() == 1
                            evidence = page.locator(f'.reference-markdown a[href$="/{version}/{record}"]')
                            assert evidence.count() == 1
                            assert evidence.evaluate("(e) => e.href") == base + lane + backend + "/" + version + "/" + record
                            assert page.request.get(evidence.evaluate("(e) => e.href")).ok
                            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 2")
                            page.screenshot(path=str(out / f"{size}-{lane.replace('/', '')}-{backend}-{topic}-research.png"), animations="disabled")
                    for lane in ("", "dev/"):
                        scope = "dev" if lane else "stable"
                        for version in ("0.43.0", "0.54.1"):
                            visit(lane + f"solidcraft/{version}/", f"{scope}-{version}-schema-gaps")
                            gaps = page.locator("#schema-gaps")
                            assert gaps.count() == 1
                            gaps.locator("summary").click()
                            hole = gaps.locator('a[href$="/commands/solid.hole.html"]')
                            assert hole.count() == 1
                            assert "Native null" in hole.locator("xpath=../..").inner_text()
                            assert hole.evaluate("(e) => e.href") == base + lane + f"solidcraft/{version}/commands/solid.hole.html"
                            hole.click()
                            page.wait_for_url("**/solid.hole.html")
                            params = page.locator("#parameter-reference")
                            assert params.locator("tbody tr").count() >= 10
                            assert "sketch + points" in params.inner_text()
                            assert "Native null" in page.locator(".reference-markdown").inner_text()
                            assert page.locator("#input").get_by_text("Upstream returned null", exact=False).count() == 1
                            assert page.locator("#output").get_by_text("Upstream returned null", exact=False).count() == 1
                            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 2")
                            params.locator("h2").scroll_into_view_if_needed()
                            page.screenshot(path=str(out / f"{size}-{scope}-{version}-hole-parameters.png"), animations="disabled")
                    visit("solidcraft/0.50.0/?namespace=appearance", "appearance-catalog")
                    page.locator("#filter").fill("appearance.assign")
                    appearance = page.locator(".command:visible").filter(has=page.locator('a[href$="/commands/appearance.assign.html"]'))
                    assert appearance.count() == 1
                    summary = appearance.locator(".parameter-summary")
                    summary.locator("summary").click()
                    clauses = summary.locator(".parameter-clause")
                    original = summary.locator(".parameter-full").text_content()
                    assert clauses.count() >= 9
                    unenhanced = page.evaluate("""async () => {
                        const html = await (await fetch(location.href)).text();
                        const doc = new DOMParser().parseFromString(html, 'text/html');
                        const link = doc.querySelector('.reference-markdown a[href$="/commands/appearance.assign.html"]');
                        return link.closest('tr').cells[2].textContent;
                    }""")
                    assert original == unenhanced
                    assert "".join(clauses.all_text_contents()) == original
                    assert "pbr?: {metallic:0..1, roughness:0.045..1, dielectric_ior:1..3}" in clauses.filter(has_text="metallic:0..1").text_content()
                    assert summary.locator(".parameter-name").filter(has_text="bodies?:").count() == 1
                    assert "Unavailable glass recipes" in original
                    assert "neither appearance nor color" in appearance.get_attribute("data-search-text")
                    appearance.scroll_into_view_if_needed()
                    page.screenshot(path=str(out / f"{size}-appearance-clauses.png"), animations="disabled")
                    visit("solidcraft/0.50.0/commands/appearance.assign.html", "appearance-command")
                    fields = page.locator("#input .field-table-separated").first
                    assert fields.locator("tbody tr").count() == 9
                    assert fields.locator("th").all_text_contents() == ["Field", "Type", "Description", "Constraints"]
                    opacity = fields.locator("tbody tr").filter(has=page.locator("td:first-child code", has_text="opacity"))
                    assert opacity.count() == 1
                    assert "Default: 1" in opacity.locator("td").nth(2).inner_text()
                    assert "default: null" in opacity.locator(".field-constraints").inner_text()
                    assert "format:" in opacity.locator(".field-constraints").inner_text()
                    assert opacity.locator(".optional-badge").inner_text() == "Optional"
                    if size == "mobile":
                        assert opacity.locator("td").nth(3).bounding_box()["y"] >= opacity.locator("td").nth(2).bounding_box()["y"]
                    fields.scroll_into_view_if_needed()
                    page.screenshot(path=str(out / f"{size}-appearance-fields.png"), animations="disabled")
                    registry = page.locator("#registry")
                    registry.locator(":scope > summary").click()
                    reading = registry.locator(".parameter-reading")
                    raw_summary = registry.locator(".raw-parameter-summary")
                    assert reading.is_visible()
                    assert not raw_summary.evaluate("(e) => e.open")
                    assert reading.text_content() == raw_summary.locator("code.language-text").text_content()
                    assert reading.locator(".parameter-clause").count() >= 9
                    reading.scroll_into_view_if_needed()
                    page.screenshot(path=str(out / f"{size}-appearance-native-text.png"), animations="disabled")
                    visit("solidcraft/0.50.0/", "catalog")
                    check_palette("family-catalog")
                    sidebar = page.locator(".reference-sidebar")
                    assert sidebar.count() == 1
                    nav = sidebar.locator("details")
                    assert nav.evaluate("(e) => e.open") == (size == "desktop")
                    if size == "mobile":
                        assert sidebar.bounding_box()["height"] < 65
                        nav.locator("summary").click()
                    sidebar.locator('a[href*="?namespace=solid#commands"]').click()
                    page.wait_for_url("**/?namespace=solid#commands")
                    assert page.locator("#namespace").input_value() == "solid"
                    page.locator("#namespace").select_option("solid")
                    page.locator("#filter").fill("solid.align")
                    align = page.locator(".command:visible").filter(has=page.locator('a[href$="/commands/solid.align.html"]'))
                    assert align.count() == 1
                    summary = align.locator(".parameter-summary")
                    assert not summary.evaluate("(e) => e.open")
                    assert summary.locator(".parameter-preview").is_visible()
                    assert not summary.locator(".parameter-full").is_visible()
                    full_text = summary.locator(".parameter-full").text_content()
                    assert len(full_text) > 400
                    # Search a phrase near the end, not present in the collapsed preview.
                    search_term = "target’s direction" if "target’s direction" in full_text else "target's direction"
                    assert search_term in full_text
                    assert search_term not in summary.locator(".parameter-preview").text_content()
                    page.locator("#filter").fill(search_term)
                    assert align.is_visible()
                    page.locator("#filter").fill("solid.align")
                    align.scroll_into_view_if_needed()
                    collapsed = align.bounding_box()["height"]
                    assert collapsed < 120, (size, collapsed)
                    page.screenshot(path=str(out / f"{size}-compact-parameters.png"), animations="disabled")
                    summary.locator("summary").focus()
                    page.keyboard.press("Enter")
                    assert summary.evaluate("(e) => e.open")
                    assert summary.locator(".parameter-full").is_visible()
                    assert summary.locator(".parameter-full").text_content() == full_text
                    assert align.bounding_box()["height"] > collapsed * 2
                    page.screenshot(path=str(out / f"{size}-expanded-parameters.png"), animations="disabled")
                    summary.locator("summary").click()
                    assert not summary.evaluate("(e) => e.open")
                    page.locator("#filter").fill("solid.box")
                    assert page.locator(".command:visible").count() >= 1
                    link = page.locator('.command a[href$="/commands/solid.box.html"]:visible')
                    assert link.count() == 1
                    link.click()
                    page.wait_for_url("**/solid.box.html")
                    assert page.locator("#input > .table-scroll > .field-table > tbody > tr .required-badge").count() == 3
                    assert not page.locator("#input .raw-schema").evaluate("(e) => e.open")
                    page.locator("#input .raw-schema summary").click()
                    assert page.locator("#input .raw-schema").evaluate("(e) => e.open")
                    raw = page.locator('a[href$="/describe/solid.box.json"]').first
                    assert raw.count() == 1
                    assert page.request.get(raw.evaluate("(e) => e.href")).ok
                    visit("solidcraft/0.50.0/commands/solid.box.html", "box")
                    check_palette("family-command")
                    type_link = page.locator('#input .field-table a[href="#input-json-schema-type-lengthexpr"]').first
                    type_link.click()
                    page.wait_for_function("location.hash === '#input-json-schema-type-lengthexpr'")
                    target = page.locator("#input-json-schema-type-lengthexpr")
                    assert target.count() == 1
                    assert target.evaluate("(e) => e.closest('details').open")
                    assert target.locator("..").is_visible()
                    page.wait_for_function("""() => { const h = document.getElementById("input-json-schema-type-lengthexpr").closest("h4"); const r = h.getBoundingClientRect(); return r.top >= 56 && r.top < innerHeight; }""")
                    page.screenshot(path=str(out / f"{size}-type-definition.png"), animations="disabled")
                    visit("solidcraft/0.50.0/commands/config.rule.html", "config")
                    if size == "mobile":
                        assert page.locator("#input > .table-scroll").evaluate("(e) => e.scrollWidth <= e.clientWidth + 2")
                    rule = page.locator("#input .nested-schema").filter(has=page.locator("summary", has_text="Structure: rule")).first
                    rule_link = page.locator("#input > .table-scroll .field-structure-link[aria-label='View structure of rule']")
                    assert rule_link.count() == 1
                    def check_structure_landing(link, label):
                        target = link.get_attribute("href")
                        link.click()
                        page.wait_for_function("""(target) => {
                            const details = document.getElementById(target.slice(1));
                            const summary = details?.querySelector(':scope > summary');
                            if (!details?.open || !summary || location.hash !== target) return false;
                            const rect = summary.getBoundingClientRect();
                            const header = document.querySelector('.hextra-nav-container');
                            const top = header ? Math.max(0, header.getBoundingClientRect().bottom) : 0;
                            return rect.top >= top - 1 && rect.bottom <= innerHeight;
                        }""", arg=target)
                        # Capture only after the actual jump lands, not while a scroll is pending.
                        page.evaluate("() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)))")
                        page.screenshot(path=str(out / f"{size}-{label}.png"), animations="disabled")
                    check_structure_landing(rule_link, "nested-rule")
                    assert rule.evaluate("(e) => e.open")
                    rules_input = page.locator("#input > .table-scroll .field-structure-link[aria-label='View structure of rules']")
                    rules_output = page.locator("#output > .table-scroll .field-structure-link[aria-label='View structure of rules']")
                    assert rules_input.count() == rules_output.count() == 1
                    assert rules_input.get_attribute("href") != rules_output.get_attribute("href")
                    for section, target_link in (("input", rules_input), ("output", rules_output)):
                        target = target_link.get_attribute("href")
                        assert page.locator(f"#{section} > {target}").count() == 1
                        check_structure_landing(target_link, f"nested-rules-{section}")
                        assert page.locator(target).evaluate("(e) => e.open")
                    visit("dev/mitcad/0.70.0/commands/add_feature.html", "mitcad-command")
                    assert page.locator('.section-links a[href="#native-schema"]').count() == 1
                    assert page.locator('.section-links a[href="#native-reference"]').count() == 1
                    definition = page.locator("#native-schema > .table-scroll .field-structure-link[aria-label='View structure of def']")
                    assert definition.count() == 1
                    target = definition.get_attribute("href")
                    check_structure_landing(definition, "mitcad-nested-definition")
                    assert page.locator(target).evaluate("(e) => e.open")
                    if size == "mobile":
                        page.locator(".reference-sidebar summary").click()
                    page.locator('.reference-sidebar a[href$="#category-features"]').click()
                    page.wait_for_url("**/dev/mitcad/0.70.0/#category-features")
                    assert page.locator("#category-features").count() == 1
                    visit("dev/mitcad/0.70.0/features/box.html", "mitcad-feature")
                    assert page.locator(".native-markdown pre").count() >= 1
                    assert page.request.get(base + "dev/mitcad/0.70.0/commands/add_feature.json").ok
                    visit("solidcraft/0.50.0/changes.html", "changes")
                    added = page.locator(".change-group").filter(has=page.locator("summary", has_text="Registry: added"))
                    assert added.evaluate("(e) => e.open")
                    assert added.locator("tbody tr:visible").count() == 44
                    jump = page.locator(".change-links a").filter(has_text="Typed schema: changed")
                    assert jump.count() == 1
                    jump.click()
                    group = page.locator(".change-group").filter(has=page.locator("summary", has_text="Typed schema: changed"))
                    assert group.evaluate("(e) => e.open")
                    assert group.count() == 1
                    detail = group.locator('a[href*="/changes/schema-"]').first
                    detail.click()
                    page.wait_for_url("**/changes/schema-*.html")
                    assert page.locator(".change-table").count() >= 1
                    assert page.locator(".change-table th").first.text_content() == "Field or JSON Pointer"
                    if size == "mobile":
                        assert page.locator(".change-table").first.evaluate("(e) => e.scrollWidth <= e.clientWidth + 2")
                        row = page.locator(".change-table tbody tr").first
                        assert row.locator("td").nth(2).locator(".change-cell-label").inner_text() == "0.50.0"
                        assert row.locator("td").nth(2).bounding_box()["y"] > row.locator("td").nth(1).bounding_box()["y"]
                    page.screenshot(path=str(out / f"{size}-change-detail.png"), animations="disabled")
                    context.close()
                browser.close()
                with pw.chromium.launch(ignore_default_args=["--hide-scrollbars"]) as classic:
                    check_classic_scrollbar_alignment(classic, base, out)
        finally:
            server.shutdown()
            server.server_close()
    (out / "layout-results.json").write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--site", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    verify(a.site, a.out)
