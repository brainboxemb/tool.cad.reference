{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "file.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-file.export.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.export.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /$defs/SketchCurvesParam ` | See value pair 1 | See value pair 1 |
| ` /properties/sketch_curves ` | See value pair 2 | See value pair 2 |
| ` /properties/sketch_curves_only ` | **Not present** | `` {"default": null, "description": "With `sketch_curves`: true writes the curves alone, without a body. Refused with a non-empty\n`bodies` and with `visible_only`. Default: false, the bodies too.", "type": ["boolean", "null"]} `` |

#### Value pair 1: ` /$defs/SketchCurvesParam `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "anyOf": [
    {
      "type": "boolean"
    },
    {
      "type": "string"
    },
    {
      "items": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "minimum": 0,
            "type": "integer"
          }
        ]
      },
      "maxItems": 10000,
      "type": "array"
    }
  ],
  "description": "True for the sketches the view shows, the name of one sketch, or a list of names and ids. In the list a number is an id; a string is an exact name, then an id."
}
```

#### Value pair 2: ` /properties/sketch_curves `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/SketchCurvesParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "STEP and IGES (SolidCraft's own writers) only: the curves of sketches to write beside the\nbodies, as `file.export_step` has it: true for every sketch the view shows, or the sketches\nby name or id. In IGES each sketch is one named group, where the design shows it. Default:\nfalse, no curves; refused for the other formats."
}
```

Native metadata comparison only; runtime compatibility is not verified.
