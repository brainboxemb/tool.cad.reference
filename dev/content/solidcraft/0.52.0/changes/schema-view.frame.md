{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "view.frame — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-view.frame.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/view.frame.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "FrameFace": {
        "description": "The face to set: front or top.",
        "enum": [
          "front",
          "top"
        ],
        "type": "string"
      },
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
            "description": "The design frame the angles are in, as `ui.camera` and the view commands give it: {front, top}, two world axes. Omitted or null: the design's current frame.",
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
    "description": "Give the design its own FRONT and TOP, or go back to the up axis preference. The principal\naxis nearest the view becomes the face that is set; the other face stays where it was when it\nis at right angles to it, else it becomes the axis nearest the screen's up. The standard views,\nHome and the orbit follow the design's frame; geometry doesn't move. Saved with the design; one\nundo step. The viewport turns to the face that was set (Home after a reset). Give `set` or\n`reset: true`, not both.",
    "properties": {
      "camera": {
        "$ref": "#/$defs/ViewCamera",
        "description": "The current view, as `ui.camera` and the view commands give it. Required with `set`. With\n`reset`, the viewport keeps its projection; without one, it starts from Home."
      },
      "reset": {
        "default": null,
        "description": "true: the design drops its own frame and follows the up axis preference again. Default:\nfalse.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "set": {
        "anyOf": [
          {
            "$ref": "#/$defs/FrameFace"
          },
          {
            "type": "null"
          }
        ],
        "description": "The face the view becomes: front or top. Needs `camera`. Refused while the view is midway\nbetween two principal axes."
      }
    },
    "title": "ViewFrameParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Camera": {
        "description": "A camera orbiting a target point, as the view commands give it back. Angles are in radians, about the design frame in `frame` when there is one, else about the up axis.",
        "properties": {
          "distance": {
            "description": "From the target to the eye, in mm.",
            "exclusiveMinimum": 0,
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "fov": {
            "default": 0.0,
            "description": "Vertical field of view; 0 is orthographic. Default: 0.",
            "exclusiveMaximum": 3.141592653589793,
            "minimum": 0,
            "type": "number"
          },
          "frame": {
            "description": "The design's own frame the angles are in (#6455): {front, top}, two world axes at right angles. Omitted or null: the up axis. A frame that is not two principal axes at right angles reads as none.",
            "type": [
              "object",
              "null"
            ]
          },
          "pitch": {
            "description": "Elevation above the ground plane, from -π/2 (looking up) to π/2 (looking down).",
            "type": "number"
          },
          "roll": {
            "default": 0.0,
            "description": "Turn about the viewing direction; 0 keeps the up axis upright. Default: 0.",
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
            "description": "The world's up axis. Default: z.",
            "enum": [
              "z",
              "y"
            ]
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
    "anyOf": [
      {
        "description": "After `set`: the design's own frame.",
        "properties": {
          "camera": {
            "$ref": "#/$defs/Camera",
            "description": "The camera now, looking at the face that was set."
          },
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
          "param_warnings": {
            "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
            "items": {
              "type": "string"
            },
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
          "top",
          "camera"
        ],
        "type": "object"
      },
      {
        "description": "After `reset`: no frame of its own.",
        "properties": {
          "camera": {
            "$ref": "#/$defs/Camera",
            "description": "The camera now, at Home."
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "frame": {
            "description": "Always null: the design follows the up axis preference.",
            "type": "null"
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
          "frame",
          "camera"
        ],
        "type": "object"
      }
    ],
    "description": "What `view.frame` returns: the design's frame now, and the camera the viewport turned to.",
    "title": "ViewFrameResult"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
