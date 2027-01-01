{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.fit_lines_and_arcs",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.fit_lines_and_arcs.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.fit_lines_and_arcs.json)

Sketch repair for imported outlines

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.fit_lines_and_arcs.json)

## Native command JSON Schema

Fit to Lines and Arcs: stretches of curves joined smoothly (turning by at most max\_angle where two meet) that have a spline, a conic, an ellipse or an elliptical arc, or three lines or more, become lines, arcs and circles within tolerance; the new curves end at the stretch's old end points. With keep\_originals the fitted curves stay as construction geometry. Result: changed, repair \{replaced, made, lines, arcs, circles, deviation, tolerance, max\_angle, keep\_originals\}. Its reference: model\_reference \{"command": "sketch.fit\_lines\_and\_arcs"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.fit_lines_and_arcs" ` | Yes |  |  |
| ` curves ` | ` array ` of (` string `) | No | Only these curves (c\<n\>); all the sketch's own profile curves when left out |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` keep_originals ` | ` boolean ` | No | Keep the fitted curves as construction geometry | default: ` false ` |
| ` max_angle ` | ` number ` | No | A join turning by more is a corner kept, degrees; default 30 |  |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` tolerance ` | ` number ` | No | The largest distance of the new curves from the old, mm; default 0.01 |  |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.fit_lines_and_arcs",
    "keep_originals": true,
    "sketch": "F1",
    "tolerance": 0.02
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Fit to Lines and Arcs: stretches of curves joined smoothly (turning by at most max_angle where two meet) that have a spline, a conic, an ellipse or an elliptical arc, or three lines or more, become lines, arcs and circles within tolerance; the new curves end at the stretch's old end points. With keep_originals the fitted curves stay as construction geometry. Result: changed, repair {replaced, made, lines, arcs, circles, deviation, tolerance, max_angle, keep_originals}. Its reference: model_reference {\"command\": \"sketch.fit_lines_and_arcs\"}.",
  "examples": [
    {
      "cmd": "sketch.fit_lines_and_arcs",
      "keep_originals": true,
      "sketch": "F1",
      "tolerance": 0.02
    }
  ],
  "oneOf": [
    {
      "required": [
        "sketch"
      ]
    },
    {
      "required": [
        "drawing_sketch"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.fit_lines_and_arcs"
    },
    "curves": {
      "description": "Only these curves (c<n>); all the sketch's own profile curves when left out",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "drawing_sketch": {
      "additionalProperties": false,
      "description": "In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing_sketch, not both",
      "properties": {
        "drawing": {
          "description": "The drawing by uid or name",
          "type": "string"
        },
        "sketch": {
          "description": "The sketch's number in the view (the add_drawing_sketch result's sketch)",
          "minimum": 1,
          "type": "integer"
        },
        "view": {
          "description": "The view's number on the drawing",
          "minimum": 1,
          "type": "integer"
        }
      },
      "required": [
        "drawing",
        "view",
        "sketch"
      ],
      "type": "object"
    },
    "keep_originals": {
      "default": false,
      "description": "Keep the fitted curves as construction geometry",
      "type": "boolean"
    },
    "max_angle": {
      "description": "A join turning by more is a corner kept, degrees; default 30",
      "type": "number"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "tolerance": {
      "description": "The largest distance of the new curves from the old, mm; default 0.01",
      "type": "number"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "sketch.fit_lines_and_arcs",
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

Sketch repair for imported outlines

| Command | Fields | What it does |
|---|---|---|
| `sketch.fit_lines_and_arcs` | `curves`, `tolerance` (mm, default 0.01), `max_angle` (degrees, default 30), `keep_originals` (default false) | splines, Bézier curves, conics, ellipses, elliptical arcs and polylines become lines, arcs and circles within `tolerance` (below) |

## Sketch repair for imported outlines

**Answers.** Every repair is worked out on a copy first: when it would
change nothing the design stays as it is, with no undo step, and the
answer has `changed` false and `made` `[]`. Otherwise it is one undo step
(`Join Open Ends in Sketch1`, `Close with a Line in …`, `Remove
Duplicates in …`, `Merge Regions in …`, `Fit to Lines and Arcs in …`,
`Check Sketch in …`, `Clean Up in …`) with the editing commands' fields
and `changed` true. `repair` holds what it did:

- `sketch.fit_lines_and_arcs`: `replaced`, `made`, `lines`, `arcs`,
  `circles`, `deviation` (mm), `tolerance`, `max_angle`, `keep_originals`;
