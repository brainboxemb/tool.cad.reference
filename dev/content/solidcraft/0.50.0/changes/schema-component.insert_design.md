{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "component.insert_design — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-component.insert_design.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/component.insert_design.md)

[Current command](../commands/component.insert_design.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/format ` | See value pair 1 | See value pair 1 |
| ` /properties/options ` | **Not present** | `` {"additionalProperties": true, "default": null, "description": "The importer's declared options, as `file.import` takes them. Kept with the link.", "type": ["object", "null"]} `` |

#### Value pair 1: ` /properties/format `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "default": null,
  "description": "An installed importer plugin's `plugin.entry`, to read `path` with it instead of as a\ndesign (default: the importer that claims the file's extension, when `path` is not a\ndesign). The link keeps the plugin's id and version, so Update Links reads the file again\nwith it. Not with `configuration`.",
  "type": [
    "string",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
