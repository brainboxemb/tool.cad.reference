"""Capture the native headless Mitcad MCP reference; never execute model commands."""
import argparse
import json
from pathlib import Path
import queue
import re
import subprocess
import threading
import tempfile

PROTOCOL = "2025-11-25"
KINDS = {"command": "commands", "query": "queries", "feature": "features"}


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")


class Session:
    def __init__(self, image):
        self.image = image
        self.id = 0

    def __enter__(self):
        self.stderr = tempfile.TemporaryFile(mode="w+t", encoding="utf-8")
        self.p = subprocess.Popen(
            ["docker", "run", "--rm", "-i", "--network", "none", "--pull=never", self.image,
             "mitcad-cli", "mcp", "--workspace", "/tmp"],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self.stderr,
            text=True, encoding="utf-8", bufsize=1,
        )
        self.lines = queue.Queue()
        def reader():
            try:
                for line in self.p.stdout:
                    self.lines.put(line)
            finally:
                self.lines.put(None)
        threading.Thread(target=reader, daemon=True).start()
        return self

    def __exit__(self, *exc):
        self.p.stdin.close()
        try:
            self.p.wait(timeout=10)
        except subprocess.TimeoutExpired:
            self.p.kill()
            self.p.wait(timeout=10)
        self.p.stdout.close()
        self.stderr.close()

    def send(self, message):
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", **message}) + "\n")
        self.p.stdin.flush()

    def rpc(self, method, params=None):
        self.id += 1
        self.send({"id": self.id, "method": method, "params": params or {}})
        while True:
            line = self.lines.get(timeout=60)
            if line is None:
                self.stderr.seek(0)
                raise RuntimeError("MCP exited: " + self.stderr.read()[-4000:])
            reply = json.loads(line)
            if "id" not in reply and "method" in reply:
                continue
            if reply.get("id") != self.id or "error" in reply:
                raise RuntimeError(f"MCP {method}: {reply}")
            return reply["result"]

    def reference(self, arguments):
        result = self.rpc("tools/call", {"name": "model_reference", "arguments": arguments})
        value = result.get("structuredContent")
        if not isinstance(value, dict):
            raise ValueError("Missing native structuredContent")
        if result.get("isError"):
            # Preserve documented vocabulary gaps as native error evidence only.
            if not isinstance(value.get("error"), str) or not any(
                value["error"].startswith(f"unknown {label} {arguments[kind]};")
                for kind, label in (("command", "command"), ("query", "query"), ("feature", "feature type"))
                if kind in arguments
            ):
                raise RuntimeError(f"Native reference refused {arguments}: {value}")
        return value


def reference_pages(session, arguments):
    pages = []
    offset = 0
    while True:
        result = session.reference({**arguments, **({"offset": offset} if offset else {})})
        pages.append(result)
        if not result.get("truncated", False):
            return pages
        next_offset = result.get("next_offset")
        if type(next_offset) is not int or next_offset <= offset:
            raise ValueError("Nonadvancing reference pagination")
        offset = next_offset
        if len(pages) > 100:
            raise ValueError("Reference pagination limit exceeded")


def validate_names(values):
    if not isinstance(values, list) or not values:
        raise ValueError("Missing native vocabulary")
    if any(not isinstance(key, str) or not re.fullmatch(r"[A-Za-z0-9_.-]+", key) or key in {".", ".."} for key in values):
        raise ValueError("Unsafe native reference name")
    if len(set(values)) != len(values):
        raise ValueError("Duplicate vocabulary name")
    return sorted(values)


def collect(image):
    with Session(image) as session:
        initialized = session.rpc("initialize", {"protocolVersion": PROTOCOL, "capabilities": {}, "clientInfo": {"name": "cad-reference", "version": "1"}})
        if initialized.get("protocolVersion") != PROTOCOL:
            raise ValueError("Unexpected MCP protocol")
        session.send({"method": "notifications/initialized"})
        tools = session.rpc("tools/list")
        resources = session.rpc("resources/list")
        resource = session.rpc("resources/read", {"uri": "mitcad://reference/commands"})
        if tools.get("nextCursor") or resources.get("nextCursor"):
            raise ValueError("Unexpected paginated tools/resources list")
        if not isinstance(tools.get("tools"), list) or not any(x["name"] == "model_reference" for x in tools["tools"]):
            raise ValueError("Missing model_reference")
        contents = resource.get("contents", [])
        if len(contents) != 1 or not isinstance(contents[0].get("text"), str) or "add_feature" not in contents[0]["text"]:
            raise ValueError("Incomplete native command resource")
        outline = reference_pages(session, {})
        vocabulary = {plural: validate_names(outline[0][plural]) for plural in KINDS.values()}
        entries = {}
        for kind, plural in KINDS.items():
            entries[plural] = {}
            for key in vocabulary[plural]:
                result = reference_pages(session, {kind: key, "extended": True})
                if len(result) == 1 and isinstance(result[0].get("error"), str):
                    print(f"Native lookup gap: {kind} {key}", flush=True)
                elif any(page.get(kind) != key or page.get("permitted") is False for page in result):
                    raise ValueError(f"Wrong native reference entry: {kind} {key}")
                entries[plural][key] = result
            print(f"Captured {len(entries[plural])} {plural}", flush=True)
        return {"initialize": initialized, "tools": tools, "resources": resources,
                "resource": resource, "outline": outline, "vocabulary": vocabulary, "entries": entries}


def capture(image, version, upstream, out):
    if out.exists() and any(out.iterdir()):
        raise ValueError("Capture requires a new or empty version directory")
    subprocess.run(["docker", "pull", image], check=True)
    cli = subprocess.check_output(["docker", "run", "--rm", "--pull=never", image, "mitcad-cli", "--version"], text=True).strip()
    if not re.search(r"(?<![\w.])" + re.escape(version) + r"(?![\w.\-+])", cli):
        raise RuntimeError(f"Wrong Mitcad version: {cli}")
    first = collect(image)
    if first != collect(image):
        raise RuntimeError("Native reference changed between independent sessions")
    for field in ("initialize", "tools", "resources", "resource", "outline", "vocabulary"):
        write(out / f"{field}.json", first[field])
    for plural, entries in first["entries"].items():
        for key, pages in entries.items():
            write(out / plural / f"{key}.json", pages)
    manifest = {"backend": "mitcad", "version": version, "upstream_commit": upstream,
                "runtime_image": image, "cli_version": cli, "profile": "headless MCP",
                "protocol": PROTOCOL, "capture_method": "two equal independent sessions; read-only reference calls",
                "counts": {kind: len(names) for kind, names in first["vocabulary"].items()},
                "tool_count": len(first["tools"]["tools"]),
                "lookup_gaps": {plural: [key for key, pages in entries.items() if "error" in pages[0]] for plural, entries in first["entries"].items()},
                "command_schema_count": sum(any(page.get("schema") is not None for page in pages) for pages in first["entries"]["commands"].values())}
    write(out / "SOURCE.json", manifest)
    print(json.dumps(manifest, indent=2), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--image", required=True)
    p.add_argument("--version", required=True)
    p.add_argument("--upstream-commit", required=True)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    capture(a.image, a.version, a.upstream_commit, a.out)
