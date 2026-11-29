{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "timeline.export_script — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-timeline.export_script.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/timeline.export_script.md)

[Current command](../commands/timeline.export_script.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/absolute_path ` | See value pair 1 | See value pair 1 |
| ` /properties/bytes ` | **Not present** | `` {"description": "With `path`: the size of the file written, in bytes.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /properties/omitted/description ` | ` "What the script leaves out (appearances, folders, views, configurations, print-face\nassignments…)." ` | ` "What the script leaves out (appearances, folders, views, configurations a replay cannot rebuild, print-face\nassignments…)." ` |
| ` /properties/path/description ` | ` "The file written, or null." ` | `` "The file written, as the call's `path` gave it, or null." `` |

#### Value pair 1: ` /properties/absolute_path `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "With `path`: the file written as an absolute path (a relative `path` resolved against the\nfolder SolidCraft runs in; on Linux and macOS a `..` is kept, as a symbolic link before\nit would make removing it name another file). Left out when it can't be worked out: in browser storage,\nor when that folder's name isn't valid UTF-8.",
  "type": [
    "string",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
