{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "view.set_home — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-view.set_home.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/view.set_home.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "ViewCamera": {
        "description": "An orbit camera. Angles are in radians, about the up axis.",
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
  },
  "output": {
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
