{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "material.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-material.inspect.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/material.inspect.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /description ` | ` "Read a material, built-in or this design's: its density, default look and physical card,\nwith the card's check and how its density compares. The design doesn't change." ` | ` "Read a material, built-in or this design's: its density, default look, contact properties and physical card,\nwith the card's check and how its density compares. The design doesn't change." ` |

## Output: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/MaterialContact ` | See value pair 1 | See value pair 1 |
| ` /properties/contact ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/MaterialContact"}, {"type": "null"}], "description": "How it touches others in a simulation (`material.contact`); `null` when it has no such values."} `` |
| ` /required ` | ` ["name", "density_g_cm3", "appearance", "user", "physical_card"] ` | ` ["name", "density_g_cm3", "appearance", "contact", "user", "physical_card"] ` |

#### Value pair 1: ` /$defs/MaterialContact `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "description": "A material's contact properties as `material.contact` and `material.inspect` return them.",
  "properties": {
    "dynamic_friction": {
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "restitution": {
      "format": "double",
      "type": "number"
    },
    "static_friction": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "static_friction",
    "dynamic_friction",
    "restitution"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
