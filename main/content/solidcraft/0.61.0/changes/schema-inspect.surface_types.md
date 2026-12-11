{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "inspect.surface_types — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-inspect.surface_types.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.surface_types.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Show or hide the Surface Types colours (`inspect.surface_types`), the Inspect panel's toggle.",
    "properties": {
      "enabled": {
        "description": "True colours every face by how the kernel holds it, false shows the model's own looks;\nleft out, the command toggles them.",
        "type": "boolean"
      }
    },
    "title": "SurfaceTypesParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `inspect.surface_types` returns: whether the Surface Types colours are shown now.",
    "properties": {
      "enabled": {
        "description": "Whether every face is coloured by how the kernel holds it. A view setting: never saved\nwith the design, and no appearance is changed.",
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "enabled"
    ],
    "title": "SurfaceTypesResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
