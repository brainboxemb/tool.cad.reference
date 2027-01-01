{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.list.json)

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
| ` views ` | ` array ` of ([` ViewEntry `](#output-json-schema-type-viewentry)) | Yes | The design's named views, in the order of their last save. |  |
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
| ` frame ` | [` ViewEntryFrame `](#output-json-schema-type-viewentryframe) \| ` null ` | No | The design frame the angles are in: the design's own FRONT and TOP when the view was saved, or the frame its camera named. Left out: the up axis. |  |


#### Output JSON Schema type ViewEntryFrame

` object `

The design frame a named view's angles are in: two world axes at right angles.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` front ` | ` array ` of (` number `) | Yes | Out of the FRONT face, a world axis: \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` top ` | ` array ` of (` number `) | Yes | Out of the TOP face, a world axis: \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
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
        "frame": {
          "anyOf": [
            {
              "$ref": "#/$defs/ViewEntryFrame"
            },
            {
              "type": "null"
            }
          ],
          "description": "The design frame the angles are in: the design's own FRONT and TOP when the view was\nsaved, or the frame its camera named. Left out: the up axis."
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
    },
    "ViewEntryFrame": {
      "description": "The design frame a named view's angles are in: two world axes at right angles.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "front": {
          "description": "Out of the FRONT face, a world axis: [x, y, z].",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "top": {
          "description": "Out of the TOP face, a world axis: [x, y, z].",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "front",
        "top"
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
      "description": "The design's named views, in the order of their last save.",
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
no parameters → views: [{name, target, yaw, pitch, distance, fov, roll, up, frame?}] (mm and radians, as view.save takes a camera), the design's named views in the order of their last save: view.save over a name moves that view to the end
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "view.list",
  "label": "List Named Views",
  "panel": "",
  "params": "no parameters → views: [{name, target, yaw, pitch, distance, fov, roll, up, frame?}] (mm and radians, as view.save takes a camera), the design's named views in the order of their last save: view.save over a name moves that view to the end",
  "ribbon": [
    {
      "group": "Views",
      "in_menu": true,
      "label": "List Named Views",
      "tab": "View"
    }
  ],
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
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
