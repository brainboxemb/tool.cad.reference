{
  "referenceBackend": "solidcraft",
  "referenceCategory": "motion",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "motion.trace",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/motion.trace.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/motion.trace.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/motion.trace.json)

## Input JSON Schema

Trace a point on a part as a motion study plays or a joint is driven, on a copy: the design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | ` number \| string ` \| ` array ` of (` integer `) | Yes | The part the point is on: an occurrence's id (a number) or name (0 or "root": the root), at its first placement, or an occurrence path of ids (one instance inside sub-assemblies, at most 64). |  |
| ` point ` | ` array ` of (` number `) \| ` object ` | Yes | The traced point, in world coordinates (mm) where the parts are placed now: \[x, y, z\] or \{x, y, z\}, smaller than 1e7 mm from the origin. |  |
| ` from ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | With \`joint\`: the value the motion starts at. |  |
| ` index ` | ` integer \| null ` | No | With \`joint\`: which of its values is driven (0 for a revolute's angle), below the joint's value count. Default: 0. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` joint ` | [` JointRef `](#input-json-schema-type-jointref) | No | The joint to drive, with \`from\` and \`to\`. |  |
| ` samples ` | ` number ` | No | How many points the motion is sampled at: 2 to 500 (a fraction rounds). Default: the study's steps + 1, or 100 for a joint. | minimum: ` 2 `; maximum: ` 500.0 ` |
| ` study ` | ` number \| string ` | No | The motion study, by id (a number) or name. A number is looked up as an id first, text as a name first. |  |
| ` to ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | With \`joint\`: the value the motion ends at. |  |


### Structure: ` occurrence `

- ` anyOf 1 ` — ` number \| string `
- ` anyOf 2 ` — ` array ` of (` integer `): maxItems: ` 64 `
    - ` Array item ` — ` integer `: minimum: ` 0 `

### Structure: ` point `

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object)
    - ` y ` — ` number ` (required in this object)
    - ` z ` — ` number ` (required in this object)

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
  "description": "Trace a point on a part as a motion study plays or a joint is driven, on a copy: the design is\nnot changed.",
  "properties": {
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
    "occurrence": {
      "anyOf": [
        {
          "type": [
            "number",
            "string"
          ]
        },
        {
          "items": {
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 64,
          "type": "array"
        }
      ],
      "description": "The part the point is on: an occurrence's id (a number) or name (0 or \"root\": the root), at its first placement, or an occurrence path of ids (one instance inside sub-assemblies, at most 64)."
    },
    "point": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "type": "number"
            },
            "y": {
              "type": "number"
            },
            "z": {
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "The traced point, in world coordinates (mm) where the parts are placed now: [x, y, z] or {x, y, z}, smaller than 1e7 mm from the origin."
    },
    "samples": {
      "description": "How many points the motion is sampled at: 2 to 500 (a fraction rounds). Default: the study's steps + 1, or 100 for a joint.",
      "maximum": 500.0,
      "minimum": 2,
      "type": "number"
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
    "occurrence",
    "point"
  ],
  "title": "TraceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`motion.trace\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | ` string ` | Yes | The traced occurrence, by name ("root" for the root). |  |
| ` points ` | ` array ` of (` array ` of (` number `)) | Yes | The point's world positions, one per sample, in mm. |  |
| ` samples ` | ` integer ` | Yes | How many samples were taken. | minimum: ` 0 `; format: ` "uint" ` |
| ` stopped_at ` | ` integer \| null ` | Yes | The sample where the motion stopped short, or \`null\`: the trace ends there. | minimum: ` 0 `; format: ` "uint" ` |
| ` stopped_by_contact ` | [` ContactStop `](#output-json-schema-type-contactstop) \| ` null ` | Yes | Where contact stopped the joints, or \`null\`. |  |
| ` stopped_by_loop ` | [` LoopStop `](#output-json-schema-type-loopstop) \| ` null ` | Yes | Where a loop stopped the joints, or \`null\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` unmoved ` | ` array ` of ([` UnmovedJoint `](#output-json-schema-type-unmovedjoint)) | No | When the point never moves: the driven joints that can move nothing, and why, as \`motion.play\` lists them (a joint whose picked face is gone, a suppressed joint). |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` points `

- ` Array item ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` stopped_by_contact `

