{
  "referenceBackend": "solidcraft",
  "referenceCategory": "frame",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "frame.joint_plate.check",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/frame.joint_plate.check.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/frame.joint_plate.check.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/frame.joint_plate.check.json)

Joint Plate Checks

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The Joint Plate feature. |  |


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
  "properties": {
    "feature": {
      "$ref": "#/$defs/IdOrName",
      "description": "The Joint Plate feature."
    }
  },
  "required": [
    "feature"
  ],
  "title": "JointPlateCheckParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`frame.joint\_plate.check\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` checks ` | ` array ` of ([` JointPlateCheck `](#output-json-schema-type-jointplatecheck)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` checks `

- ` Array item ` — [` JointPlateCheck `](#output-json-schema-type-jointplatecheck)

### Referenced types

#### Output JSON Schema type CheckLevel

` string `

enum: ` ["info", "warn", "error"] `


#### Output JSON Schema type JointPlateCheck

` object `

What a joint plate's layout says about it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` level ` | [` CheckLevel `](#output-json-schema-type-checklevel) | Yes |  |  |
| ` text ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CheckLevel": {
      "enum": [
        "info",
        "warn",
        "error"
      ],
      "type": "string"
    },
    "JointPlateCheck": {
      "description": "What a joint plate's layout says about it.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "level": {
          "$ref": "#/$defs/CheckLevel"
        },
        "text": {
          "type": "string"
        }
      },
      "required": [
        "level",
        "text"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `frame.joint_plate.check` returns.",
  "properties": {
    "checks": {
      "items": {
        "$ref": "#/$defs/JointPlateCheck"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "checks"
  ],
  "title": "JointPlateChecks",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: a Joint Plate feature's id or name → checks: [{level: info|warn|error, text}]: what the layout changed or couldn't do, and the packers it adds. Changes nothing.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "frame.joint_plate.check",
  "label": "Joint Plate Checks",
  "panel": "",
  "params": "feature: a Joint Plate feature's id or name → checks: [{level: info|warn|error, text}]: what the layout changed or couldn't do, and the packers it adds. Changes nothing.",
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
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
