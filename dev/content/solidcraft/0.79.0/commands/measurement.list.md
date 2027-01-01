{
  "referenceBackend": "solidcraft",
  "referenceCategory": "measurement",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "measurement.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/measurement.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/measurement.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/measurement.list.json)

## Input JSON Schema

Measure every kept measurement in the design as it is shown now (takes nothing).


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Measure every kept measurement in the design as it is shown now (takes nothing).",
  "title": "MeasurementListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The result of \`measurement.list\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` measurements ` | ` array ` of ([` MeasurementRow `](#output-json-schema-type-measurementrow)) | Yes | In the order they were added. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` measurements `

- ` Array item ` — [` MeasurementRow `](#output-json-schema-type-measurementrow)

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


#### Output JSON Schema type MeasurementRow

` object `

A kept measurement measured now. Only one whose \`state\` is \`ok\` has a number, in the field its unit names; any other says \`why\` and never the number it had before.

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
    "MeasurementRow": {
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
  "description": "The result of `measurement.list`.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "measurements": {
      "description": "In the order they were added.",
      "items": {
        "$ref": "#/$defs/MeasurementRow"
      },
      "type": "array"
    }
  },
  "required": [
    "measurements"
  ],
  "title": "MeasurementList",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ measurements: [{id, name, value, state: ok|not_now|lost|unchecked, mm? or deg? or mm2? or mm3?, exact?, from?, to?, why?, items: [{type, body, index?, at?, name?, occurrence?, state}]}], measured in the design as it is shown now
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "measurement.list",
  "label": "List Kept Measurements",
  "panel": "",
  "params": "→ measurements: [{id, name, value, state: ok|not_now|lost|unchecked, mm? or deg? or mm2? or mm3?, exact?, from?, to?, why?, items: [{type, body, index?, at?, name?, occurrence?, state}]}], measured in the design as it is shown now",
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
