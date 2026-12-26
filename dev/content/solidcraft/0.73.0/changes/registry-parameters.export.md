{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parameters.export — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-parameters.export.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/parameters.export.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Parameters", "in_menu": true, "label": "Export Parameters", "tab": "Manage"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"format?: csv|json (default csv, or from the path), path?: write to a file → text"
```

**0.73.0**

```json
"format?: csv|json (default csv, or from the path), path?: write to a file, include_model?: bool (default false: user parameters only; true: also report sketch dimensions, named driven dimensions and feature inputs, with source, owner and input) → text, not_exported (dimension parameters left out), note (when nothing was written)"
```

Native metadata comparison only; runtime compatibility is not verified.
