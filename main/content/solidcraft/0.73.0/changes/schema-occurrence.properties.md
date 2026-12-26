{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "occurrence.properties — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-occurrence.properties.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/occurrence.properties.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/with ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/with `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Other placements measured together with this one (at most 256), each as occurrence ids\nfrom the top of the design: `bodies` and `total` then cover them all, and `placements`\nhas a row for each. A placement inside another of them is refused.",
  "items": {
    "$ref": "#/$defs/OccurrencePath"
  },
  "type": [
    "array",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/PlacementRow ` | See value pair 1 | See value pair 1 |
| ` /properties/placements ` | **Not present** | `` {"description": "With `with`: one row per placement measured, this one first. Left out otherwise.", "items": {"$ref": "#/$defs/PlacementRow"}, "type": "array"} `` |

#### Value pair 1: ` /$defs/PlacementRow `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "One of the placements `occurrence.properties` measured together (`with`): what its bodies\nadd to the totals.",
  "properties": {
    "area_mm2": {
      "description": "The area of all its bodies (mm²).",
      "format": "double",
      "type": "number"
    },
    "body_count": {
      "description": "How many bodies were measured under it.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "mass_g": {
      "description": "The mass of its closed bodies (g).",
      "format": "double",
      "type": "number"
    },
    "name": {
      "description": "Its name.",
      "type": [
        "string",
        "null"
      ]
    },
    "occurrence": {
      "description": "The occurrence, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "path": {
      "description": "Its placement, as occurrence ids from the top.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "volume_mm3": {
      "description": "The volume of its closed bodies (mm³).",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "occurrence",
    "path",
    "name",
    "body_count",
    "mass_g",
    "volume_mm3",
    "area_mm2"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
