{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sheet.convert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sheet.convert.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sheet.convert.md)

[Current command](../commands/sheet.convert.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/MaterialSide ` | **Not present** | ` {"description": "inside or outside, in any case.", "pattern": "^([Ii][Nn][Ss][Ii][Dd][Ee]\|[Oo][Uu][Tt][Ss][Ii][Dd][Ee])$", "type": "string"} ` |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/bends/description ` | See value pair 3 | See value pair 3 |
| ` /properties/body/description ` | ` "The body to convert." ` | ` "The body to convert: a solid or a surface body." ` |
| ` /properties/direction ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/MaterialSide"}, {"type": "null"}], "description": "The side of the faces the material lies on: inside (default) or outside."} ` |
| ` /properties/engrave ` | See value pair 6 | See value pair 6 |
| ` /properties/face/$ref ` | ` "#/$defs/FaceRef" ` | **Not present** |
| ` /properties/face/anyOf ` | **Not present** | ` [{"$ref": "#/$defs/FaceRef"}, {"type": "null"}] ` |
| ` /properties/face/description ` | `` "Its large flat face (a plate), or the face that stays put (with `bends`)." `` | `` "A face of the sheet: the sheet is this face, `faces`, and every face a bend joins to them.\nDefault: every face but `skip`." `` |
| ` /properties/faces ` | **Not present** | `` {"description": "More faces of the sheet, with `face`.", "items": {"$ref": "#/$defs/FaceRef"}, "type": ["array", "null"]} `` |
| ` /properties/rule/description ` | ` "The sheet metal rule, by name. Default: the active rule. A plate keeps its own thickness." ` | ` "The sheet metal rule, by name. Default: the active rule." ` |
| ` /properties/skip ` | **Not present** | ` {"description": "The faces left out of the sheet, where no face is picked.", "items": {"$ref": "#/$defs/FaceRef"}, "type": ["array", "null"]} ` |
| ` /required ` | ` ["body", "face"] ` | ` ["body"] ` |

#### Value pair 2: ` /description `

**0.43.0**

```json
"Turn a body into sheet metal. Without `bends`, a plate of even thickness: its large flat face\nbecomes the sheet, holes become cut-outs and recesses in one face up to half the thickness\ndeep (an engraved label) become pockets. With `bends`, a solid or shelled body: `face` stays\nput and the flat faces reached from it across those edges become the sheet; a shell keeps its\nthickness, a solid takes the rule's inward, and edges between two of those faces that are no\nbends are cut open with the rule's gap. `participants` changes nothing."
```

**0.45.0**

```json
"Convert to Sheet Metal (#6748): surfaces become the rule's sheet. The surfaces are the faces\nof a solid or a surface body: every face but the `skip`ped ones, or with `face` (and `faces`)\nthose and every face a bend joins to them, each a panel however thin the body (Recognize reads\na body that is sheet metal already). The sharp edges at `bends` become bends, and every other\nsharp edge between two faces of the sheet is cut open with the rule's gap; a cylinder modelled\nbetween two planes is a bend, and other cylinders and cones are rolls. The faces of a recess\npicked to `engrave` are a pocket of the panel round it. The thickness, radius and reliefs are\nthe rule's, whatever the body's; the material lies on the faces' `direction` side, and panels\nwhose material would overlap are refused. `participants` changes nothing."
```

#### Value pair 3: ` /properties/bends/description `

**0.43.0**

```json
"The sharp edges that become bends of the rule's radius at their virtual sharp. A point in\nthe middle of a chamfer between two faces, or on a bend modelled with its radius (a\ncylinder tangent to two flat faces, either skin), makes it one bend. Default: none (a\nplate)."
```

**0.45.0**

```json
"The sharp edges that become bends of the rule's radius at their virtual sharp. A point on\na bend modelled with its radius (a cylinder tangent to two flat faces) picks that bend.\nDefault: none."
```

#### Value pair 6: ` /properties/engrave `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "The walls and floors of recesses in faces of the sheet, kept as engravings: each recess a\npocket of the panel round it, as deep as its floor lies, not panels of its own. Default:\nnone (a recess's faces are panels).",
  "items": {
    "$ref": "#/$defs/FaceRef"
  },
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