- ` anyOf 1 ` — [` ContactStop `](#output-json-schema-type-contactstop)
- ` anyOf 2 ` — ` null `

### Structure: ` stopped_by_loop `

- ` anyOf 1 ` — [` LoopStop `](#output-json-schema-type-loopstop)
- ` anyOf 2 ` — ` null `

### Structure: ` unmoved `

- ` Array item ` — [` UnmovedJoint `](#output-json-schema-type-unmovedjoint)

### Referenced types

#### Output JSON Schema type ContactStop

` object `

Where contact stopped the joints: two parts touched.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The two parts, by name. |  |
| ` b ` | ` string ` | Yes |  |  |
| ` fraction ` | ` number ` | Yes | How far the joints got towards the values asked for, from 0 to 1. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LoopStop

` object `

Where a closed loop of joints could no longer close.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fraction ` | ` number ` | Yes | How far the joints got towards the values asked for, from 0 to 1. | format: ` "double" ` |
| ` joint ` | ` string ` | Yes | The joint whose loop opens first, by name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type UnmovedJoint

` object `

A keyed joint that can move nothing, and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string \| null ` | Yes | Its name, or \`null\` when the joint is gone. |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ContactStop": {
      "description": "Where contact stopped the joints: two parts touched.",
      "properties": {
        "a": {
          "description": "The two parts, by name.",
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fraction": {
          "description": "How far the joints got towards the values asked for, from 0 to 1.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "a",
        "b",
        "fraction"
      ],
      "type": "object"
    },
    "LoopStop": {
      "description": "Where a closed loop of joints could no longer close.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fraction": {
          "description": "How far the joints got towards the values asked for, from 0 to 1.",
          "format": "double",
          "type": "number"
        },
        "joint": {
          "description": "The joint whose loop opens first, by name.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "fraction"
      ],
      "type": "object"
    },
    "UnmovedJoint": {
      "description": "A keyed joint that can move nothing, and why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name, or `null` when the joint is gone.",
          "type": [
            "string",
            "null"
          ]
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "joint",
        "name",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `motion.trace` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "occurrence": {
      "description": "The traced occurrence, by name (\"root\" for the root).",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "points": {
      "description": "The point's world positions, one per sample, in mm.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": "array"
    },
    "samples": {
      "description": "How many samples were taken.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "stopped_at": {
      "description": "The sample where the motion stopped short, or `null`: the trace ends there.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "stopped_by_contact": {
      "anyOf": [
        {
          "$ref": "#/$defs/ContactStop"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where contact stopped the joints, or `null`."
    },
    "stopped_by_loop": {
      "anyOf": [
        {
          "$ref": "#/$defs/LoopStop"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where a loop stopped the joints, or `null`."
    },
    "unmoved": {
      "description": "When the point never moves: the driven joints that can move nothing, and why, as\n`motion.play` lists them (a joint whose picked face is gone, a suppressed joint).",
      "items": {
        "$ref": "#/$defs/UnmovedJoint"
      },
      "type": "array"
    }
  },
  "required": [
    "occurrence",
    "samples",
    "stopped_at",
    "stopped_by_loop",
    "stopped_by_contact",
    "points"
  ],
  "title": "MotionTraced",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrence: id|name, or an occurrence path [ids] (an instance inside sub-assemblies); point: [x,y,z] world point on it, where it is placed now; study: id|name, or joint: id|name with from and to (degrees for angles, mm for distances, or expressions) and index? (which value, default 0); samples? (2…500, default the study's steps + 1, or 100) - the point's path as the study plays or the joint is driven, closed loops following → points: [[x,y,z]…] world positions, samples (taken), stopped_at (the sample where the motion stopped short; the trace ends there), stopped_by_loop, stopped_by_contact, unmoved?: [{joint, name, reason}] (when the point never moves: the driven joints that can move nothing, as motion.play lists them) (the design is not changed)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "trace",
  "id": "motion.trace",
  "label": "Motion Trace",
  "panel": "ASSEMBLE",
  "params": "occurrence: id|name, or an occurrence path [ids] (an instance inside sub-assemblies); point: [x,y,z] world point on it, where it is placed now; study: id|name, or joint: id|name with from and to (degrees for angles, mm for distances, or expressions) and index? (which value, default 0); samples? (2…500, default the study's steps + 1, or 100) - the point's path as the study plays or the joint is driven, closed loops following → points: [[x,y,z]…] world positions, samples (taken), stopped_at (the sample where the motion stopped short; the trace ends there), stopped_by_loop, stopped_by_contact, unmoved?: [{joint, name, reason}] (when the point never moves: the driven joints that can move nothing, as motion.play lists them) (the design is not changed)",
  "ribbon": [
    {
      "group": "Motion",
      "in_menu": false,
      "label": "Motion Trace",
      "tab": "Assemble"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
