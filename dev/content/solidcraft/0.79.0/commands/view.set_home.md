{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.set_home",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.set_home.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.set_home.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.set_home.json)

## Input JSON Schema

Make the camera the design's Home view: Home goes to it instead of framing the model from the iso view (#19972). One undo step. A Home view set before is replaced.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` camera ` | [` ViewCamera `](#input-json-schema-type-viewcamera) | Yes | The camera Home goes to: \`\{target: \[x, y, z\], yaw, pitch, distance, fov?, roll?, up?\}\`, finite, with a distance above 0. Up is "z" or "y". |  |


### Referenced types

#### Input JSON Schema type ViewCamera

` object `

An orbit camera. Angles are in radians, about the frame the camera is in: the design's own FRONT and TOP when it has them, else its up axis.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance ` | ` number ` | Yes | From the target to the eye, in mm. | exclusiveMinimum: ` 0 ` |
| ` pitch ` | ` number ` | Yes | Elevation of the eye above the ground plane. |  |
| ` target ` | ` array ` of (` number `) | Yes | The point the camera looks at, in mm: \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` yaw ` | ` number ` | Yes | Turn about the up axis; 0 looks along +Y, from the front. |  |
| ` fov ` | ` number ` | No | Vertical field of view; 0 is orthographic. Default: 0. | default: ` 0.0 ` |
| ` frame ` | ` object \| null ` | No | The design frame the angles are in, as \`ui.camera\` and the view commands always give it: \{front, top\}, two principal world axes at right angles, or null for none (the up axis); a camera given back is turned into the design's current frame and shows the view it was captured at. Omitted: the angles are in the design's current frame. Anything else is refused. |  |
| ` roll ` | ` number ` | No | Rotation about the view direction, in radians. Default: 0. | default: ` 0.0 ` |
| ` up ` | ` string ` | No | The world axis pointing up. Default: z. | default: ` "z" `; enum: ` ["z", "y"] ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ViewCamera": {
      "description": "An orbit camera. Angles are in radians, about the frame the camera is in: the design's own FRONT and TOP when it has them, else its up axis.",
      "properties": {
        "distance": {
          "description": "From the target to the eye, in mm.",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "fov": {
          "default": 0.0,
          "description": "Vertical field of view; 0 is orthographic. Default: 0.",
          "type": "number"
        },
        "frame": {
          "description": "The design frame the angles are in, as `ui.camera` and the view commands always give it: {front, top}, two principal world axes at right angles, or null for none (the up axis); a camera given back is turned into the design's current frame and shows the view it was captured at. Omitted: the angles are in the design's current frame. Anything else is refused.",
          "type": [
            "object",
            "null"
          ]
        },
        "pitch": {
          "description": "Elevation of the eye above the ground plane.",
          "type": "number"
        },
        "roll": {
          "default": 0.0,
          "description": "Rotation about the view direction, in radians. Default: 0.",
          "type": "number"
        },
        "target": {
          "description": "The point the camera looks at, in mm: [x, y, z].",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "up": {
          "default": "z",
          "description": "The world axis pointing up. Default: z.",
          "enum": [
            "z",
            "y"
          ],
          "type": "string"
        },
        "yaw": {
          "description": "Turn about the up axis; 0 looks along +Y, from the front.",
          "type": "number"
        }
      },
      "required": [
        "target",
        "yaw",
        "pitch",
        "distance"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Make the camera the design's Home view: Home goes to it instead of framing the model from the\niso view (#19972). One undo step. A Home view set before is replaced.",
  "properties": {
    "camera": {
      "$ref": "#/$defs/ViewCamera",
      "description": "The camera Home goes to: `{target: [x, y, z], yaw, pitch, distance, fov?, roll?, up?}`,\nfinite, with a distance above 0. Up is \"z\" or \"y\"."
    }
  },
  "required": [
    "camera"
  ],
  "title": "ViewSetHomeParams",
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
camera: {target: [x,y,z], yaw, pitch, distance, fov?, roll?, up?: z|y} (Home goes to it, saved with the design; replaces the Home view set before)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "home",
  "id": "view.set_home",
  "label": "Set Current View as Home",
  "panel": "",
  "params": "camera: {target: [x,y,z], yaw, pitch, distance, fov?, roll?, up?: z|y} (Home goes to it, saved with the design; replaces the Home view set before)",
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
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | input: modified |
| 0.50.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
