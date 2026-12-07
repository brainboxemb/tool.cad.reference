{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "auto_explode",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/auto_explode.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/auto_explode.json)

Exploded views

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/auto_explode.json)

## Native command JSON Schema

Auto Explode: steps that move the chosen occurrences (the component's top-level ones by default) out from the assembly's centre, each along a slider or cylindrical joint's axis where one lets it slide, else along the main axis of the line from the centre to it, by its size times factor, the outermost first. Replaces the named view's steps (after them with append), or makes a new view. One undo step. Result: name, steps (the count). Its reference: model\_reference \{"command": "auto\_explode"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "auto_explode" ` | Yes |  |  |
| ` append ` | ` boolean ` | No | After the view's steps instead of in their place | default: ` false ` |
| ` component ` | ` string ` | No | A new view's component (uid or name); the root when left out |  |
| ` factor ` | ` number ` | No | Each part moves by its size (its box's diagonal) times this | default: ` 1 `; exclusiveMinimum: ` 0 ` |
| ` name ` | ` string ` | No | The view; a new one (this name, or Explode\<n\>) when there is none of this name |  |
| ` occurrences ` | ` array ` of (` string `) | No | The occurrences it moves, paths from the component; its top-level ones when left out |  |


### Structure: ` occurrences `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "auto_explode",
    "factor": 1.5
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Auto Explode: steps that move the chosen occurrences (the component's top-level ones by default) out from the assembly's centre, each along a slider or cylindrical joint's axis where one lets it slide, else along the main axis of the line from the centre to it, by its size times factor, the outermost first. Replaces the named view's steps (after them with append), or makes a new view. One undo step. Result: name, steps (the count). Its reference: model_reference {\"command\": \"auto_explode\"}.",
  "examples": [
    {
      "cmd": "auto_explode",
      "factor": 1.5
    }
  ],
  "properties": {
    "append": {
      "default": false,
      "description": "After the view's steps instead of in their place",
      "type": "boolean"
    },
    "cmd": {
      "const": "auto_explode"
    },
    "component": {
      "description": "A new view's component (uid or name); the root when left out",
      "type": "string"
    },
    "factor": {
      "default": 1,
      "description": "Each part moves by its size (its box's diagonal) times this",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "name": {
      "description": "The view; a new one (this name, or Explode<n>) when there is none of this name",
      "type": "string"
    },
    "occurrences": {
      "description": "The occurrences it moves, paths from the component; its top-level ones when left out",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "auto_explode",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Exploded views

| Command | Fields | Effect |
|---|---|---|
| `auto_explode` | `name` (the view whose steps it makes; a new one of this name, or `Explode<n>`, when there is none), `component` (a new view's; the root when left out), `occurrences` (paths from the component; its top-level ones when left out), `factor` (default 1), `append` (after the view's steps instead of in their place) | undo step `Auto Explode Explode1`; result `name`, `steps` (the count) |

## Exploded views

In the application: Explode (the Assemble group) and the Browser's
Exploded Views folder (app/COMMANDS.md "Exploded views"). Code:
`core/model/src/explode.rs` (`ExplodeView`, `ExplodeStep`,
`ExplodeAxis`), `core/model/src/document/explode.rs`
(`Document::add_explode_view`, `edit_explode_view`,
`delete_explode_view`, `explode_state`, `explode_placements`,
`auto_explode`, `explode_parent_placements`, `explode_body_motions`,
`explode_motion`; `DocState::prune_explode_views`, called after every
edit, `DocState::follow_explode_moved`, `follow_explode_into` and
`follow_explode_destination`),
`core/model-api/src/explode.rs`, `core/model-api/src/drawings.rs`
(`exploded`, `with_trails`), `core/model-api/src/analysis.rs`
(`shown_by`, Measure). Tests: `core.model.joints`
(`core/model-tests/joints/src/explode_tests.rs`,
`explode_follow_2328_tests.rs`, `explode_destination_2572_tests.rs`),
`core.model.files-formats`
(`core/model-tests/files-formats/src/usdz_explode_2328_tests.rs`),
`core.model.drawing`
(`core/model-tests/drawing/src/explode_view_tests.rs`), the UI tests
`tools/ui-explode-view-test.sh`, `app.ui-windows-explode-view` and
`app.ui-macos-explode-view`.
