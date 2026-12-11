{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "view.list",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/view.list.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/view.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/view.list.json)

## Input JSON Schema

\`view.list\` takes no parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.list` takes no parameters.",
  "title": "ViewListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` views ` | ` array ` of ([` ViewEntry `](#output-json-schema-type-viewentry)) | Yes | The design's named views, in the order they were made. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` views `

- ` Array item ` — [` ViewEntry `](#output-json-schema-type-viewentry)

### Referenced types

#### Output JSON Schema type ViewEntry

` object `

A named view, as \`view.list\` gives it. Only its schema is described here: the reply carries the design's own \[\`solidcraft\_doc::NamedView\`\] values.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance ` | ` number ` | Yes | From the target to the eye, in mm. | format: ` "double" ` |
| ` fov ` | ` number ` | Yes | Vertical field of view in radians; 0 is orthographic. | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The view's name. |  |
| ` pitch ` | ` number ` | Yes | Elevation of the eye, in radians. | format: ` "double" ` |
| ` roll ` | ` number ` | Yes | Rotation about the view direction in radians. | format: ` "double" ` |
| ` target ` | ` array ` of (` number `) | Yes | The point the camera looks at, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` up ` | ` string ` | Yes | World axis pointing up, serialized as "z" or "y". |  |
| ` yaw ` | ` number ` | Yes | Turn about the up axis, in radians. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ViewEntry": {
      "description": "A named view, as `view.list` gives it. Only its schema is described here: the reply carries\nthe design's own [`solidcraft_doc::NamedView`] values.",
      "properties": {
        "distance": {
          "description": "From the target to the eye, in mm.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fov": {
          "description": "Vertical field of view in radians; 0 is orthographic.",
          "format": "double",
          "type": "number"
        },
        "name": {
          "description": "The view's name.",
          "type": "string"
        },
        "pitch": {
          "description": "Elevation of the eye, in radians.",
          "format": "double",
          "type": "number"
        },
        "roll": {
          "description": "Rotation about the view direction in radians.",
          "format": "double",
          "type": "number"
        },
        "target": {
          "description": "The point the camera looks at, in mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "up": {
          "description": "World axis pointing up, serialized as \"z\" or \"y\".",
          "type": "string"
        },
        "yaw": {
          "description": "Turn about the up axis, in radians.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "name",
        "target",
        "yaw",
        "pitch",
        "distance",
        "fov",
        "roll",
        "up"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.list` returns.",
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
    "views": {
      "description": "The design's named views, in the order they were made.",
      "items": {
        "$ref": "#/$defs/ViewEntry"
      },
      "type": "array"
    }
  },
  "required": [
    "views"
  ],
  "title": "ViewListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text

```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "view.list",
  "label": "List Named Views",
  "panel": "",
  "params": "",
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
| [0.61.0](../../0.61.0/commands/view.list.md) | unchanged | output: modified |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.list.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.list.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.list.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.list.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.list.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.list.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.list.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.list.md) | unchanged | output: modified |
| [0.43.0](../../0.43.0/commands/view.list.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.list.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
