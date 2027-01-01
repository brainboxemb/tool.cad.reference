{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "weld.symbol.place",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/weld.symbol.place.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/weld.symbol.place.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/weld.symbol.place.json)

## Input JSON Schema

Move a weld's symbol in the 3D view: where its arrow lands along the weld's run and where the symbol sits from it. What is left out stays as it is.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | Weld identity returned by weld.create. | minimum: ` 0 `; format: ` "uint64" ` |
| ` along ` | ` number \| null ` | No | Where the arrow lands, as a part of the run's length from its start, 0 to 1. | format: ` "double" ` |
| ` offset ` | ` array \| null ` | No | The symbol's elbow from the arrow, mm, in the weld's own frame: along its run, toward the side the leader comes from, across both; it moves and turns with the parts. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` reset ` | ` boolean \| null ` | No | True: back to the default place (the arrow mid-run, the symbol beside it) before applying \`offset\` and \`along\`. |  |


### Structure: ` offset `

- ` Array item ` — ` number `: format: ` "double" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move a weld's symbol in the 3D view: where its arrow lands along the weld's run and where the\nsymbol sits from it. What is left out stays as it is.",
  "properties": {
    "along": {
      "description": "Where the arrow lands, as a part of the run's length from its start, 0 to 1.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "id": {
      "description": "Weld identity returned by weld.create.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "offset": {
      "description": "The symbol's elbow from the arrow, mm, in the weld's own frame: along its run, toward the\nside the leader comes from, across both; it moves and turns with the parts.",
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
    "reset": {
      "description": "True: back to the default place (the arrow mid-run, the symbol beside it) before applying\n`offset` and `along`.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "id"
  ],
  "title": "WeldSymbolPlaceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Where the symbol now sits; a field left out is at its default.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` along ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` offset ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` offset `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Where the symbol now sits; a field left out is at its default.",
  "properties": {
    "along": {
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
    "id": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "offset": {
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
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "id"
  ],
  "title": "WeldSymbolPlaced",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id: weld graphic identity; offset?: [x,y,z] mm, the symbol's elbow from its arrow in the weld's frame (along the run, toward the leader's side, across both), moving with the parts; along?: 0..1, where the arrow lands along the run; reset?: bool, back to the default place first → id, offset?, along?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "move",
  "id": "weld.symbol.place",
  "label": "Move Weld Symbol",
  "panel": "",
  "params": "id: weld graphic identity; offset?: [x,y,z] mm, the symbol's elbow from its arrow in the weld's frame (along the run, toward the leader's side, across both), moving with the parts; along?: 0..1, where the arrow lands along the run; reset?: bool, back to the default place first → id, offset?, along?",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
