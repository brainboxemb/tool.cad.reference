{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "timeline.redefine",
  "type": "reference",
  "url": "/solidcraft/0.77.0/commands/timeline.redefine.html"
}

[Registry JSON](../../../../solidcraft/0.77.0/commands/timeline.redefine.json) · [Exact engine.describe JSON](../../../../solidcraft/0.77.0/describe/timeline.redefine.json)

## Input JSON Schema

Rebuild a feature in place from its command and parameters, keeping its place in the timeline, its name and its folder. The feature's type can't change. Only the commands that make features are taken. When the edited feature fails to build, the call returns that error and the design is left as it was.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | [` CommandId `](#input-json-schema-type-commandid) | Yes | The command that makes the feature, as \`timeline.inspect\` and the timeline name it. |  |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | Yes | The feature, by id or name. |  |
| ` params ` | [` CommandParams `](#input-json-schema-type-commandparams) \| ` null ` | No | That command's parameters. Body and feature patterns also accept \`body\_name\_start\`, an integer \>= 0 (default 1), and \`body\_name\_template\`, a nonempty string. \`body\_name\_template\` cannot be used with \`body\_names\`. Default: none. |  |
| ` world ` | ` boolean \| null ` | No | Read every axis, direction, origin and translation in \`params\` in the world, also one with the same numbers as the saved one. Default: false, which keeps a value sent back as \`timeline.inspect\` prints it (in the component's coordinates) as saved. | default: ` null ` |


### Structure: ` params `

- ` anyOf 1 ` — [` CommandParams `](#input-json-schema-type-commandparams)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type CommandId

` string `

The id of the command that makes the feature (\`solid.extrude\`, \`solid.fillet\`, …). Only the commands that make features are taken.


#### Input JSON Schema type CommandParams

` object `

The parameters of the feature's command, as \`describe\_command\` shows them for it: the feature is rebuilt from them. Keys it takes that this leaves out take their defaults, except that some are kept from the feature being edited: an extrude's or revolve's \`convention\` and an extrude's run-to body, a feature's \`participants\`, a frame member's \`names\` (when \`body\_name\` is unchanged) and \`next\_pair\`, a thread's old size, a perforation's outline and an emboss's face. Any value is read here and passed on, and the command refuses what is not its parameters. \`name\` is ignored: the feature keeps its name. Body and feature patterns accept \`body\_name\_start\` (integer \>= 0, default 1) and a \`body\_name\_template\` string or a \`body\_names\` list of pinned names; giving both is refused.


#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "CommandId": {
      "description": "The id of the command that makes the feature (`solid.extrude`, `solid.fillet`, …). Only the commands that make features are taken.",
      "type": "string"
    },
    "CommandParams": {
      "description": "The parameters of the feature's command, as `describe_command` shows them for it: the feature is rebuilt from them. Keys it takes that this leaves out take their defaults, except that some are kept from the feature being edited: an extrude's or revolve's `convention` and an extrude's run-to body, a feature's `participants`, a frame member's `names` (when `body_name` is unchanged) and `next_pair`, a thread's old size, a perforation's outline and an emboss's face. Any value is read here and passed on, and the command refuses what is not its parameters. `name` is ignored: the feature keeps its name. Body and feature patterns accept `body_name_start` (integer >= 0, default 1) and a `body_name_template` string or a `body_names` list of pinned names; giving both is refused.",
      "type": "object"
    },
    "FeatureRef": {
      "description": "A feature by id (a whole number) or by name.",
      "minimum": 0,
      "type": [
        "integer",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Rebuild a feature in place from its command and parameters, keeping its place in the\ntimeline, its name and its folder. The feature's type can't change. Only the commands that\nmake features are taken. When the edited feature fails to build, the call returns that error\nand the design is left as it was.",
  "properties": {
    "command": {
      "$ref": "#/$defs/CommandId",
      "description": "The command that makes the feature, as `timeline.inspect` and the timeline name it."
    },
    "feature": {
      "$ref": "#/$defs/FeatureRef",
      "description": "The feature, by id or name."
    },
    "params": {
      "anyOf": [
        {
          "$ref": "#/$defs/CommandParams"
        },
        {
          "type": "null"
        }
      ],
      "description": "That command's parameters. Body and feature patterns also accept\n`body_name_start`, an integer >= 0 (default 1), and `body_name_template`,\na nonempty string. `body_name_template` cannot be used with `body_names`.\nDefault: none."
    },
    "world": {
      "default": null,
      "description": "Read every axis, direction, origin and translation in `params` in the world, also one\nwith the same numbers as the saved one. Default: false, which keeps a value sent back as\n`timeline.inspect` prints it (in the component's coordinates) as saved.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "command"
  ],
  "title": "TimelineRedefineParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.redefine\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes | The feature, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` recomputed ` | ` integer ` | Yes | How many features were rebuilt. | minimum: ` 0 `; format: ` "uint" ` |
| ` restored ` | ` integer ` | Yes | How many features took an earlier result for the same inputs instead of being rebuilt. | minimum: ` 0 `; format: ` "uint" ` |
| ` rolled_back ` | ` boolean ` | Yes | Whether the feature is after the history marker, so the edit is not built yet. |  |
| ` error ` | ` string \| null ` | No | Why the feature fails to build, when the edit was kept with the feature in its failed state (\`Session::set\_keep\_failed\_features\`, #34504). Left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` left_out ` | ` array ` of ([` LeftOut `](#output-json-schema-type-leftout)) | No | An Endplate Connector's picked ends that don't fit it (by their place in \`faces\`), and why. |  |
| ` note ` | ` string \| null ` | No | With \`rolled\_back\`: that the feature is not built, and what to do about it. Also that a loft saved leaning off its guide rails follows them after this edit, or a reduced fillet, kept at the radius an older version saved it with, gets the size this version builds. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warning ` | ` string \| null ` | No | What the feature's command noticed building it. Also, where a value in \`params\` reads differently in the world and in the component's coordinates: that it was kept as saved, or that it was within 1e-9 of the saved one and read in the world. Absent when there is nothing. |  |


### Structure: ` left_out `

- ` Array item ` — [` LeftOut `](#output-json-schema-type-leftout)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type LeftOut

` object `

An end the command left out, by its place in \`faces\`, and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "LeftOut": {
      "description": "An end the command left out, by its place in `faces`, and why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "index",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.redefine` returns.",
  "properties": {
    "error": {
      "description": "Why the feature fails to build, when the edit was kept with the feature in its failed\nstate (`Session::set_keep_failed_features`, #34504). Left out otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "feature": {
      "description": "The feature, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "left_out": {
      "description": "An Endplate Connector's picked ends that don't fit it (by their place in `faces`), and why.",
      "items": {
        "$ref": "#/$defs/LeftOut"
      },
      "type": "array"
    },
    "note": {
      "description": "With `rolled_back`: that the feature is not built, and what to do about it. Also that a\nloft saved leaning off its guide rails follows them after this edit, or a reduced fillet,\nkept at the radius an older version saved it with, gets the size this version builds.",
      "type": [
        "string",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "recomputed": {
      "description": "How many features were rebuilt.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "restored": {
      "description": "How many features took an earlier result for the same inputs instead of being rebuilt.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "rolled_back": {
      "description": "Whether the feature is after the history marker, so the edit is not built yet.",
      "type": "boolean"
    },
    "warning": {
      "description": "What the feature's command noticed building it. Also, where a value in `params` reads\ndifferently in the world and in the component's coordinates: that it was kept as saved, or\nthat it was within 1e-9 of the saved one and read in the world. Absent when there is nothing.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "recomputed",
    "restored",
    "rolled_back"
  ],
  "title": "TimelineRedefined",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: id|name, command: the feature's command id, params: its parameters (the feature is rebuilt in place; an axis, direction, origin or translation equal to the saved one, in the component's coordinates as timeline.inspect prints it, is kept as saved, any other is read as the command reads it), world?: bool (default false: true reads every one in the world, also where it matches the saved numbers) → feature, recomputed, restored, rolled_back: bool (the feature is after the history marker, so the edit is not built yet; `note` then says so), warning? (also says which values were kept as saved, or read in the world within 1e-9 of the saved ones, where the two readings differ)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "timeline.redefine",
  "label": "Edit Feature",
  "panel": "",
  "params": "feature: id|name, command: the feature's command id, params: its parameters (the feature is rebuilt in place; an axis, direction, origin or translation equal to the saved one, in the component's coordinates as timeline.inspect prints it, is kept as saved, any other is read as the command reads it), world?: bool (default false: true reads every one in the world, also where it matches the saved numbers) → feature, recomputed, restored, rolled_back: bool (the feature is after the history marker, so the edit is not built yet; `note` then says so), warning? (also says which values were kept as saved, or read in the world within 1e-9 of the saved ones, where the two readings differ)",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.77.0 (current) | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | input: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | input: modified, output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
