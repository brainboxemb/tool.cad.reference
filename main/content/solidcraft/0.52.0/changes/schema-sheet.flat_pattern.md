{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "sheet.flat_pattern — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-sheet.flat_pattern.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/sheet.flat_pattern.md)

[Current command](../commands/sheet.flat_pattern.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/FlatHardware ` | See value pair 1 | See value pair 1 |
| ` /$defs/HardwareKindParam ` | See value pair 2 | See value pair 2 |
| ` /properties/hardware ` | **Not present** | ` {"description": "The mounting holes of press-in hardware the flat has, in the order they were cut. Left out\nwhen none.", "items": {"$ref": "#/$defs/FlatHardware"}, "type": "array"} ` |

#### Value pair 1: ` /$defs/FlatHardware `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "The mounting hole of press-in hardware (a nut, stud or standoff) in the flat pattern\n(`sheet.hardware`, #17752).",
  "properties": {
    "feature": {
      "description": "The hole feature's id (a pattern's or mirror's, for a copy).",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "hole_diameter": {
      "description": "The hole's diameter, in mm.",
      "format": "double",
      "type": "number"
    },
    "kind": {
      "$ref": "#/$defs/HardwareKindParam",
      "description": "The kind of hardware."
    },
    "length": {
      "description": "A stud's or standoff's length, in mm; null for a nut.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "part": {
      "description": "The part id a component or a drawing can name it by (`nut.m3`).",
      "type": "string"
    },
    "position": {
      "description": "The hole's centre in the flat pattern, in mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "thread": {
      "description": "The thread (`M3`).",
      "type": "string"
    }
  },
  "required": [
    "feature",
    "kind",
    "thread",
    "length",
    "part",
    "position",
    "hole_diameter"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/HardwareKindParam `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "What press-in hardware a mounting hole is for (`sheet.hardware`'s `kind`).",
  "oneOf": [
    {
      "const": "nut",
      "description": "A self-clinching nut.",
      "type": "string"
    },
    {
      "const": "flush_nut",
      "description": "A self-clinching nut that ends flush with the sheet on its far side.",
      "type": "string"
    },
    {
      "const": "stud",
      "description": "A self-clinching stud; needs `length`.",
      "type": "string"
    },
    {
      "const": "standoff",
      "description": "A self-clinching standoff; needs `length`.",
      "type": "string"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
