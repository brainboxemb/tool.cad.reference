{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "view.reset_home",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/view.reset_home.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/view.reset_home.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/view.reset_home.json)

## Input JSON Schema

\`view.reset\_home\` takes no parameters: Home frames the model from the iso view again. One undo step; refused when the design has no Home view of its own.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.reset_home` takes no parameters: Home frames the model from the iso view again. One undo\nstep; refused when the design has no Home view of its own.",
  "title": "ViewResetHomeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.set\_home\` and \`view.reset\_home\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` home ` | [` ViewEntry `](#output-json-schema-type-viewentry) \| ` null ` | Yes | The camera Home goes to now; none: the iso view framing the model. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` home `

- ` anyOf 1 ` — [` ViewEntry `](#output-json-schema-type-viewentry)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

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
  "description": "What `view.set_home` and `view.reset_home` return.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "home": {
      "anyOf": [
        {
          "$ref": "#/$defs/ViewEntry"
        },
        {
          "type": "null"
        }
      ],
      "description": "The camera Home goes to now; none: the iso view framing the model."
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
    "home"
  ],
  "title": "ViewHome",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
(none) Home frames the model from the iso view again
```

```json
{
  "disabled_reason": "the design has no Home view of its own: Home already frames the model from the iso view",
  "enabled": false,
  "icon": "home",
  "id": "view.reset_home",
  "label": "Reset Home View",
  "panel": "",
  "params": "(none) Home frames the model from the iso view again",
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
| [0.61.0](../../0.61.0/commands/view.reset_home.md) | unchanged | output: modified |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.reset_home.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.reset_home.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.reset_home.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.reset_home.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.reset_home.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
