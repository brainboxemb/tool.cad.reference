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
