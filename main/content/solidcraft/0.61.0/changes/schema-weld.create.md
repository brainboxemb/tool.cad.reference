{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "weld.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-weld.create.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/weld.create.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/WeldPickParams/properties/source ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/WeldPickSource"}, {"type": "null"}], "description": "On a spot weld's fixed point: the id it has in the system it came from, kept with the point."} ` |
| ` /$defs/WeldPickSource ` | See value pair 2 | See value pair 2 |
| ` /$defs/WeldTreatmentParams ` | See value pair 3 | See value pair 3 |
| ` /properties/nugget_depth ` | See value pair 4 | See value pair 4 |
| ` /properties/treatment ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/WeldTreatmentParams"}, {"type": "null"}], "description": "Pre-heat, post-weld heat treatment and low hydrogen, as the WPS or drawing gives them."} ` |
| ` /properties/wrap_corners ` | **Not present** | ` {"default": null, "description": "wrap corners (an edge weld's cap round its path's corners, not following the material).\nDefault: false.", "type": ["boolean", "null"]} ` |

#### Value pair 2: ` /$defs/WeldPickSource `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "additionalProperties": false,
  "description": "Where a spot weld's point came from. The id is used once in its system, and once among the\npoints with no system; a weld that repeats one is refused.",
  "properties": {
    "id": {
      "description": "The point's id there: 1 to 256 bytes of text.",
      "type": "string"
    },
    "system": {
      "default": null,
      "description": "The originating program or data set, as the user names it; never a file's path.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "id"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/WeldTreatmentParams `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "additionalProperties": false,
  "description": "A weld's treatment; at least one field set.",
  "properties": {
    "low_hydrogen": {
      "default": false,
      "description": "Low-hydrogen consumables and practice required.",
      "type": "boolean"
    },
    "preheat": {
      "default": null,
      "description": "Pre-heat, one plain line of at most 64 bytes, e.g. \"min 100 °C\".",
      "type": [
        "string",
        "null"
      ]
    },
    "pwht": {
      "default": null,
      "description": "Post-weld heat treatment, one plain line of at most 128 bytes.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "type": "object"
}
```

#### Value pair 4: ` /properties/nugget_depth `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "default": null,
  "description": "A seam weld's nugget depth: the fraction, over 0 and under 1, of each sheet it reaches\ninto. Omitted: half. Drawn when spot_look is ball (the nugget alone) or marks_ball.",
  "format": "double",
  "type": [
    "number",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
