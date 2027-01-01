{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.join_open_ends",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.join_open_ends.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.join_open_ends.json)

Sketch repair for imported outlines

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.join_open_ends.json)

## Native command JSON Schema

Join Open Ends: loose ends of the sketch's own profile curves (not construction, projected, offset, pattern or block geometry) at most tolerance apart become one point, nearest pairs first; a line's or spline's end moves onto an arc's, two of one kind meet halfway. A fitted spline's own two ends, one with its own tangent, stay two points held by a coincident (gone null, held its id). Wider gaps up to bridge are closed with lines only when bridge is given. No change: changed false, no undo step. Result: changed, repair \{before, after (\{open, closed, loose\_ends\}), joined \[\{point, gone, held, gap, at, place\}\], bridged (lines), wider (gaps still open up to the larger of 1 mm and 20 tolerances, \[\{width, at, place, ends\}\]), tolerance, bridge\}. Its reference: model\_reference \{"command": "sketch.join\_open\_ends"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.join_open_ends" ` | Yes |  |  |
| ` bridge ` | ` number ` | No | Wider gaps up to this are closed with lines, mm; none when left out |  |
| ` curves ` | ` array ` of (` string `) | No | Only these curves (c\<n\>); all the sketch's own profile curves when left out |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` tolerance ` | ` number ` | No | Ends at most this far apart are joined, mm; default 0.05 |  |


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
    "cmd": "sketch.join_open_ends",
    "sketch": "F1"
  },
  {
    "bridge": 1.0,
    "cmd": "sketch.join_open_ends",
    "sketch": "F1",
    "tolerance": 0.1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Join Open Ends: loose ends of the sketch's own profile curves (not construction, projected, offset, pattern or block geometry) at most tolerance apart become one point, nearest pairs first; a line's or spline's end moves onto an arc's, two of one kind meet halfway. A fitted spline's own two ends, one with its own tangent, stay two points held by a coincident (gone null, held its id). Wider gaps up to bridge are closed with lines only when bridge is given. No change: changed false, no undo step. Result: changed, repair {before, after ({open, closed, loose_ends}), joined [{point, gone, held, gap, at, place}], bridged (lines), wider (gaps still open up to the larger of 1 mm and 20 tolerances, [{width, at, place, ends}]), tolerance, bridge}. Its reference: model_reference {\"command\": \"sketch.join_open_ends\"}.",
  "examples": [
    {
      "cmd": "sketch.join_open_ends",
      "sketch": "F1"
    },
    {
      "bridge": 1.0,
      "cmd": "sketch.join_open_ends",
      "sketch": "F1",
      "tolerance": 0.1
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
    "bridge": {
      "description": "Wider gaps up to this are closed with lines, mm; none when left out",
      "type": "number"
    },
    "cmd": {
      "const": "sketch.join_open_ends"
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
    "sketch": {
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "tolerance": {
      "description": "Ends at most this far apart are joined, mm; default 0.05",
      "type": "number"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "sketch.join_open_ends",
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
| `sketch.join_open_ends` | `curves`, `tolerance` (mm, default 0.05), `bridge` (mm, none by default) | loose ends of different curves at most `tolerance` apart become one point, nearest pairs first, each end once (a spline's two ends may join; a line's or an arc's may not). A line's or a spline's end moves onto an arc's or an elliptical arc's end, which stays; two ends of one kind meet halfway, the point a constraint or dimension names (else the older) kept; a fixed end (a fixed or projected point, an end of a fixed curve) stays where it is and the other moves onto it; a Bézier's next control point moves with its end. A `fitted_spline`'s own two ends, one or both with a tangent of their own, meet halfway and a `coincident` holds them together (below). With `bridge`, the gaps wider than `tolerance` up to `bridge` are then closed with lines, nearest first. Refused in words: a `tolerance` not above 0, a `bridge` not above `tolerance` |

## Sketch repair for imported outlines

**Answers.** Every repair is worked out on a copy first: when it would
change nothing the design stays as it is, with no undo step, and the
answer has `changed` false and `made` `[]`. Otherwise it is one undo step
(`Join Open Ends in Sketch1`, `Close with a Line in …`, `Remove
Duplicates in …`, `Merge Regions in …`, `Fit to Lines and Arcs in …`,
`Check Sketch in …`, `Clean Up in …`) with the editing commands' fields
and `changed` true. `repair` holds what it did:

- `sketch.join_open_ends`: `joined` (`[{"point", "gone", "held", "gap",
  "at", "place"}]`; `gone` is the point that became `point`, or null when
  `held` names the `coincident` that holds a Fit Point Spline's own two
  ends together), `bridged` (the lines), `wider` (the gaps still open between
  `tolerance` and the larger of 1 mm, 20 tolerances and `bridge`, mutual
  nearest, `[{"width", "at", "place", "ends"}]`: what a person may bridge),
  `tolerance`, `bridge`;
