"""Qualify latest-only static Pages, including adjacent API changes and native bytes."""
import argparse
import json
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import tempfile
import threading

from playwright.sync_api import sync_playwright
from .payload import require_capacity


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def verify(site, out):
    out.mkdir(parents=True, exist_ok=True)
    require_capacity(site)
    results = []
    with tempfile.TemporaryDirectory() as temp:
        (Path(temp) / "tool.cad.reference").symlink_to(site.resolve(), target_is_directory=True)
        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=temp))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_port}/tool.cad.reference/"
        try:
            with sync_playwright() as pw:
                browser = pw.chromium.launch()
                for lane in ("", "dev/"):
                    scope = site / lane
                    index = json.loads((scope / "index.json").read_text())
                    assert set(index) == {"solidcraft", "mitcad"}
                    for backend, entries in index.items():
                        assert len(entries) == 1, (lane, backend, entries)
                        version = entries[0]["version"]
                        assert {p.name for p in (scope / backend).iterdir() if p.is_dir()} == {version}
                    for width in (1440, 390):
                        page = browser.new_page(viewport={"width": width, "height": 900})
                        for backend, entries in index.items():
                            entry = entries[0]
                            version = entry["version"]
                            catalog = f"{lane}{backend}/{version}/"
                            command = "solid.box" if backend == "solidcraft" else "add_feature"
                            previous = entry["compared_to"] if backend == "solidcraft" else entry["native_compared_to"]
                            routes = (lane, lane + backend + "/", catalog,
                                      catalog + f"commands/{command}.html", catalog + "changes.html")
                            for route in routes:
                                response = page.goto(base + route, wait_until="networkidle")
                                assert response and response.ok, route
                                page.locator(".reference-body").wait_for()
                                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 2"), route
                            changes = page.locator(".reference-markdown")
                            assert previous in changes.inner_text()
                            filename = (f"changes-from-{previous}.json" if backend == "solidcraft"
                                        else f"native-changes-from-{previous}.json")
                            response = page.request.get(base + catalog + filename)
                            assert response.ok and response.body() == (scope / backend / version / filename).read_bytes()
                            assert not page.request.get(base + f"{lane}{backend}/{previous}/").ok
                            page.screenshot(path=str(out / f"{lane.replace('/', '') or 'main'}-{backend}-{width}-changes.png"))
                            if backend == "solidcraft":
                                detail = changes.locator(".change-group").filter(has_text="Typed schema: changed").locator('a[href*="/changes/schema-"]').first
                                assert detail.count() == 1
                                detail.click()
                                schema_diff = f"schema-changes-from-{previous}.json"
                                response = page.request.get(base + catalog + schema_diff)
                                assert response.ok and response.body() == (scope / backend / version / schema_diff).read_bytes()
                                page.locator(".change-table").first.wait_for()
                            page.goto(base + catalog + f"commands/{command}.html")
                            page.locator(".reference-body").wait_for()
                            assert page.locator(".field-table").count() > 0
                            native = (f"describe/{command}.json" if backend == "solidcraft" else f"commands/{command}.json")
                            response = page.request.get(base + catalog + native)
                            assert response.ok and response.body() == (scope / backend / version / native).read_bytes()
                            results.append({"lane": lane or "main", "backend": backend, "version": version, "width": width})
                        page.close()
                browser.close()
        finally:
            server.shutdown()
            server.server_close()
    (out / "latest-layout-results.json").write_text(json.dumps(results, indent=2) + "\n")
    print("Latest reference qualification:", json.dumps(results))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    verify(args.site, args.out)
