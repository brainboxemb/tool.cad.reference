{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_to_sketch",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_to_sketch.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_to_sketch.json)

2D drafting \> Sketch interop \> \`drafting\_to\_sketch\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_to_sketch.json)

## Native command JSON Schema

Pastes a drafting clip (from the drafting\_copy query, the clipboard a drafting\_command\_line copy gave, or a sketch\_fragment's clip) into a 2D sketch through the sketch's own DXF import, as one undo step: lines, polylines, circles, arcs, ellipses, splines, points and texts, block references broken into their blocks' entities, scaled to millimeters; an entity marked MITCAD\_SKETCH (as drafting\_from\_sketch marks a sketch's) as construction geometry or a center line, whatever its layer; hatches, dimensions, leaders and the like left out and counted. Result: the sketch edit's report with made, curves, points, text\_count, construction, center\_lines, construction\_points, left\_out, skipped (what the import skipped) and warnings. Its reference: model\_reference \{"command": "drafting\_to\_sketch"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clip ` | ` object ` | Yes | The clip as drafting\_copy gives it: version, base, entities and the table entries they need |  |
| ` cmd ` | ` "drafting_to_sketch" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The 2D sketch's feature id (F1) |  |
| ` at ` | ` array ` of (` number `) | No | Where the clip's base point goes, in millimeters of the sketch; left out, at the base point itself | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` clip `

- ` base ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` entities ` — ` array ` of (` object `) (required in this object)
    - ` Array item ` — ` object `
- ` version ` — ` integer ` (required in this object)

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      10,
      0
    ],
    "clip": {
      "base": [
        0,
        0
      ],
      "entities": [],
      "version": 1
    },
    "cmd": "drafting_to_sketch",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Pastes a drafting clip (from the drafting_copy query, the clipboard a drafting_command_line copy gave, or a sketch_fragment's clip) into a 2D sketch through the sketch's own DXF import, as one undo step: lines, polylines, circles, arcs, ellipses, splines, points and texts, block references broken into their blocks' entities, scaled to millimeters; an entity marked MITCAD_SKETCH (as drafting_from_sketch marks a sketch's) as construction geometry or a center line, whatever its layer; hatches, dimensions, leaders and the like left out and counted. Result: the sketch edit's report with made, curves, points, text_count, construction, center_lines, construction_points, left_out, skipped (what the import skipped) and warnings. Its reference: model_reference {\"command\": \"drafting_to_sketch\"}.",
  "examples": [
    {
      "at": [
        10,
        0
      ],
      "clip": {
        "base": [
          0,
          0
        ],
        "entities": [],
        "version": 1
      },
      "cmd": "drafting_to_sketch",
      "sketch": "F1"
    }
  ],
  "properties": {
    "at": {
      "description": "Where the clip's base point goes, in millimeters of the sketch; left out, at the base point itself",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "clip": {
      "description": "The clip as drafting_copy gives it: version, base, entities and the table entries they need",
      "properties": {
        "base": {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "entities": {
          "items": {
            "type": "object"
          },
          "type": "array"
        },
        "version": {
          "type": "integer"
        }
      },
      "required": [
        "version",
        "base",
        "entities"
      ],
      "type": "object"
    },
    "cmd": {
      "const": "drafting_to_sketch"
    },
    "sketch": {
      "description": "The 2D sketch's feature id (F1)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "clip"
  ],
  "title": "drafting_to_sketch",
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

#### `drafting_to_sketch`

A drafting clip into a 2D sketch.

```json
{"cmd": "drafting_to_sketch", "sketch": "F1", "clip": {"version": 1, "base": [0, 0],
 "entities": [{"type": "LINE", "start": [0, 0], "end": [10, 0]}]}, "at": [20, 5]}
```

- `clip`: as `drafting_copy`, the command line's `clipboard` or a
  `sketch_fragment`'s `clip` gives it.
- `at` (optional): where its base point goes, in millimeters of the
  sketch; at the base point itself when left out.
- Refused in words when nothing of the clip is left for a sketch.
- One undo step, `Paste into Sketch1`. Answer: the sketch edit's report
  (`entities`, `texts`, `status`, …) with `made` (its new curves, points
  and texts, to select), `curves`, `points`, `text_count`, of them
  `construction` (curves), `center_lines` and `construction_points`,
  `left_out`, `skipped` (what the import skipped, each
  with its entity's place) and,
  when it skipped any, a warning that counts them in words
  (`warnings`, with `warning_messages` as a sketch command's).


### Insert Sheet Parts > Insert Sheet Parts: the source sketch

- The drawing is read in millimetres: a DXF as Insert DXF reads it (blocks
  expanded), a DWG's whole model space as a drawing's clip goes into a
  sketch (`drafting_to_sketch`; hatches and dimensions stay out), an SVG's
  paths as lines, splines, arcs and ellipses on one layer `0` (an SVG has
  no layers) at its `scale`. Dimensions, points and the DXF's own
  unsupported entities are not read.
