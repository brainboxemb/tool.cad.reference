{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "remove_study_key",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/remove_study_key.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/remove_study_key.json)

Motion studies and contact sets \> Motion study and contact set commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/remove_study_key.json)

## Native command JSON Schema

Removes a joint motion's key at a step, or every key of the motion. Its reference: model\_reference \{"command": "remove\_study\_key"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "remove_study_key" ` | Yes |  |  |
| ` joint ` | ` string ` | Yes | A joint by its uid or name |  |
| ` motion ` | ` string ` | Yes | The joint's motion | enum: ` ["tx", "ty", "tz", "rx", "ry", "rz"] ` |
| ` study ` | ` string ` | Yes | The motion study by its name |  |
| ` occurrence ` | ` string ` | No | A joint of a flexible occurrence's component: that occurrence (uid or name), which the key moves alone; left out: the design's own joint |  |
| ` step ` | ` number ` | No | The step; every key of the motion when left out |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "remove_study_key",
    "joint": "Revolute1",
    "motion": "rz",
    "step": 50,
    "study": "Swing"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes a joint motion's key at a step, or every key of the motion. Its reference: model_reference {\"command\": \"remove_study_key\"}.",
  "examples": [
    {
      "cmd": "remove_study_key",
      "joint": "Revolute1",
      "motion": "rz",
      "step": 50,
      "study": "Swing"
    }
  ],
  "properties": {
    "cmd": {
      "const": "remove_study_key"
    },
    "joint": {
      "description": "A joint by its uid or name",
      "type": "string"
    },
    "motion": {
      "description": "The joint's motion",
      "enum": [
        "tx",
        "ty",
        "tz",
        "rx",
        "ry",
        "rz"
      ],
      "type": "string"
    },
    "occurrence": {
      "description": "A joint of a flexible occurrence's component: that occurrence (uid or name), which the key moves alone; left out: the design's own joint",
      "type": "string"
    },
    "step": {
      "description": "The step; every key of the motion when left out",
      "type": "number"
    },
    "study": {
      "description": "The motion study by its name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "study",
    "joint",
    "motion"
  ],
  "title": "remove_study_key",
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

Motion studies and contact sets > Motion study and contact set commands and queries

| Command | Fields | Result |
|---|---|---|
| `remove_study_key` | `study`, `joint`, `motion` (all required), `occurrence`, `step` (without it the whole key) | `{}`; a key left without points goes; a key or point that is not there is refused; undo step `Remove Key in Study1` |

#### Commands > Timeline and parameters > Feature names are not unique

A field that takes a feature by uid or name (a script's `feature` and
`sketch` expectations, `export_sketch`'s `sketch`, the `joint` of
`drive_joint` (also previewed), `add_motion_link`, `add_motion_study`,
`edit_motion_study`, `set_study_key` and `remove_study_key`, the
`profiles` query's `sketch`) reads it so:

- the uid of an existing feature is that feature;

- a name one feature has is that feature (a field of one kind then says
  when it is not of that kind: `Holder is not a joint`);

- a name several features have is refused with their uids and kinds,
  `Holder names several features: F1 (sketch), F2 (extrude); give the
  uid`, unless the field takes only one kind and exactly one of them is
  of that kind: a `sketch` field and one sketch named Holder find that
  sketch.

## Motion study keys for a flexible occurrence

- The design file keeps it as the key's `occurrence` (left out without
  one). `add_motion_study`, `edit_motion_study`, `set_study_key` and
  `remove_study_key` take it (`set_study_key` without a `value` keys
  where the joint is for the occurrence); `motion_studies` gives it with
  `occurrence_name`, `study_values` and `play_study` give the values of
  such keys under `flexible` (per occurrence uid, joint uid and motion).
