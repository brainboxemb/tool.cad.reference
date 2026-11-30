{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "component.activate.parent — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-component.activate.parent.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/component.activate.parent.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Make the parent of the active component the active one, at the placement the active one sits\nin: one level up a call, the design at the top. Refused while the design itself is active. A\nchange of what is active, not an undo step. Replies as `component.activate` does.",
    "title": "ActivateParentParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `component.activate` and `component.activate.parent` return.",
    "properties": {
      "active": {
        "description": "The active component now, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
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
      "active"
    ],
    "title": "ActivateResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
