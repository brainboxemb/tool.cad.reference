{
  "referenceBackend": "solidcraft",
  "referenceCategory": "measurement",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "measurement.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/measurement.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/measurement.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/measurement.edit.json)

## Input JSON Schema

Rename a kept measurement, or pick what it measures again.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` measurement ` | ` integer ` | Yes | The measurement's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` items ` | ` array \| null ` | No | The things to measure from now on, as in \`measurement.add\`: for one that is lost. | minItems: ` 1 `; maxItems: ` 2 ` |
| ` name ` | ` string \| null ` | No | Its new name (1 to 128 characters). | default: ` null ` |


### Structure: ` items `

- ` Array item ` — [` MeasurementPick `](#input-json-schema-type-measurementpick)

### Referenced types

#### Input JSON Schema type MeasurementItemKind

` string `

The kind of thing a kept measurement measures. enum: ` ["face", "edge", "body"] `


#### Input JSON Schema type MeasurementPick

` object `

A face, an edge or a whole body to measure.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, as the design shows it (\`model.info\`): one placement of a component's body. |  |
| ` type ` | [` MeasurementItemKind `](#input-json-schema-type-measurementitemkind) | Yes |  |  |
| ` at ` | [` Point3 `](#input-json-schema-type-point3) | No | A point on the face or edge (mm), where the design shows it. |  |
| ` index ` | ` integer \| null ` | No | The face or edge by its index (\`model.faces\`, \`model.edges\`), in place of \`at\` or with it. Only for this call: the design keeps the lasting name. | default: ` null `; minimum: ` 0 `; format: ` "uint" ` |


#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "MeasurementItemKind": {
      "description": "The kind of thing a kept measurement measures.",
      "enum": [
        "face",
        "edge",
        "body"
      ],
      "type": "string"
    },
    "MeasurementPick": {
      "additionalProperties": false,
      "description": "A face, an edge or a whole body to measure.",
      "properties": {
        "at": {
          "$ref": "#/$defs/Point3",
          "description": "A point on the face or edge (mm), where the design shows it."
        },
        "body": {
          "description": "The body, as the design shows it (`model.info`): one placement of a component's body.",
          "type": "string"
        },
        "index": {
          "default": null,
          "description": "The face or edge by its index (`model.faces`, `model.edges`), in place of `at` or with it.\nOnly for this call: the design keeps the lasting name.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "type": {
          "$ref": "#/$defs/MeasurementItemKind"
        }
      },
      "required": [
        "type",
        "body"
      ],
      "type": "object"
    },
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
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
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Rename a kept measurement, or pick what it measures again.",
  "properties": {
    "items": {
      "description": "The things to measure from now on, as in `measurement.add`: for one that is lost.",
      "items": {
        "$ref": "#/$defs/MeasurementPick"
      },
      "maxItems": 2,
      "minItems": 1,
      "type": [
        "array",
        "null"
      ]
    },
    "measurement": {
      "description": "The measurement's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "default": null,
      "description": "Its new name (1 to 128 characters).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "measurement"
  ],
  "title": "MeasurementEditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A kept measurement measured now. Only one whose \`state\` is \`ok\` has a number, in the field its unit names; any other says \`why\` and never the number it had before.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` items ` | ` array ` of ([` MeasurementItem `](#output-json-schema-type-measurementitem)) | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` state ` | [` MeasurementState `](#output-json-schema-type-measurementstate) | Yes |  |  |
| ` value ` | ` string ` | Yes | What it measures, as \`measurement.add\` takes it. |  |
| ` deg ` | ` number \| null ` | No | An angle, in degrees. | format: ` "double" ` |
| ` exact ` | ` boolean \| null ` | No | Whether the number was read off the exact shape (\`false\`: off the display mesh, so it is only about right). A mesh body's triangles are its exact shape. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` from ` | ` array \| null ` | No | A distance: where it starts on the first item (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` mm ` | ` number \| null ` | No | A distance, diameter, radius or length. | format: ` "double" ` |
| ` mm2 ` | ` number \| null ` | No | An area. | format: ` "double" ` |
| ` mm3 ` | ` number \| null ` | No | A volume. | format: ` "double" ` |
| ` to ` | ` array \| null ` | No | A distance: where it ends on the second item (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` why ` | ` string \| null ` | No | Why there is no number, in words that name no id. |  |


### Structure: ` from `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` items `

- ` Array item ` — [` MeasurementItem `](#output-json-schema-type-measurementitem)

### Structure: ` to `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Output JSON Schema type MeasurementItem

` object `

One thing a kept measurement measures.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body as the design shows it now; for one that is not there, its own name. |  |
| ` state ` | [` MeasurementState `](#output-json-schema-type-measurementstate) | Yes |  |  |
| ` type ` | ` string ` | Yes | \`face\`, \`edge\` or \`body\`. |  |
| ` at ` | ` array \| null ` | No | The point of the face or edge that was picked, or the nearest one now (mm), where the design shows it. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` index ` | ` integer \| null ` | No | The face or edge by its index now (\`model.faces\`, \`model.edges\`). Absent for a body, and for one that is not there. | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string \| null ` | No | The lasting name of the face or edge. |  |
| ` occurrence ` | ` array \| null ` | No | The placement it is measured in: occurrence ids from the top. Absent at the design's root. |  |


#### Output JSON Schema type MeasurementState

` "ok" ` \| ` "not_now" ` \| ` "lost" ` \| ` "unchecked" `

Where a kept measurement, or one of its items, stands in the design now.

- ` oneOf 1 ` — ` "ok" `: Found and measured.
- ` oneOf 2 ` — ` "not_now" `: Not in the model now but still in the design: the history marker, a suppression or another configuration leaves it out. It comes back by itself.
- ` oneOf 3 ` — ` "lost" `: Deleted or replaced: nothing makes it any more.
- ` oneOf 4 ` — ` "unchecked" `: It is there but could not be measured.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "MeasurementItem": {
      "description": "One thing a kept measurement measures.",
      "properties": {
        "at": {
          "description": "The point of the face or edge that was picked, or the nearest one now (mm), where the\ndesign shows it.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "body": {
          "description": "The body as the design shows it now; for one that is not there, its own name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "The face or edge by its index now (`model.faces`, `model.edges`). Absent for a body, and\nfor one that is not there.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "name": {
          "description": "The lasting name of the face or edge.",
          "type": [
            "string",
            "null"
          ]
        },
        "occurrence": {
          "description": "The placement it is measured in: occurrence ids from the top. Absent at the design's root.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "state": {
          "$ref": "#/$defs/MeasurementState"
        },
        "type": {
          "description": "`face`, `edge` or `body`.",
          "type": "string"
        }
      },
      "required": [
        "type",
        "body",
        "state"
      ],
      "type": "object"
    },
    "MeasurementState": {
      "description": "Where a kept measurement, or one of its items, stands in the design now.",
      "oneOf": [
        {
          "const": "ok",
          "description": "Found and measured.",
          "type": "string"
        },
        {
          "const": "not_now",
          "description": "Not in the model now but still in the design: the history marker, a suppression or another\nconfiguration leaves it out. It comes back by itself.",
          "type": "string"
        },
        {
          "const": "lost",
          "description": "Deleted or replaced: nothing makes it any more.",
          "type": "string"
        },
        {
          "const": "unchecked",
          "description": "It is there but could not be measured.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "A kept measurement measured now. Only one whose `state` is `ok` has a number, in the field its\nunit names; any other says `why` and never the number it had before.",
  "properties": {
    "deg": {
      "description": "An angle, in degrees.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "exact": {
      "description": "Whether the number was read off the exact shape (`false`: off the display mesh, so it is\nonly about right). A mesh body's triangles are its exact shape.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "from": {
      "description": "A distance: where it starts on the first item (mm).",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "id": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "items": {
      "items": {
        "$ref": "#/$defs/MeasurementItem"
      },
      "type": "array"
    },
    "mm": {
      "description": "A distance, diameter, radius or length.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "mm2": {
      "description": "An area.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "mm3": {
      "description": "A volume.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "name": {
      "type": "string"
    },
    "state": {
      "$ref": "#/$defs/MeasurementState"
    },
    "to": {
      "description": "A distance: where it ends on the second item (mm).",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "value": {
      "description": "What it measures, as `measurement.add` takes it.",
      "type": "string"
    },
    "why": {
      "description": "Why there is no number, in words that name no id.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "id",
    "name",
    "value",
    "state",
    "items"
  ],
  "title": "MeasurementRow",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
measurement: id; name?: the new name; items?: what to measure from now on, as in measurement.add → the measurement, as measurement.list gives it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "measurement.edit",
  "label": "Edit Kept Measurement",
  "panel": "",
  "params": "measurement: id; name?: the new name; items?: what to measure from now on, as in measurement.add → the measurement, as measurement.list gives it",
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
| 0.79.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
