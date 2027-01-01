{
  "referenceBackend": "solidcraft",
  "referenceCategory": "model",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "model.edges",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/model.edges.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/model.edges.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/model.edges.json)

## Input JSON Schema

List a body's edges or faces, with what picks each one.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, by name. |  |
| ` at ` | [` IdOrName `](#input-json-schema-type-idorname) \| ` null ` | No | A feature, by id or name: list the body as it was right after that feature, from the state the history holds, without moving the history marker. Not past the history marker. Default: the body at the history marker. |  |


### Structure: ` at `

- ` anyOf 1 ` — [` IdOrName `](#input-json-schema-type-idorname)
- ` anyOf 2 ` — ` null `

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
  "description": "List a body's edges or faces, with what picks each one.",
  "properties": {
    "at": {
      "anyOf": [
        {
          "$ref": "#/$defs/IdOrName"
        },
        {
          "type": "null"
        }
      ],
      "description": "A feature, by id or name: list the body as it was right after that feature, from the\nstate the history holds, without moving the history marker. Not past the history marker.\nDefault: the body at the history marker."
    },
    "body": {
      "description": "The body, by name.",
      "type": "string"
    }
  },
  "required": [
    "body"
  ],
  "title": "BodyListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`model.edges\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's name. |  |
| ` edges ` | ` array ` of ([` ModelEdge `](#output-json-schema-type-modeledge)) | Yes | Its edges, in the kernel's order. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` edges `

- ` Array item ` — [` ModelEdge `](#output-json-schema-type-modeledge)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ModelEdge

` object `

One edge of a body.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` end ` | ` array \| null ` | Yes | Where it ends; \`null\` for an edge with no points. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` index ` | ` integer ` | Yes | Its index, which changes when the body is rebuilt differently. | minimum: ` 0 `; format: ` "uint" ` |
| ` length ` | ` number ` | Yes | Its length (mm). | format: ` "double" ` |
| ` mid ` | ` array ` of (` number `) | Yes | The point halfway along it, which picks it. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` name ` | ` string \| null ` | Yes | Its name, \`\<face A\>\|\<face B\>\` from the faces it joins (numbered when repeated); \`null\` when it has none. |  |
| ` start ` | ` array \| null ` | Yes | Where it starts; \`null\` for an edge with no points. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ModelEdge": {
      "description": "One edge of a body.",
      "properties": {
        "end": {
          "description": "Where it ends; `null` for an edge with no points.",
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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "Its index, which changes when the body is rebuilt differently.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "length": {
          "description": "Its length (mm).",
          "format": "double",
          "type": "number"
        },
        "mid": {
          "description": "The point halfway along it, which picks it.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "name": {
          "description": "Its name, `<face A>|<face B>` from the faces it joins (numbered when repeated); `null`\nwhen it has none.",
          "type": [
            "string",
            "null"
          ]
        },
        "start": {
          "description": "Where it starts; `null` for an edge with no points.",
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
        }
      },
      "required": [
        "index",
        "name",
        "mid",
        "length",
        "start",
        "end"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `model.edges` returns.",
  "properties": {
    "body": {
      "description": "The body's name.",
      "type": "string"
    },
    "edges": {
      "description": "Its edges, in the kernel's order.",
      "items": {
        "$ref": "#/$defs/ModelEdge"
      },
      "type": "array"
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
    }
  },
  "required": [
    "body",
    "edges"
  ],
  "title": "ModelEdges",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: name, at?: feature id|name (the body as it was right after that feature, without moving the history marker; not past the marker)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "model.edges",
  "label": "List Edges",
  "panel": "",
  "params": "body: name, at?: feature id|name (the body as it was right after that feature, without moving the history marker; not past the marker)",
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
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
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
