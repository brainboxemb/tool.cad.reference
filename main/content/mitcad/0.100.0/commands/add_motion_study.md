{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_motion_study",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_motion_study.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_motion_study.json)

Motion studies and contact sets \> Motion study and contact set commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_motion_study.json)

## Native command JSON Schema

Adds a motion study: joints' motions keyed at steps. Result: name. Its reference: model\_reference \{"command": "add\_motion\_study"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_motion_study" ` | Yes |  |  |
| ` keys ` | ` array ` of (` object `) | No | Its keys | default: ` [] ` |
| ` name ` | ` string ` | No | Its name, unique; default Study\<n\> |  |
| ` steps ` | ` integer ` | No | Its number of steps; default the standard count | minimum: ` 1 ` |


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
    "cmd": "add_motion_study",
    "keys": [
      {
        "joint": "Revolute1",
        "motion": "rz",
        "points": [
          [
            0,
            0
          ],
          [
            100,
            "90 deg"
          ]
        ]
      }
    ],
    "name": "Swing",
    "steps": 100
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a motion study: joints' motions keyed at steps. Result: name. Its reference: model_reference {\"command\": \"add_motion_study\"}.",
  "examples": [
    {
      "cmd": "add_motion_study",
      "keys": [
        {
          "joint": "Revolute1",
          "motion": "rz",
          "points": [
            [
              0,
              0
            ],
            [
              100,
              "90 deg"
            ]
          ]
        }
      ],
      "name": "Swing",
      "steps": 100
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_motion_study"
    },
    "keys": {
      "default": [],
      "description": "Its keys",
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
      "description": "Its name, unique; default Study<n>",
      "type": "string"
    },
    "steps": {
      "description": "Its number of steps; default the standard count",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "add_motion_study",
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
| `add_motion_study` | `name` (`Study<n>` when left out; unique), `steps` (default 100), `keys` (default none; each `joint` (uid or name), `motion`, `points` `[[step, value], …]`, a value a number in mm or radians or an expression in the motion's unit, `"90 deg"`; `occurrence`: a flexible occurrence the joint is keyed for alone, uid, name or path) | `name`; undo step `Add Study1` |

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

```json
{"cmd": "add_joint", "kind": "rigid", "flip": true,
 "a": {"occurrence": "Rod clevis:1", "geometry": "F31"}, "b": {"occurrence": "Cylinder:1/Rod:1", "geometry": "F27"}}
{"cmd": "add_motion_study", "name": "Out", "steps": 10,
 "keys": [{"joint": "Rod stroke", "occurrence": "Cylinder:1", "motion": "tz", "points": [[0, 0], [10, 80]]}]}
```

- The design file keeps it as the key's `occurrence` (left out without
  one). `add_motion_study`, `edit_motion_study`, `set_study_key` and
  `remove_study_key` take it (`set_study_key` without a `value` keys
  where the joint is for the occurrence); `motion_studies` gives it with
  `occurrence_name`, `study_values` and `play_study` give the values of
  such keys under `flexible` (per occurrence uid, joint uid and motion).
