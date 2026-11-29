"""Generate command pages from exact registry records and optional typed evidence."""
from collections import defaultdict
from .history import history_html
from html import escape
import json


def formatted(value):
    return escape(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True))


def detail(base, backend, version, record, versions, target, page, history=None):
    key = record["id"]
    label = str(record.get("label", key))
    body = [
        '<nav><a href="../">Version catalog</a> · <a href="../../../">Reference index</a> · '
        f'<a href="{escape(key)}.json">Raw command JSON</a></nav>',
        f'<h1>{escape(label)}</h1><p><code>{escape(key)}</code> · {escape(backend)} {escape(version)}</p>',
        '<h2>Parameters</h2>',
        f'<pre>{escape(str(record.get("params", "No parameter metadata in registry")))}</pre>',
        '<h2>Registry metadata</h2><table>',
    ]
    for field, value in sorted(record.items()):
        if field not in {"id", "label", "params"}:
            body.append(f'<tr><th>{escape(field)}</th><td><code>{formatted(value)}</code></td></tr>')
    body.append("</table>")
    path = base / "describe" / f"{key}.json"
    body.append("<h2>Typed command contract</h2>")
    if path.is_file():
        payload = json.loads(path.read_text(encoding="utf-8"))
        matches = [row for row in payload if isinstance(row, dict) and row.get("id") == key] if isinstance(payload, list) else []
        if len(matches) != 1:
            raise ValueError(f"Unexpected describe response for {key}: {path}")
        contract = matches[0]
        body.append(f'<p><a href="../describe/{escape(key)}.json">Exact engine.describe response (JSON)</a></p>')
        for field in ("input", "output"):
            if field in contract:
                body.append(f"<h3>{field.title()} JSON Schema</h3>")
                if contract[field] is None:
                    body.append("<p>Upstream returned null: no typed schema is published for this field.</p>")
                else:
                    body.append(f"<pre>{formatted(contract[field])}</pre>")
    else:
        body.append("<p>Typed schema not captured for this version and command. The registry parameter summary above is not a full JSON Schema.</p>")
    if history:
        body.append(history_html(history, version, key))
    body.append("<h2>Other versions</h2><ul>")
    for item in versions:
        other = item["version"]
        if other != version and (target / backend / other / "commands" / f"{key}.json").is_file():
            body.append(f'<li><a href="../../{escape(other)}/commands/{escape(key)}.html">{escape(other)}</a></li>')
    body.append("</ul><p><small>Registry and schema metadata are not runtime behavior verification.</small></p>")
    (base / "commands" / f"{key}.html").write_text(page(f"{key} — {version}", "".join(body)), encoding="utf-8")


def catalog(records):
    groups = defaultdict(list)
    for record in records:
        groups[record["id"].split(".", 1)[0]].append(record)
    parts = ['<h2>Command registry</h2><label for="filter">Find command or parameter</label><br><input id="filter" type="search" placeholder="e.g. sketch, extrude, radius">']
    for group, rows in sorted(groups.items()):
        parts.append(f'<section class="group"><h3>{escape(group)} ({len(rows)})</h3><table><thead><tr><th>Command ID</th><th>Label</th><th>Parameters</th></tr></thead><tbody>')
        for row in rows:
            key = row["id"]
            parts.append(f'<tr class="command"><td><a href="commands/{escape(key)}.html"><code>{escape(key)}</code></a></td><td>{escape(str(row.get("label", "")))}</td><td>{escape(str(row.get("params", "")))}</td></tr>')
        parts.append("</tbody></table></section>")
    parts.append("""<script>
document.getElementById('filter').addEventListener('input', function() {
  const q = this.value.trim().toLowerCase();
  document.querySelectorAll('.group').forEach(group => {
    let count = 0;
    group.querySelectorAll('.command').forEach(row => {
      row.hidden = !row.textContent.toLowerCase().includes(q);
      if (!row.hidden) count++;
    });
    group.hidden = count === 0;
  });
});
</script>""")
    return "".join(parts)
