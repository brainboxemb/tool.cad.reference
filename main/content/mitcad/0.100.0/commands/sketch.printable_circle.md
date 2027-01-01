{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.printable_circle",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.printable_circle.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.printable_circle.json)

Printable Circle: sketch.printable\_circle

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.printable_circle.json)

## Native command JSON Schema

Printable Circle: the profile of a hole printed lying down, a circle with a pointed cap. One major circular arc around center and two straight flanks, each Tangent to the arc where they meet, joined at the cap's tip; a construction axis from the center to the tip is Vertical, so the tip points along the sketch's +Y (orient the sketch so +Y is up from the print bed). With rotation the whole shape is turned about the center, counter-clockwise from +Y; the axis is then Vertical (0 or 180 degrees), Horizontal (90 or 270 degrees) or held by a driving angle dimension from the sketch's y axis to it (any other direction, the rotation's size within a half turn). The arc's Diameter and the Cap Angle (the angle between the flanks at the tip) are driving dimensions. Refused in words, nothing added, for a diameter of 0 or less and a cap angle of 0 or less, or of 180 degrees or more. Result: made (the arc, then the flank on the right and the one on the left, as seen from the center looking at the tip), dimensions (the diameter's, then the cap angle's, then the rotation's when it has one). Its reference: model\_reference \{"command": "sketch.printable\_circle"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center ` | ` string ` \| ` array ` of (` number \| string `) | Yes | Its center: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` cmd ` | ` "sketch.printable_circle" ` | Yes |  |  |
| ` diameter ` | ` number \| string ` | Yes | The circle's diameter, mm: a number, a parameter's name or an expression: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` cap_angle ` | ` number \| string ` | No | The angle between the flanks at the tip: a number in radians or a text with a unit ("120 deg"), a parameter's name or an expression; 90 degrees by default: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` construction ` | ` boolean ` | No | The outline as construction geometry (the axis is construction either way) | default: ` false ` |
| ` rotation ` | ` number \| string ` | No | The tip's direction, counter-clockwise from the sketch's +Y: a number in radians or a text with a unit ("-90 deg" points it along +X), a parameter's name or an expression; 0 (the tip along +Y) by default: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Structure: ` center `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cap_angle": "120 deg",
    "center": [
      0,
      0
    ],
    "cmd": "sketch.printable_circle",
    "diameter": 12,
    "sketch": "F1"
  },
  {
    "cap_angle": "120 deg",
    "center": [
      0,
      0
    ],
    "cmd": "sketch.printable_circle",
    "diameter": 12,
    "rotation": "-30 deg",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Printable Circle: the profile of a hole printed lying down, a circle with a pointed cap. One major circular arc around center and two straight flanks, each Tangent to the arc where they meet, joined at the cap's tip; a construction axis from the center to the tip is Vertical, so the tip points along the sketch's +Y (orient the sketch so +Y is up from the print bed). With rotation the whole shape is turned about the center, counter-clockwise from +Y; the axis is then Vertical (0 or 180 degrees), Horizontal (90 or 270 degrees) or held by a driving angle dimension from the sketch's y axis to it (any other direction, the rotation's size within a half turn). The arc's Diameter and the Cap Angle (the angle between the flanks at the tip) are driving dimensions. Refused in words, nothing added, for a diameter of 0 or less and a cap angle of 0 or less, or of 180 degrees or more. Result: made (the arc, then the flank on the right and the one on the left, as seen from the center looking at the tip), dimensions (the diameter's, then the cap angle's, then the rotation's when it has one). Its reference: model_reference {\"command\": \"sketch.printable_circle\"}.",
  "examples": [
    {
      "cap_angle": "120 deg",
      "center": [
        0,
        0
      ],
      "cmd": "sketch.printable_circle",
      "diameter": 12,
      "sketch": "F1"
    },
    {
      "cap_angle": "120 deg",
      "center": [
        0,
        0
      ],
      "cmd": "sketch.printable_circle",
      "diameter": 12,
      "rotation": "-30 deg",
      "sketch": "F1"
    }
  ],
  "properties": {
    "cap_angle": {
      "description": "The angle between the flanks at the tip: a number in radians or a text with a unit (\"120 deg\"), a parameter's name or an expression; 90 degrees by default: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "center": {
      "description": "Its center: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": [
              "number",
              "string"
            ]
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ]
    },
    "cmd": {
      "const": "sketch.printable_circle"
    },
    "construction": {
      "default": false,
      "description": "The outline as construction geometry (the axis is construction either way)",
      "type": "boolean"
    },
    "diameter": {
      "description": "The circle's diameter, mm: a number, a parameter's name or an expression: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "rotation": {
      "description": "The tip's direction, counter-clockwise from the sketch's +Y: a number in radians or a text with a unit (\"-90 deg\" points it along +X), a parameter's name or an expression; 0 (the tip along +Y) by default: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "center",
    "diameter"
  ],
  "title": "sketch.printable_circle",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

## Printable Circle: sketch.printable_circle

`sketch.printable_circle` draws the profile of a hole printed lying down:
a circle with a pointed cap, so that the hole's top needs no support.

```json
{"cmd": "sketch.printable_circle", "sketch": "F1", "center": [0, 0],
 "diameter": 12, "cap_angle": "120 deg"}
```

- Fields: `sketch`; `center`, a point input (an existing point `"p3"` is
  the centre; `[x, y]` makes one, its coordinates may be expressions);
  `diameter` (a value: a number in mm, a parameter's name or an
  expression); `cap_angle` (a value: a number in radians, a text with a
  unit such as `"120 deg"`, a parameter's name or an expression; 90
  degrees when left out); `construction` (bool, default false: the
  outline is construction geometry; the axis is construction either way);
  `rotation` (a value: a number in radians, a text with a
  unit such as `"-90 deg"`, a parameter's name or an expression; left out,
  the tip points along the sketch's +Y): the tip's direction,
  counter-clockwise from the sketch's +Y, so `"90 deg"` points it along
  -X, `"-90 deg"` along +X and `"180 deg"` along -Y. All three points turn
  about the same centre; the cap angle and the diameter stay independent
  of it.
- It makes normal sketch entities that share their points: one major
  circular arc around the centre, counter-clockwise from the left tangent
  point round the bottom to the right one; two lines from the tip, each to
  one end of the arc; and a construction line from the centre to the tip.
  Constraints: each line `tangent` to the arc, the construction line
  `vertical` (the tip along the sketch's +Y). With a `rotation` the
  construction line is held in the chosen direction instead, by one
  constraint as before: `vertical` for 0° and 180°, `horizontal` for 90°
  and 270° (within 1e-9 rad, whole turns either way), and otherwise a
  driving `angle` dimension (`Sketch1 rotation`) from the sketch's y axis
  (made when the sketch lacks it) to the construction line, `reverse_a`
  and `reverse_b` false: the rotation's size within a half turn either
  way, 30° for both `"30 deg"` and `"-30 deg"`; the side of the y axis
  the tip is placed on is kept by the solve, so a new value turns the tip
  on that side. A plain number becomes the angle measured (`"30 deg"`
  stays as typed); a value that names parameters stays a formula of them
  (`tilt` stays `tilt`, `-tilt` becomes `-(-tilt)`, past a half turn
  `360 deg - (…)` or `(…) - 360 deg`), so they still drive the direction.
  The tangent points of two
  tangents from one tip are always mirror images about the line through
  the centre and the tip, so the shape stays symmetric without a
  `symmetric` constraint, which would be redundant.
- Dimensions, both driving, each its own parameter (`Sketch1 diameter`,
  `Sketch1 cap angle`): the arc's `diameter`, and the `angle` between the
  two lines with `reverse_a` and `reverse_b` false, the interior angle at
  the tip. With the centre placed, the shape has 2 degrees of freedom
  left (its position), as a dimensioned circle has.
- Refused in words before anything is added: a diameter that is not more
  than 0 mm (`the diameter must be more than 0 mm, got 0 mm`) and a cap
  angle that is not more than 0° and less than 180° (`the cap angle must
  be more than 0° and less than 180°, got 180°`).
- Result: the sketch edit's answer; `made` the arc, then the line to the
  arc's end (the right one, looking from the centre at the tip) and the
  line to its start (the left one); `dimensions` the diameter's, then the
  cap angle's, then the rotation's angle dimension when it has one. One
  undo step, `Add Printable Circle to Sketch1`, the y axis made for the
  rotation included. A rotation that is no angle (`"12 mm"`, an unknown
  name) is refused before anything is added.
- Code: `SketchEdit::printable_circle` in
  `core/sketch/src/printable_circle.rs`; `PrintableCircle` of
  `SketchCommand` in `core/model-api/src/sketch.rs`. Tests: the crate's
  own (`printable_circle.rs`: the points, the refusals) and
  `core/model-tests/sketch-curves/src/sketch_printable_circle_3791_tests.rs`
  (a Ø12 mm, 120° outline; the angle changed to 90° and the
  diameter changed; parameters, save and reopen; one undo and redo; the
  refusals; construction; an existing centre point; an upright sketch on
  XZ whose tip points up, its profile cutting a horizontal bore; the
  rotations 0°, 90°, -90°, 180° and oblique ones on three sketch planes,
  their holds, changed values, a held centre, a parameter, undo and the
  refusals of a rotation).
