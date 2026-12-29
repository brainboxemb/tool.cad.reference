{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "file.export_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-file.export_step.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.export_step.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /$defs/SketchCurvesParam ` | See value pair 1 | See value pair 1 |
| ` /properties/sketch_curves ` | See value pair 2 | See value pair 2 |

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
  "description": "The curves of sketches to write beside the bodies: true for every sketch the view shows, or\nthe sketches by name or id, hidden ones too. Each sketch is one named set of curves at its\nplace in the assembly; lines, arcs, circles, ellipses and splines are exact, and the reply's\n`warnings` name each curve that is not. Construction curves and points are left out. A\ndesign without bodies exports with it. Default: false, no curves."
}
```

Native metadata comparison only; runtime compatibility is not verified.
