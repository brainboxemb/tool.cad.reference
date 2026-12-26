{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "config.activate — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-config.activate.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/config.activate.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"row: a row's name, or its id from config.table — sets its parameter values and suppressions"
```

**0.73.0**

```json
"row: a row's name, or its id from config.table — sets its parameter values and suppressions; feature failures are listed in errors; refuse_failures?: true to refuse a failing row; reply?: full (default) or short (active row, row_count, errors, row diagnostics and created/changed/removed body names)"
```

Native metadata comparison only; runtime compatibility is not verified.
