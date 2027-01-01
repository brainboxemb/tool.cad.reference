{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_motion_study",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_motion_study.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_motion_study.json)

Motion studies and contact sets \> Motion study and contact set commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_motion_study.json)

## Native command JSON Schema

Renames a motion study, changes its steps or replaces its keys. Result: name. Its reference: model\_reference \{"command": "edit\_motion\_study"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_motion_study" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The motion study by its name |  |
| ` keys ` | ` array ` of (` object `) | No | Its keys, replacing all |  |
| ` new_name ` | ` string ` | No | Its new name |  |
| ` steps ` | ` integer ` | No | Its number of steps | minimum: ` 1 ` |


### Structure: ` keys `

- ` Array item ` — ` object `
    - ` joint ` — ` string ` (required in this object): A joint by its uid or name
    - ` motion ` — ` string ` (required in this object): The joint's motion; enum: ` ["tx", "ty", "tz", "rx", "ry", "rz"] `
    - ` occurrence ` — ` string `: A joint of a flexible occurrence's component: that occurrence (uid or name), which the key moves alone; left out: the design's own joint
    - ` points ` — ` array ` of (` array<not specified> `) (required in this object): \[step, value\] points: the value (mm or radians, or an expression) at that step
        - ` Array item ` — ` array<not specified> `: minItems: ` 2 `; maxItems: ` 2 `
            - ` Item 1 ` — ` number `
            - ` Item 2 ` — ` number \| string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_motion_study",
    "name": "Swing",
    "new_name": "Open",
    "steps": 50
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a motion study, changes its steps or replaces its keys. Result: name. Its reference: model_reference {\"command\": \"edit_motion_study\"}.",
  "examples": [
    {
      "cmd": "edit_motion_study",
      "name": "Swing",
      "new_name": "Open",
      "steps": 50
    }
  ],
  "properties": {
    "cmd": {
      "const": "edit_motion_study"
    },
    "keys": {
      "description": "Its keys, replacing all",
      "items": {
        "additionalProperties": false,
        "properties": {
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
          "points": {
            "description": "[step, value] points: the value (mm or radians, or an expression) at that step",
            "items": {
              "maxItems": 2,
              "minItems": 2,
              "prefixItems": [
                {
                  "type": "number"
                },
                {
                  "type": [
                    "number",
                    "string"
                  ]
                }
              ],
              "type": "array"
            },
            "type": "array"
          }
        },
        "required": [
          "joint",
          "motion",
          "points"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "name": {
      "description": "The motion study by its name",
      "type": "string"
    },
    "new_name": {
      "description": "Its new name",
      "type": "string"
    },
    "steps": {
      "description": "Its number of steps",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "edit_motion_study",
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
| `edit_motion_study` | `name` (required), `new_name`, `steps`, `keys` (all of them, replacing its own) | `name` (the new one); undo step `Edit Study1`; a change that changes nothing is no undo step |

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
