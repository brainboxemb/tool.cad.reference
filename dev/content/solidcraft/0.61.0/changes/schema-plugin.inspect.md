{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "plugin.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-plugin.inspect.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/plugin.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/PanelSpec/properties/default_height ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/PanelSpec/properties/default_height `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "The height in points the panel opens at when it is first docked. The host clamps it to\nits own bounds, and the user's resizing wins afterwards. Without it the host's default holds.",
  "format": "float",
  "type": [
    "number",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
