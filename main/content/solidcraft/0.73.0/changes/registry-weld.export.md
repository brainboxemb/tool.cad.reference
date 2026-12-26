{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.export — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-weld.export.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/weld.export.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"format?: csv|json (default: by the path's ending, else json); path?: the file to write (left out: the text comes back as text); bom?: true (csv only: a UTF-8 byte order mark first, for Excel); ids?: [weld identities]; numbers?: [weld numbers]; process?: [ISO 4063 texts as saved]; weld_type?: [types]; statuses?: [built|no_longer_fits|lost|ambiguous|failed|suppressed] (each filter given narrows the list; a weld that does not exist is refused); with_status?: true (fill status and status_reason as weld.status gives them: each weld built on a copy of the design, which takes longer; statuses does it too) → {format, welds, rows? (csv), path?, text?}. Every saved weld is listed in number order, whether it builds or not: id, number, label, weld_type, process, position, wps, execution_class, quality, ndt, filler, tail_text, joint_length_mm, deposited_length_mm, passes, layer_count, pass_total, status, status_reason, and for each side its size and spans. JSON nests the sides in the weld; CSV has one row a side with the weld's values repeated. A value the record does not hold is null in JSON and empty in CSV (execution_class and joint_length_mm always in this version; status and status_reason unless with_status or statuses is given). Nothing is changed; nothing is built unless the status is asked for."
```

**0.73.0**

```json
"format?: csv|json (default: by the path's ending, else json); path?: the file to write (left out: the text comes back as text); bom?: true (csv only: a UTF-8 byte order mark first, for Excel); ids?: [weld identities]; numbers?: [weld numbers]; process?: [ISO 4063 texts as saved]; weld_type?: [types]; statuses?: [built|no_longer_fits|lost|ambiguous|failed|suppressed|converted] (each filter given narrows the list; a weld that does not exist is refused); with_status?: true (fill status and status_reason as weld.status gives them: each weld built on a copy of the design, which takes longer; statuses does it too) → {format, welds, rows? (csv), path?, text?}. Every saved weld is listed in number order, whether it builds or not: id, number, label, weld_type, process, position, wps, execution_class, quality, ndt, filler, tail_text, joint_length_mm, deposited_length_mm, passes, layer_count, pass_total, status, status_reason, and for each side its weld_type, size, spans and deposited_length_mm (an intermittent weld's lengths as laid on its joint: none left out or cut off is counted). JSON nests the sides in the weld; CSV has one row a side with the weld's values repeated. A value the record does not hold is null in JSON and empty in CSV (execution_class where the design has none, joint_length_mm always in this version; status and status_reason unless with_status or statuses is given). passes: as saved, else as the weld lays them by itself. Nothing is changed."
```

Native metadata comparison only; runtime compatibility is not verified.
