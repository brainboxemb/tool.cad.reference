{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "plugin.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-plugin.check.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/plugin.check.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/Entry/properties/description ` | **Not present** | ` {"description": "Plain text summary shown in the install review.", "maxLength": 240, "type": ["string", "null"]} ` |
| ` /$defs/Entry/properties/host_ui ` | See value pair 2 | See value pair 2 |
| ` /$defs/Entry/properties/title ` | **Not present** | ` {"description": "Plain text shown in the install review; absent uses the entry id.", "maxLength": 80, "minLength": 1, "type": ["string", "null"]} ` |

#### Value pair 2: ` /$defs/Entry/properties/host_ui `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "`Some(false)`: the entry has no item in the Model tab's Plugins group or the Plugins menu, and\ndeclares no slots. It stays a `<plugin>.<entry>` command for MCP, scripts and panels. None\nand `Some(true)` follow slot placement.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
