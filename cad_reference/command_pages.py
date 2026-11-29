"""Generate command pages from exact registry records and optional typed evidence."""
from collections import defaultdict
from .history import history_html
from .schema_view import schema_section
from html import escape
import json


def formatted(value):
    return escape(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True))


def detail(base, backend, version, record, versions, target, page, history=None):
    key = record["id"]
    label = str(record.get("label", key))
    body = ['<article class="api-detail">', 
        f'<nav class="api-eyebrow"><a href="../../../">Reference</a> / <a href="../../">{escape(backend.title())}</a> / <a href="../">{escape(version)}</a> / {escape(key.split(".", 1)[0])}</nav><h1><code>{escape(key)}</code></h1>',
    ]
    metadata = [
        '<details class="api-disclosure" id="registry"><summary>Registry metadata and original parameter summary</summary>',
        f'<pre>{escape(str(record.get("params", "No parameter metadata in registry")))}</pre>',
        f'<p><a href="{escape(key)}.json">Raw command JSON</a></p><table>',
    ]
    for field, value in sorted(record.items()):
        if field not in {"id", "label", "params"}:
            metadata.append(f'<tr><th>{escape(field)}</th><td><code>{formatted(value)}</code></td></tr>')
    metadata.append("</table></details>")
    path = base / "describe" / f"{key}.json"
    links = '<div class="section-links"><a href="#input">Input</a><a href="#output">Output</a><a href="#registry">Registry</a><a href="#history">Version history</a></div>'
    if path.is_file():
        payload = json.loads(path.read_text(encoding="utf-8"))
        matches = [row for row in payload if isinstance(row, dict) and row.get("id") == key] if isinstance(payload, list) else []
        if len(matches) != 1:
            raise ValueError(f"Unexpected describe response for {key}: {path}")
        contract = matches[0]
        input_schema = contract.get("input")
        description = input_schema.get("description") if isinstance(input_schema, dict) else None
        body.append(f'<p class="api-subtitle">{escape(description or label)}</p>')
        body.append(links)
        body.append(f'<p class="source-links"><a href="../describe/{escape(key)}.json">Exact engine.describe JSON</a> · <a href="{escape(key)}.json">Registry JSON</a></p>')
        for field in ("input", "output"):
            if field in contract:
                body.append(schema_section(contract[field], f"{field.title()} JSON Schema", anchor=field, show_description=field != "input"))
    else:
        body.append(f'<p class="api-subtitle">{escape(label)}</p>')
        body.append("<p>Typed schema not captured for this version and command. The registry parameter summary is not a full JSON Schema.</p>")
    body.extend(metadata)
    body.append('<div id="history">')
    if history:
        body.append(history_html(history, version, key))
    body.append("<details class=\"api-disclosure\"><summary>Other available versions</summary><ul>")
    for item in versions:
        other = item["version"]
        if other != version and (target / backend / other / "commands" / f"{key}.json").is_file():
            body.append(f'<li><a href="../../{escape(other)}/commands/{escape(key)}.html">{escape(other)}</a></li>')
    body.append("</ul></details></div><p><small>Registry and schema metadata are not runtime behavior verification.</small></p></article>")
    (base / "commands" / f"{key}.html").write_text(page(f"{key} — {version}", "".join(body)), encoding="utf-8")


def catalog(records):
    groups = defaultdict(list)
    for record in records:
        groups[record["id"].split(".", 1)[0]].append(record)
    parts = ['<h2 id="commands">Command registry</h2><div class="catalog-toolbar"><label>Search commands or parameters<input id="filter" type="search" placeholder="e.g. sketch, extrude, radius"></label><label>Namespace<select id="namespace"><option value="">All namespaces</option>']
    for group, rows in sorted(groups.items()):
        parts.append(f'<option value="{escape(group)}">{escape(group)} ({len(rows)})</option>')
    parts.append('</select></label><p id="result-count" role="status"></p></div>')
    for group, rows in sorted(groups.items()):
        parts.append(f'<section class="group" data-namespace="{escape(group)}"><h3>{escape(group)} <span class="muted">({len(rows)})</span></h3><div class="table-scroll"><table class="catalog-table"><thead><tr><th>Command ID</th><th>Label</th><th>Parameter summary</th></tr></thead><tbody>')
        for row in rows:
            key = row["id"]
            parts.append(f'<tr class="command"><td><a href="commands/{escape(key)}.html"><code>{escape(key)}</code></a></td><td>{escape(str(row.get("label", "")))}</td><td class="param-summary"><div>{escape(str(row.get("params", "")))}</div></td></tr>')
        parts.append("</tbody></table></div></section>")
    parts.append("""<script>
function filterCatalog() {
  const q = document.getElementById('filter').value.trim().toLowerCase();
  const ns = document.getElementById('namespace').value;
  let total = 0;
  document.querySelectorAll('.group').forEach(group => {
    let count = 0;
    group.querySelectorAll('.command').forEach(row => {
      row.hidden = (ns !== '' && ns !== group.dataset.namespace) || !row.textContent.toLowerCase().includes(q);
      if (!row.hidden) count++;
    });
    total += count;
    group.hidden = count === 0;
  });
  document.getElementById('result-count').textContent = total + ' matching commands';
}
document.getElementById('filter').addEventListener('input', filterCatalog);
document.getElementById('namespace').addEventListener('change', filterCatalog);
const requestedNamespace = new URLSearchParams(location.search).get('namespace');
if (requestedNamespace && Array.from(document.getElementById('namespace').options).some(option => option.value === requestedNamespace)) {
  document.getElementById('namespace').value = requestedNamespace;
}
filterCatalog();
</script>""")
    return "".join(parts)
