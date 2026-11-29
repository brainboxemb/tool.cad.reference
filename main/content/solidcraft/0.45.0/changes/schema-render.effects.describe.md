{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "render.effects.describe — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-render.effects.describe.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/render.effects.describe.md)

[Current command](../commands/render.effects.describe.md)

## Input: introduced

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` (root) ` | ` null ` | ` {"$schema": "https://json-schema.org/draft/2020-12/schema", "additionalProperties": false, "description": "No parameters: an empty object, as the handlers take it.", "title": "NoParams", "type": "object"} ` |

## Output: introduced

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.43.0**

```json
null
```

**0.45.0**

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.effects.describe` returns: the creative looks and photographic defaults.",
  "properties": {
    "flare_source": {
      "description": "Where lens flare takes its light from.",
      "type": "string"
    },
    "limitations": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "looks": {
      "description": "One layer for each kind of look, with its default settings.",
      "items": {
        "additionalProperties": true,
        "type": "object"
      },
      "type": "array"
    },
    "maximum_look_layers": {
      "description": "The most look layers one job stacks.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "photographic_default": {
      "additionalProperties": true,
      "description": "The photographic presentation's default settings.",
      "type": "object"
    },
    "preserves": {
      "description": "What finishing never changes.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "storage": {
      "description": "Where a render job keeps its finishing.",
      "type": "string"
    }
  },
  "required": [
    "maximum_look_layers",
    "storage",
    "looks",
    "photographic_default",
    "flare_source",
    "preserves",
    "limitations"
  ],
  "title": "EffectsDescription",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
