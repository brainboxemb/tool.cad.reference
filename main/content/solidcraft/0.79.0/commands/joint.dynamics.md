{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "joint.dynamics",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/joint.dynamics.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/joint.dynamics.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/joint.dynamics.json)

## Input JSON Schema

Set or clear what a simulator reads for one value of a joint. URDF export writes these; the joint solver does not use them. Give none of the four to clear the value's dynamics.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The joint, by id or name. |  |
| ` armature ` | ` number \| null ` | No | The rotor inertia a motor adds at the joint through its gearing, in kg m² (a turning value) or kg (a sliding one). 0 or more. | default: ` null `; format: ` "double" ` |
| ` damping ` | ` number \| null ` | No | Damping, in N s/m or N m s/rad. 0 or more. | default: ` null `; format: ` "double" ` |
| ` drive_damping ` | ` number \| null ` | No | The drive's damping, in N m s/rad or N s/m. 0 or more; needs \`drive\_stiffness\`. Default: 0. | default: ` null `; format: ` "double" ` |
| ` drive_stiffness ` | ` number \| null ` | No | A position drive's stiffness, in N m/rad or N/m: a drive holds the value at \`drive\_target\`, its output limited by \`effort\`. 0 or more. Default: no drive. | default: ` null `; format: ` "double" ` |
| ` drive_target ` | ` number \| null ` | No | The drive's target, in rad or m; needs \`drive\_stiffness\`. Default: 0. | default: ` null `; format: ` "double" ` |
| ` effort ` | ` number \| null ` | No | The most force or torque, in N or N m. Above 0. | default: ` null `; format: ` "double" ` |
| ` friction ` | ` number \| null ` | No | Friction, in N or N m. 0 or more. | default: ` null `; format: ` "double" ` |
| ` index ` | ` integer \| null ` | No | Which of the joint's values. Default: 0. | default: ` null `; minimum: ` 0 `; format: ` "uint" ` |
| ` velocity ` | ` number \| null ` | No | The highest speed, in m/s or rad/s. Above 0. | default: ` null `; format: ` "double" ` |


### Referenced types

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set or clear what a simulator reads for one value of a joint. URDF export writes these; the\njoint solver does not use them. Give none of the four to clear the value's dynamics.",
  "properties": {
    "armature": {
      "default": null,
      "description": "The rotor inertia a motor adds at the joint through its gearing, in kg m² (a turning value)\nor kg (a sliding one). 0 or more.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "damping": {
      "default": null,
      "description": "Damping, in N s/m or N m s/rad. 0 or more.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "drive_damping": {
      "default": null,
      "description": "The drive's damping, in N m s/rad or N s/m. 0 or more; needs `drive_stiffness`. Default: 0.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "drive_stiffness": {
      "default": null,
      "description": "A position drive's stiffness, in N m/rad or N/m: a drive holds the value at\n`drive_target`, its output limited by `effort`. 0 or more. Default: no drive.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "drive_target": {
      "default": null,
      "description": "The drive's target, in rad or m; needs `drive_stiffness`. Default: 0.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "effort": {
      "default": null,
      "description": "The most force or torque, in N or N m. Above 0.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "friction": {
      "default": null,
      "description": "Friction, in N or N m. 0 or more.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "index": {
      "default": null,
      "description": "Which of the joint's values. Default: 0.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "joint": {
      "$ref": "#/$defs/IdOrName",
      "description": "The joint, by id or name."
    },
    "velocity": {
      "default": null,
      "description": "The highest speed, in m/s or rad/s. Above 0.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "joint"
  ],
  "title": "JointDynamicsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.dynamics\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` armature ` | ` number \| null ` | Yes | The armature now saved. | format: ` "double" ` |
| ` damping ` | ` number \| null ` | Yes | The damping now saved. | format: ` "double" ` |
| ` drive ` | [` JointDriveResult `](#output-json-schema-type-jointdriveresult) \| ` null ` | Yes | The drive now saved. |  |
| ` effort ` | ` number \| null ` | Yes | The effort now saved. | format: ` "double" ` |
| ` friction ` | ` number \| null ` | Yes | The friction now saved. | format: ` "double" ` |
| ` index ` | ` integer ` | Yes | The value set. | minimum: ` 0 `; format: ` "uint" ` |
| ` joint ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` velocity ` | ` number \| null ` | Yes | The velocity now saved. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` drive `

- ` anyOf 1 ` — [` JointDriveResult `](#output-json-schema-type-jointdriveresult)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type JointDriveResult

` object `

A position drive as \`joint.dynamics\` and \`joint.list\` return it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` damping ` | ` number ` | Yes | N m s/rad or N s/m. | format: ` "double" ` |
| ` stiffness ` | ` number ` | Yes | N m/rad or N/m. | format: ` "double" ` |
| ` target ` | ` number ` | Yes | rad or m. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "JointDriveResult": {
      "description": "A position drive as `joint.dynamics` and `joint.list` return it.",
      "properties": {
        "damping": {
          "description": "N m s/rad or N s/m.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "stiffness": {
          "description": "N m/rad or N/m.",
          "format": "double",
          "type": "number"
        },
        "target": {
          "description": "rad or m.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "stiffness",
        "damping",
        "target"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `joint.dynamics` returns.",
  "properties": {
    "armature": {
      "description": "The armature now saved.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "damping": {
      "description": "The damping now saved.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "drive": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointDriveResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "The drive now saved."
    },
    "effort": {
      "description": "The effort now saved.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "friction": {
      "description": "The friction now saved.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "index": {
      "description": "The value set.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "joint": {
      "description": "The joint, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "velocity": {
      "description": "The velocity now saved.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "joint",
    "index",
    "effort",
    "velocity",
    "damping",
    "friction",
    "armature",
    "drive"
  ],
  "title": "JointDynamicsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
joint; index?: value index (default 0); effort?: N or N m; velocity?: m/s or rad/s; damping?: N s/m or N m s/rad; friction?: N or N m (omit all to clear): what a simulator reads, written by URDF export; the joint solver does not use them
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "joint",
  "id": "joint.dynamics",
  "label": "Joint Dynamics",
  "panel": "",
  "params": "joint; index?: value index (default 0); effort?: N or N m; velocity?: m/s or rad/s; damping?: N s/m or N m s/rad; friction?: N or N m (omit all to clear): what a simulator reads, written by URDF export; the joint solver does not use them",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | input: modified, output: modified |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
