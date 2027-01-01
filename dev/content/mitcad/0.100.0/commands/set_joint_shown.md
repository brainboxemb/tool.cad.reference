{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_joint_shown",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_joint_shown.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_joint_shown.json)

Joints \> Joints drawn in the view

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_joint_shown.json)

## Native command JSON Schema

The eye of a joint's or an as-built joint's row (mitcad#4351): its frames drawn in the view, display state the design keeps. Its component's Joints folder shown (set\_folder\_visible, folder joints) draws every joint of it whatever their own eyes say. One undo step unless nothing changes. Its reference: model\_reference \{"command": "set\_joint\_shown"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_joint_shown" ` | Yes |  |  |
| ` joint ` | ` string ` | Yes | The joint or as-built joint | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` shown ` | ` boolean ` | Yes | Drawn or not |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_joint_shown",
    "joint": "F7",
    "shown": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The eye of a joint's or an as-built joint's row (mitcad#4351): its frames drawn in the view, display state the design keeps. Its component's Joints folder shown (set_folder_visible, folder joints) draws every joint of it whatever their own eyes say. One undo step unless nothing changes. Its reference: model_reference {\"command\": \"set_joint_shown\"}.",
  "examples": [
    {
      "cmd": "set_joint_shown",
      "joint": "F7",
      "shown": true
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_joint_shown"
    },
    "joint": {
      "description": "The joint or as-built joint",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "shown": {
      "description": "Drawn or not",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "joint",
    "shown"
  ],
  "title": "set_joint_shown",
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

Joints > Joints drawn in the view

| Command | Fields | Result |
|---|---|---|
| `set_joint_shown` | `joint` (the joint's or as-built joint's uid), `shown` (true or false) | `{}`; one undo step `Show Joint1` (`Hide Joint1`), none when it is so already |

### Joints > Joints drawn in the view

```json
{"cmd": "set_joint_shown", "joint": "F7", "shown": true}
{"cmd": "set_folder_visible", "component": "C1", "folder": "joints", "visible": true}
```

- `set_joint_shown` turns a joint's own eye on or off. Any other feature
  is refused (`Sketch1 is not a joint whose frames can be shown`): a
  constraint set, a rigid group and a motion link have no frame of their
  own, and a joint origin has its light bulb (`set_feature_visible`). A
  uid that is not in the design: `F9 does not exist`.

Code: `core/model/src/document/display.rs` (`set_joint_shown`,
`joints_shown`, `joint_drawn`, `Folder::Joints`), `core/model-api/src/lib.rs`
(`SetJointShown`, the `document` query's `display`). Tests:
`core/model-tests/joints/src/joint_eye_4351_tests.rs`.

## Visibility and display

- Occurrences have `set_occurrence_visible`
  ([Components and occurrences](assemblies.md#components-and-occurrences)),
  joints `set_joint_shown`
  ([Joints drawn in the view by their eyes](assemblies.md#joints-drawn-in-the-view)),
  annotations their own light bulbs
  ([Measurement objects](construction-measure.md#measurement-objects)).

### Visibility and display > The eyes of a component's folders

- `joints`: the component's Joints folder. Unlike the other folders it is
  hidden until its eye shows it, so a design without it draws no joint;
  a joint is drawn while its own eye (`set_joint_shown`) is on or its
  component's Joints folder is shown. Kept in the file as
  `display.folders.<component>.joints_shown` (true while shown)
  ([Joints drawn in the view by their eyes](assemblies.md#joints-drawn-in-the-view)).
