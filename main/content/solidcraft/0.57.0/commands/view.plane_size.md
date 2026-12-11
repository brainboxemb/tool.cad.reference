{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "view.plane_size",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/view.plane_size.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/view.plane_size.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/view.plane_size.json)

## Input JSON Schema

Set the size a construction plane is drawn at. Display only: the plane itself does not change.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` plane ` | ` string ` | Yes | The construction plane, by name. |  |
| ` extent ` | ` array \| null ` | No | \`\[x0, y0, x1, y1\]\` in mm, in the plane's own x and y about its origin (x1 \> x0, y1 \> y0, within 10 km), or null: back to a size that follows the zoom. | minItems: ` 4 `; maxItems: ` 4 ` |


### Structure: ` extent `

- ` Array item ` — ` number `: format: ` "double" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set the size a construction plane is drawn at. Display only: the plane itself does not\nchange.",
  "properties": {
    "extent": {
      "description": "`[x0, y0, x1, y1]` in mm, in the plane's own x and y about its origin (x1 > x0, y1 > y0,\nwithin 10 km), or null: back to a size that follows the zoom.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 4,
      "minItems": 4,
      "type": [
        "array",
        "null"
      ]
    },
    "plane": {
      "description": "The construction plane, by name.",
      "type": "string"
    }
  },
  "required": [
    "plane"
  ],
  "title": "PlaneSizeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.plane\_size\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` extent ` | ` array \| null ` | Yes | Its drawn rectangle now; null: a square that follows the zoom. | minItems: ` 4 `; maxItems: ` 4 ` |
| ` plane ` | ` string ` | Yes | The plane, by name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` extent `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.plane_size` returns.",
  "properties": {
    "extent": {
      "description": "Its drawn rectangle now; null: a square that follows the zoom.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 4,
      "minItems": 4,
      "type": [
        "array",
        "null"
      ]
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
    "plane": {
      "description": "The plane, by name.",
      "type": "string"
    }
  },
  "required": [
    "plane",
    "extent"
  ],
  "title": "PlaneSized",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
plane: construction plane name; extent: [x0, y0, x1, y1] (mm, in the plane's own x and y about its origin) | null (back to a size that follows the zoom). Display only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "scale",
  "id": "view.plane_size",
  "label": "Resize Plane",
  "panel": "",
  "params": "plane: construction plane name; extent: [x0, y0, x1, y1] (mm, in the plane's own x and y about its origin) | null (back to a size that follows the zoom). Display only",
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
| [0.61.0](../../0.61.0/commands/view.plane_size.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.plane_size.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.plane_size.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.plane_size.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.plane_size.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.plane_size.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
