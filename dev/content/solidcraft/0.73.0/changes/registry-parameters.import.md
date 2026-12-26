{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parameters.import — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-parameters.import.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/parameters.import.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Parameters", "in_menu": true, "label": "Import Parameters", "tab": "Manage"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"text: CSV (header with name, expression, unit?, comment?) or JSON [{name, expression, unit?, comment?}] | path; all or nothing"
```

**0.73.0**

```json
"text: CSV (header with name, expression, unit?, comment?) or JSON [{name, expression, unit?, comment?}] | path; all or nothing → imported, errors, mate_warnings?: [one line for each assembly joint that held before and no longer does after the import: its name, the occurrences it joins and how far off it is, in the design's length unit; the import is kept; left out when every joint holds]"
```

Native metadata comparison only; runtime compatibility is not verified.
