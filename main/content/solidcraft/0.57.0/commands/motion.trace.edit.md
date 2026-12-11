{
  "referenceBackend": "solidcraft",
  "referenceCategory": "motion",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "motion.trace.edit",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/motion.trace.edit.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/motion.trace.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/motion.trace.edit.json)

## Input JSON Schema

Change a kept associative trace's motion or sample count, or detach it, in one undo step. \`study\` or \`joint\` replaces the motion; \`from\`, \`to\` and \`index\` alone change a joint motion's.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sketch ` | ` number \| string ` | Yes | The sketch Keep Motion Trace made, by id (a number) or name, which must still have its associative trace. |  |
| ` auto_update ` | ` boolean \| null ` | No | False: the trace stops following, and its spline stays a fixed curve. Default: true. | default: ` null ` |
| ` from ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | With \`joint\`: the value the motion starts at. |  |
| ` index ` | ` integer \| null ` | No | With \`joint\`: which of its values is driven (0 for a revolute's angle), below the joint's value count. Default: 0. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` joint ` | [` JointRef `](#input-json-schema-type-jointref) | No | The joint to drive, with \`from\` and \`to\`. |  |
| ` samples ` | ` number ` | No | How many points the motion is sampled at: 2 to 500 (a fraction rounds). Default: the study's steps + 1, or 100 for a joint. | minimum: ` 2 `; maximum: ` 500.0 ` |
| ` study ` | ` number \| string ` | No | The motion study, by id (a number) or name. A number is looked up as an id first, text as a name first. |  |
| ` to ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | With \`joint\`: the value the motion ends at. |  |


### Referenced types

#### Input JSON Schema type JointRef

` number \| string `

A joint's id (a number) or its name.


#### Input JSON Schema type JointValue

` number ` \| ` string `

A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as "width / 2" or "30 deg".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "JointRef": {
      "description": "A joint's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "JointValue": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "type": "string"
        }
      ],
      "description": "A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as \"width / 2\" or \"30 deg\"."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change a kept associative trace's motion or sample count, or detach it, in one undo step.\n`study` or `joint` replaces the motion; `from`, `to` and `index` alone change a joint motion's.",
  "properties": {
    "auto_update": {
      "default": null,
      "description": "False: the trace stops following, and its spline stays a fixed curve. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "from": {
      "$ref": "#/$defs/JointValue",
      "description": "With `joint`: the value the motion starts at."
    },
    "index": {
      "default": null,
      "description": "With `joint`: which of its values is driven (0 for a revolute's angle), below the joint's\nvalue count. Default: 0.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "joint": {
      "$ref": "#/$defs/JointRef",
      "description": "The joint to drive, with `from` and `to`."
    },
    "samples": {
      "description": "How many points the motion is sampled at: 2 to 500 (a fraction rounds). Default: the study's steps + 1, or 100 for a joint.",
      "maximum": 500.0,
      "minimum": 2,
      "type": "number"
    },
    "sketch": {
      "description": "The sketch Keep Motion Trace made, by id (a number) or name, which must still have its associative trace.",
      "type": [
        "number",
        "string"
      ]
    },
    "study": {
      "description": "The motion study, by id (a number) or name. A number is looked up as an id first, text as a name first.",
      "type": [
        "number",
        "string"
      ]
    },
    "to": {
      "$ref": "#/$defs/JointValue",
      "description": "With `joint`: the value the motion ends at."
    }
  },
  "required": [
    "sketch"
  ],
  "title": "EditTraceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`motion.trace.edit\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` auto_update ` | ` boolean ` | Yes | Whether the trace still follows: false once it was detached. |  |
| ` sketch ` | ` integer ` | Yes | The trace's sketch, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `motion.trace.edit` returns.",
  "properties": {
    "auto_update": {
      "description": "Whether the trace still follows: false once it was detached.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The trace's sketch, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "sketch",
    "auto_update"
  ],
  "title": "MotionTraceEdited",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch: id|name; joint? with from and to, or study?; index?; samples? (2…500); auto_update?: false to detach. Edits a saved associative trace's driving conditions in one undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "trace",
  "id": "motion.trace.edit",
  "label": "Edit Motion Trace",
  "panel": "",
  "params": "sketch: id|name; joint? with from and to, or study?; index?; samples? (2…500); auto_update?: false to detach. Edits a saved associative trace's driving conditions in one undo step",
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
| [0.61.0](../../0.61.0/commands/motion.trace.edit.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/motion.trace.edit.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/motion.trace.edit.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/motion.trace.edit.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/motion.trace.edit.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/motion.trace.edit.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/motion.trace.edit.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/motion.trace.edit.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/motion.trace.edit.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/motion.trace.edit.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/motion.trace.edit.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
