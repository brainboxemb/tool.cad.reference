{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "view.reset_home — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-view.reset_home.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/view.reset_home.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`view.reset_home` takes no parameters: Home frames the model from the iso view again. One undo\nstep; refused when the design has no Home view of its own.",
    "title": "ViewResetHomeParams",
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
