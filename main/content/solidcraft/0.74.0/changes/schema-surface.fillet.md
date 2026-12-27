{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "surface.fillet — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-surface.fillet.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.fillet.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/HoldLine ` | See value pair 1 | See value pair 1 |
| ` /$defs/SketchRef ` | **Not present** | ` {"description": "A sketch's feature id (a number) or its name.", "type": ["number", "string"]} ` |
| ` /properties/hold ` | See value pair 3 | See value pair 3 |
| ` /properties/radius/$ref ` | ` "#/$defs/LengthExpr" ` | **Not present** |
| ` /properties/radius/anyOf ` | **Not present** | ` [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}] ` |
| ` /properties/radius/description ` | ` "The radius of the rolling ball, a length (> 0)." ` | `` "The radius of the rolling ball, a length (> 0). Required unless `hold` is given." `` |
| ` /required ` | ` ["a", "b", "radius"] ` | ` ["a", "b"] ` |

#### Value pair 1: ` /$defs/HoldLine `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "additionalProperties": false,
  "description": "A hold line: {\"sketch\": the sketch its curves are in, \"curves\": its curve ids in order, 1 to 1000}; a piece drawn in another sketch is {\"sketch\": <sketch>, \"curve\": <id>}, the pieces meeting end to end.",
  "properties": {
    "curves": {
      "anyOf": [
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
                "additionalProperties": false,
                "properties": {
                  "curve": {
                    "type": "string"
                  },
                  "sketch": {
                    "description": "The sketch the curve is in.",
                    "type": [
                      "number",
                      "string"
                    ]
                  }
                },
                "required": [
                  "sketch",
                  "curve"
                ],
                "type": "object"
              }
            ]
          },
          "maxItems": 1000,
          "minItems": 1,
          "type": "array"
        }
      ]
    },
    "sketch": {
      "$ref": "#/$defs/SketchRef"
    }
  },
  "required": [
    "sketch",
    "curves"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /properties/hold `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/HoldLine"
    },
    {
      "type": "null"
    }
  ],
  "description": "A hold line in place of `radius` (#30367): {\"sketch\": the sketch, \"curves\": its curve ids in\norder (a piece in another sketch as {\"sketch\", \"curve\"})}, a chain of curves on `a`'s face\n(each point taken to the nearest point of that face) running from one end of the seam to\nthe other. The round meets `a` along that line: at each point of it the radius is the\nrolling ball's that touches `a` there and `b` too, so it varies along the seam. The two\nsurfaces must meet along one seam between one face of each; a line that touches `b`, crosses\nthe seam, turns back along it or stops short of an end of it is refused, saying which. Draw it\nsmooth: a slight corner builds, one of more than a degree or so is refused as a corner."
}
```

Native metadata comparison only; runtime compatibility is not verified.
