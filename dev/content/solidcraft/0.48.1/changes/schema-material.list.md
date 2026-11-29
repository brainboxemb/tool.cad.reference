{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "material.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-material.list.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/material.list.md)

[Current command](../commands/material.list.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/CardModuli/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/CardValidation/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/DensityComparison/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ListedMaterial/anyOf ` | See value pair 4 | See value pair 4 |
| ` /$defs/LookReply/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/MaterialReply/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/PbrReply/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 4: ` /$defs/ListedMaterial/anyOf `

**0.45.0**

```json
[
  {
    "description": "A built-in material.",
    "properties": {
      "density_g_cm3": {
        "description": "Its density (g/cm³).",
        "format": "double",
        "type": "number"
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "name",
      "density_g_cm3"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/MaterialReply",
    "description": "One this design defines, with `user` true, its look and its physical card when it has\none."
  }
]
```

**0.48.1**

```json
[
  {
    "description": "A built-in material.",
    "properties": {
      "density_g_cm3": {
        "description": "Its density (g/cm³).",
        "format": "double",
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "name",
      "density_g_cm3"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/MaterialReply",
    "description": "One this design defines, with `user` true, its look and its physical card when it has\none."
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
