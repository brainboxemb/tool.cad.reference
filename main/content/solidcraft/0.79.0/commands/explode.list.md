{
  "referenceBackend": "solidcraft",
  "referenceCategory": "explode",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "explode.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/explode.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/explode.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/explode.list.json)

## Input JSON Schema

List the design's exploded views. Nothing is changed.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the design's exploded views. Nothing is changed.",
  "title": "ExplodeListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`explode.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` shown ` | ` integer \| null ` | Yes | The view shown now (\`explode.show\`), by id; \`null\` when the assembled placement is shown. | minimum: ` 0 `; format: ` "uint64" ` |
| ` views ` | ` array ` of ([` ExplodedViewInfo `](#output-json-schema-type-explodedviewinfo)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` views `

- ` Array item ` — [` ExplodedViewInfo `](#output-json-schema-type-explodedviewinfo)

### Referenced types

#### Output JSON Schema type ExplodedViewInfo

` object `

An exploded view, as the design saves it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` moves ` | ` array ` of (` array<not specified> `) | Yes | \[occurrence id, translation in mm\] pairs. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ExplodedViewInfo": {
      "description": "An exploded view, as the design saves it.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "moves": {
          "description": "[occurrence id, translation in mm] pairs.",
          "items": {
            "maxItems": 2,
            "minItems": 2,
            "prefixItems": [
              {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              },
              {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              }
            ],
            "type": "array"
          },
          "type": "array"
        },
        "name": {
          "type": "string"
        }
      },
      "required": [
        "id",
        "name",
        "moves"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `explode.list` returns.",
  "properties": {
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
    "shown": {
      "description": "The view shown now (`explode.show`), by id; `null` when the assembled placement is shown.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "views": {
      "items": {
        "$ref": "#/$defs/ExplodedViewInfo"
      },
      "type": "array"
    }
  },
  "required": [
    "views",
    "shown"
  ],
  "title": "ExplodeViews",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → views: [{id, name, moves: [[occurrence id, [x,y,z] mm]]}], the design's exploded views as the design saves them. Read-only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "explode.list",
  "label": "List Exploded Views",
  "panel": "",
  "params": "no parameters → views: [{id, name, moves: [[occurrence id, [x,y,z] mm]]}], the design's exploded views as the design saves them. Read-only",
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
