{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sheet.flange — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-sheet.flange.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/sheet.flange.md)

[Current command](../commands/sheet.flange.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/BendReliefShape ` | See value pair 1 | See value pair 1 |
| ` /$defs/ContourOrientation ` | **Not present** | ` {"description": "center, side1 or side2, lower case.", "enum": ["center", "side1", "side2"]} ` |
| ` /properties/bend_relief_shape ` | See value pair 3 | See value pair 3 |
| ` /properties/orientation ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/ContourOrientation"}, {"type": "null"}], "description": "Contour: where the chain lies across the sheet thickness. Default: side1."} ` |
| ` /properties/symmetric ` | **Not present** | `` {"default": null, "description": "Contour: the flange runs `distance` each way across the sketch plane (twice as wide).\nDefault: false.", "type": ["boolean", "null"]} `` |

#### Value pair 1: ` /$defs/BendReliefShape `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "description": "rectangular, obround or tear, in any case (blanks around it are ignored).",
  "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Rr][Ee][Cc][Tt][Aa][Nn][Gg][Uu][Ll][Aa][Rr]|[Oo][Bb][Rr][Oo][Uu][Nn][Dd]|[Tt][Ee][Aa][Rr])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
  "type": "string"
}
```

#### Value pair 3: ` /properties/bend_relief_shape `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/BendReliefShape"
    },
    {
      "type": "null"
    }
  ],
  "description": "Edge: the shape of the bend relief beside these flanges' bend ends where the sheet runs on\npast them (rectangular, obround or tear), in place of the rule's. Refused on a base or\ncontour flange."
}
```

Native metadata comparison only; runtime compatibility is not verified.
