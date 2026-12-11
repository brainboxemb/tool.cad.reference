{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "joint.dynamics",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/joint.dynamics.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/joint.dynamics.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/joint.dynamics.json)

## Input JSON Schema

Set or clear what a simulator reads for one value of a joint. URDF export writes these; the joint solver does not use them. Give none of the four to clear the value's dynamics.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The joint, by id or name. |  |
| ` damping ` | ` number \| null ` | No | Damping, in N s/m or N m s/rad. 0 or more. | default: ` null `; format: ` "double" ` |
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
    "damping": {
      "default": null,
      "description": "Damping, in N s/m or N m s/rad. 0 or more.",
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
| ` damping ` | ` number \| null ` | Yes | The damping now saved. | format: ` "double" ` |
| ` effort ` | ` number \| null ` | Yes | The effort now saved. | format: ` "double" ` |
| ` friction ` | ` number \| null ` | Yes | The friction now saved. | format: ` "double" ` |
| ` index ` | ` integer ` | Yes | The value set. | minimum: ` 0 `; format: ` "uint" ` |
| ` joint ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` velocity ` | ` number \| null ` | Yes | The velocity now saved. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `joint.dynamics` returns.",
  "properties": {
    "damping": {
      "description": "The damping now saved.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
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
    "friction"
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
| [0.61.0](../../0.61.0/commands/joint.dynamics.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/joint.dynamics.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/joint.dynamics.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/joint.dynamics.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/joint.dynamics.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/joint.dynamics.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/joint.dynamics.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
