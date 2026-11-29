{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "plugin.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-plugin.edit.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/plugin.edit.md)

[Current command](../commands/plugin.edit.md)

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/LogLevel ` | **Not present** | ` {"description": "The severity level of a message logged by a plugin guest.", "enum": ["debug", "info", "warn", "error"], "type": "string"} ` |
| ` /$defs/PluginMessage ` | See value pair 2 | See value pair 2 |
| ` /properties/messages ` | **Not present** | ` {"items": {"$ref": "#/$defs/PluginMessage"}, "type": "array"} ` |

#### Value pair 2: ` /$defs/PluginMessage `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "level": {
      "$ref": "#/$defs/LogLevel"
    },
    "message": {
      "type": "string"
    }
  },
  "required": [
    "level",
    "message"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
