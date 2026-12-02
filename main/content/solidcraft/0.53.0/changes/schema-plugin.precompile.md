{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "plugin.precompile — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-plugin.precompile.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/plugin.precompile.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "plugin": {
        "type": "string"
      }
    },
    "required": [
      "plugin"
    ],
    "title": "PrecompileParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "CacheStatus": {
        "enum": [
          "already",
          "written"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "cached": {
        "$ref": "#/$defs/CacheStatus"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "plugin": {
        "type": "string"
      },
      "seconds": {
        "format": "double",
        "type": "number"
      },
      "version": {
        "type": "string"
      }
    },
    "required": [
      "plugin",
      "version",
      "cached",
      "seconds"
    ],
    "title": "PrecompileResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
