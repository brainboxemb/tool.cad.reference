{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "render.aging.describe — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-render.aging.describe.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/render.aging.describe.md)

[Current command](../commands/render.aging.describe.md)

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
  "description": "What `render.aging.describe` returns: the surface aging presets and what aging does.",
  "properties": {
    "airborne": {
      "description": "What to use for dust in the air instead.",
      "type": "string"
    },
    "coordinate_space": {
      "description": "The space the aging patterns are laid out in.",
      "type": "string"
    },
    "limitations": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "maximum_layers": {
      "description": "The most aging layers one job stacks.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "order": {
      "description": "The order the layers apply in.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "preserves": {
      "description": "What aging never changes.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "presets": {
      "description": "One preset layer for each kind of aging.",
      "items": {
        "additionalProperties": true,
        "type": "object"
      },
      "type": "array"
    },
    "storage": {
      "description": "Where a render job keeps its aging stack.",
      "type": "string"
    },
    "target": {
      "description": "Which bodies a layer may apply to.",
      "type": "string"
    }
  },
  "required": [
    "maximum_layers",
    "storage",
    "order",
    "presets",
    "target",
    "coordinate_space",
    "preserves",
    "limitations",
    "airborne"
  ],
  "title": "AgingDescription",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
