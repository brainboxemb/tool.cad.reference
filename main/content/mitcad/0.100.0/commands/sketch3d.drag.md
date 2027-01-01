{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.drag",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.drag.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.drag.json)

3D sketch commands \> Editing 3D sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.drag.json)

## Native command JSON Schema

Pulls points and spline end tangents toward targets as far as the relations allow. Its reference: model\_reference \{"command": "sketch3d.drag"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.drag" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` points ` | ` array ` of (` object `) | No | Points and their targets |  |
| ` preview ` | ` boolean ` | No | Only say where they would go | default: ` false ` |
| ` tangents ` | ` array ` of (` object `) | No | End tangents and their targets |  |


### Structure: ` points `

- ` Array item ` — ` object `
    - ` point ` — ` string ` (required in this object): p\<n\>
    - ` to ` — ` array ` of (` number `) (required in this object): Its target: \[x, y, z\] in the sketch's frame (numbers only); minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `

### Structure: ` tangents `

- ` Array item ` — ` object `
    - ` curve ` — ` string ` (required in this object): An open fit-point spline (c\<n\>)
    - ` end ` — ` string ` (required in this object): Which end; enum: ` ["start", "end"] `
    - ` to ` — ` array ` of (` number `) (required in this object): The wanted end tangent: \[x, y, z\] in the sketch's frame (numbers only); minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.drag",
    "points": [
      {
        "point": "p2",
        "to": [
          12,
          0,
          3
        ]
      }
    ],
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Pulls points and spline end tangents toward targets as far as the relations allow. Its reference: model_reference {\"command\": \"sketch3d.drag\"}.",
  "examples": [
    {
      "cmd": "sketch3d.drag",
      "points": [
        {
          "point": "p2",
          "to": [
            12,
            0,
            3
          ]
        }
      ],
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.drag"
    },
    "points": {
      "description": "Points and their targets",
      "items": {
        "additionalProperties": false,
        "properties": {
          "point": {
            "description": "p<n>",
            "type": "string"
          },
          "to": {
            "description": "Its target: [x, y, z] in the sketch's frame (numbers only)",
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          }
        },
        "required": [
          "point",
          "to"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "preview": {
      "default": false,
      "description": "Only say where they would go",
      "type": "boolean"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "tangents": {
      "description": "End tangents and their targets",
      "items": {
        "additionalProperties": false,
        "properties": {
          "curve": {
            "description": "An open fit-point spline (c<n>)",
            "type": "string"
          },
          "end": {
            "description": "Which end",
            "enum": [
              "start",
              "end"
            ],
            "type": "string"
          },
          "to": {
            "description": "The wanted end tangent: [x, y, z] in the sketch's frame (numbers only)",
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          }
        },
        "required": [
          "curve",
          "end",
          "to"
        ],
        "type": "object"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "sketch"
  ],
  "title": "sketch3d.drag",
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

3D sketch commands > Editing 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.drag` | `points` [{`point`, `to` [x, y, z]}], `tangents` [{`curve` (an open fit-point spline), `end` (`start` or `end`), `to` [x, y, z]: the wanted end tangent C'(t), the spline's parameter running from 0 to 1}] (a tangent handle's drag, at an end that is free or held by a tangency; a natural end is refused), at least one of the two; `preview` (default false; the command's own field, also inside a script step) | pulls the points and the end tangents toward the targets as far as the relations allow (soft goals: no relation is stored; a tangent reached is kept with the spline as its `tangents`), one undo step `Drag in 3DSketch1`; `preview`: only `points` (every point where it would go), `curves` (each curve's `geometry` as the query gives it, where the drag would take it) and `status`, nothing changes and no step is left |

## Scripts

A step `{"preview": {"cmd": "add_feature", "def": {…}}}` (or an
`edit_feature` command; a step with no `cmd` whose `preview`
is an object, so a command's own `"preview": true`, as `sketch3d.drag`
takes it, stays the command's) evaluates the command as a command
panel's [preview](#preview) does, committing nothing; the same command
sent next commits what the preview computed. A preview whose `status` is
not `ok` fails the script, unless the step has `"error_contains"` beside
`preview`: then the preview must fail, its `status`
`error` and its `error` containing that text (a panel that refuses
what it is given, before its OK).
With `"result"` beside `preview` its report must contain that value, as a
`"query"` expectation's answer does (`cli.cut_preview_removed`).
With `mitcad-cli run --timings` its line is
`Timing steps[5] preview sheet_flange: 12.40 ms`, so a script times a
panel's previews and its OK apart.

#### 3D sketch commands > Editing 3D sketches > Editing in the application

Editing in the application (app/COMMANDS.md "3D sketch editing") sends
these commands as an API client would: a relation or a dimension added
from the selection (`sketch3d.add_constraint`, `sketch3d.add_dimension`
without `value`: at what it measures; several alignments merged into one
step), `sketch3d.set_dimension` and `sketch3d.set_driven` from the list,
`sketch3d.remove` of a relation, a dimension or the selection
(`dependents` once the user takes them), `sketch3d.fix`,
`sketch3d.detach`, `sketch3d.attach` and `sketch3d.replace_reference` with
a source picked in the view, and `sketch3d.drag` with `preview` while a
point, a curve (its points by one offset) or a tangent handle is dragged,
without it on release. Tests: `core/model-tests/api/src/sketch3d_tests.rs`
(`tangent_handles_curves_and_dimensions_are_edited`),
`core/model/src/spatial_sketch_tests.rs` (`a_dragged_tangent_handle_stays`)
and CLI `sketch3d_edit` (W2, W3 and W17 through the commands).

## Moving and copying 3D sketch geometry

- **A move keeps the relations.** The points are pulled to where the move
  takes them as far as the relations let them, as
  [`sketch3d.drag`](#editing-3d-sketches) pulls them. What is wholly in the
  moved geometry turns with it: arcs' and circles' normals, fit-point
  splines' end tangents, and the relations and dimensions along a
  direction or in a plane (an `align` to X is one to Y after a quarter turn
  about Z, and an `align_along` at other angles). A plane-bound arc or
  circle turned off the frame's axes has a free normal then, held along its
  turned direction (`normal_along`). A relation or dimension that cannot be
  written in the turned plane is refused in words, as is a turn out of the
  sketch plane of geometry that On Sketch Plane keeps there.
