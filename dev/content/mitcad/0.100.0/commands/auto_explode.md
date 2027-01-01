{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "auto_explode",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/auto_explode.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/auto_explode.json)

Exploded views \> Explode view commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/auto_explode.json)

## Native command JSON Schema

Auto Explode: steps that move the chosen occurrences (the component's top-level ones by default) out from the assembly's center, each along a slider or cylindrical joint's axis where one lets it slide, else along the main axis of the line from the center to it, by its size times factor, the outermost first. Replaces the named view's steps (after them with append), or makes a new view. One undo step. Result: name, steps (the count). Its reference: model\_reference \{"command": "auto\_explode"\}.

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
  "description": "Auto Explode: steps that move the chosen occurrences (the component's top-level ones by default) out from the assembly's center, each along a slider or cylindrical joint's axis where one lets it slide, else along the main axis of the line from the center to it, by its size times factor, the outermost first. Replaces the named view's steps (after them with append), or makes a new view. One undo step. Result: name, steps (the count). Its reference: model_reference {\"command\": \"auto_explode\"}.",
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Exploded views > Explode view commands and queries

| Command | Fields | Result |
|---|---|---|
| `auto_explode` | `name` (the view whose steps it makes; a new one of this name, or `Explode<n>`, when there is none), `component` (a new view's; the root when left out), `occurrences` (paths from the component; its top-level ones when left out), `factor` (default 1; more than 0), `append` (default false: after the view's steps instead of in their place) | `name`, `steps` (the count); undo step `Auto Explode Explode1`; see [Auto Explode](#auto-explode) |

### Exploded views > Explode view commands and queries

```json
{"cmd": "add_explode_view", "name": "Apart",
 "steps": [{"occurrences": ["Lid:1"], "distance": 40, "direction": "z"},
           {"occurrences": ["Lid:1"], "angle": 90, "axis": "x"}]}
{"cmd": "edit_explode_view", "name": "Apart", "step": 0, "set": {"distance": "60 mm"}}
{"cmd": "edit_explode_view", "name": "Apart", "move_step": 1, "to": 0}
{"cmd": "auto_explode", "factor": 1.5}
```

- **Edits while a step's geometry is gone:** a step whose direction's or
  axis' occurrence, or a body it moves, is gone (deleted, or moved out of
  the view's component) does not stand in the way of the view's other
  edits: `edit_explode_view` (a new name, the trail lines, another step
  changed, added, moved or removed) and `auto_explode` with `append` are
  done, and the step keeps what it had.

### Exploded views > Exploded views in the file and the app

- Code: `core/model/src/explode.rs` (`ExplodeView`, `ExplodeStep`,
  `ExplodeAxis`), `core/model/src/document/explode.rs`
  (`Document::add_explode_view`, `edit_explode_view`,
  `delete_explode_view`, `explode_state`, `explode_placements`,
  `explode_frame` (both from one walk, the query's with `placements`),
  `auto_explode`, `explode_parent_placements`, `explode_body_motions`,
  `explode_motion`; `DocState::prune_explode_views`, called after every
  edit, `DocState::follow_explode_moved`, `follow_explode_into`,
  `follow_explode_destination` and `replace_explode_body`),
  `core/model-api/src/explode.rs`,
  `core/model-api/src/drawings.rs` (`exploded`, `with_trails`),
  `core/model-api/src/analysis.rs` (`shown_by`, Measure).
