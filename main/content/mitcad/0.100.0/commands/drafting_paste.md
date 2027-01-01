{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_paste",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_paste.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_paste.json)

2D drafting \> The command line's clipboard \> \`drafting\_paste\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_paste.json)

## Native command JSON Schema

Pastes a drafting clip (from the drafting\_copy query, or the clipboard a drafting\_command\_line copy gave) into a drawing's model space, or with sheet into that sheet's paper space, as one undo step: its base point at at, scaled by the two spaces' units, layers, styles and blocks merged by name (the drawing's own win), every entity with a new handle. Result: drawing, handles (the pasted entities, in draw order). Its reference: model\_reference \{"command": "drafting\_paste"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clip ` | ` object ` | Yes | The clip as drafting\_copy gives it: version, base, entities and the table entries they need |  |
| ` cmd ` | ` "drafting_paste" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` at ` | ` array ` of (` number `) | No | Where the base point goes, in the space's unit; left out, at the base point itself | minItems: ` 2 `; maxItems: ` 2 ` |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the drawing's model space | minimum: ` 0 ` |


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
      100,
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
    "cmd": "drafting_paste",
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Pastes a drafting clip (from the drafting_copy query, or the clipboard a drafting_command_line copy gave) into a drawing's model space, or with sheet into that sheet's paper space, as one undo step: its base point at at, scaled by the two spaces' units, layers, styles and blocks merged by name (the drawing's own win), every entity with a new handle. Result: drawing, handles (the pasted entities, in draw order). Its reference: model_reference {\"command\": \"drafting_paste\"}.",
  "examples": [
    {
      "at": [
        100,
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
      "cmd": "drafting_paste",
      "drawing": "D1"
    }
  ],
  "properties": {
    "at": {
      "description": "Where the base point goes, in the space's unit; left out, at the base point itself",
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
      "const": "drafting_paste"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "sheet": {
      "description": "A sheet (from 0): its paper space; left out, the drawing's model space",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "clip"
  ],
  "title": "drafting_paste",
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

#### `drafting_paste`

```json
{"cmd": "drafting_paste", "drawing": "D2", "at": [100, 50],
 "clip": {"version": 1, "base": [0, 0],
          "entities": [{"type": "LINE", "start": [0, 0], "end": [10, 0]}]}}
```

- `drawing`, `sheet`: the space pasted into, as `drafting_copy`'s.
  `clip`: a clip. `at`: where its base point goes; left out, at the base
  point itself.
- One undo step (`Paste 2 entities into the model space of Drawing2`).
- Answer: `drawing` and `handles`, the pasted entities in draw order.

Code: `core/drafting/src/inquiry.rs` (the measures and List),
`core/drafting/src/clipboard.rs` (copy and paste),
`core/drafting/src/command/inquiry_cmds.rs`,
`core/drafting/src/command/clip_cmds.rs`,
`core/model-api/src/drafting_clip.rs`, `app/drawings/`
(`DrawingWorkspaceDraft.cpp`). Tests: their tests in `core/drafting/src/`
(`inquiry/tests.rs`, `clipboard/tests.rs`, `command/inquiry_cmds/tests.rs`,
`command/clip_cmds/tests.rs`),
`core/model-tests/api/src/drafting_measure_4750_tests.rs`, the UI test
`tools/ui-scripts/drafting-clipboard.mitcad-ui` on Linux, Windows and
macOS.


#### 2D drafting > Sketch interop > `drafting_from_sketch`

- `drawing`, `sheet` (optional): the space, as `drafting_paste` takes it.
