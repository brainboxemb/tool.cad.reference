{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_study_key",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_study_key.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_study_key.json)

Motion studies and contact sets \> Motion study and contact set commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_study_key.json)

## Native command JSON Schema

Keys a joint's motion at a step of a study (Add Key). Result: joint, motion, step, value; occurrence for a flexible occurrence's key. Its reference: model\_reference \{"command": "set\_study\_key"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_study_key" ` | Yes |  |  |
| ` joint ` | ` string ` | Yes | A joint by its uid or name |  |
| ` motion ` | ` string ` | Yes | The joint's motion | enum: ` ["tx", "ty", "tz", "rx", "ry", "rz"] ` |
| ` step ` | ` number ` | Yes | The step |  |
| ` study ` | ` string ` | Yes | The motion study by its name |  |
| ` occurrence ` | ` string ` | No | A joint of a flexible occurrence's component: that occurrence (uid or name), which the key moves alone; left out: the design's own joint |  |
| ` value ` | ` number \| string ` | No | The value; where the joint is when left out: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_study_key",
    "joint": "Revolute1",
    "motion": "rz",
    "step": 50,
    "study": "Swing",
    "value": "45 deg"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Keys a joint's motion at a step of a study (Add Key). Result: joint, motion, step, value; occurrence for a flexible occurrence's key. Its reference: model_reference {\"command\": \"set_study_key\"}.",
  "examples": [
    {
      "cmd": "set_study_key",
      "joint": "Revolute1",
      "motion": "rz",
      "step": 50,
      "study": "Swing",
      "value": "45 deg"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_study_key"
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
      "description": "The step",
      "type": "number"
    },
    "study": {
      "description": "The motion study by its name",
      "type": "string"
    },
    "value": {
      "description": "The value; where the joint is when left out: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "study",
    "joint",
    "motion",
    "step"
  ],
  "title": "set_study_key",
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
| `set_study_key` | `study`, `joint`, `motion`, `step` (all required), `occurrence` (a flexible occurrence the joint is keyed for alone), `value` (where the joint is at the marker when left out, for the occurrence when one is given: Add Key) | `joint`, `motion`, `step`, `value`, `occurrence` (when given); a point at the same step is replaced; undo step `Key Joint1 in Study1` (`Key Joint1 of Hinge:1 in Study1` for an occurrence) |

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
