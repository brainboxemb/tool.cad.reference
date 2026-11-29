{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "joint.dynamics — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-joint.dynamics.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/joint.dynamics.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "IdOrName": {
        "description": "A feature's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Set or clear what a simulator reads for one value of a joint. URDF export writes these; the\njoint solver does not use them. Give none of the four to clear the value's dynamics.",
    "properties": {
      "damping": {
        "default": null,
        "description": "Damping, in N s/m or N m s/rad. 0 or more.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "effort": {
        "default": null,
        "description": "The most force or torque, in N or N m. Above 0.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "friction": {
        "default": null,
        "description": "Friction, in N or N m. 0 or more.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "index": {
        "default": null,
        "description": "Which of the joint's values. Default: 0.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "joint": {
        "$ref": "#/$defs/IdOrName",
        "description": "The joint, by id or name."
      },
      "velocity": {
        "default": null,
        "description": "The highest speed, in m/s or rad/s. Above 0.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "joint"
    ],
    "title": "JointDynamicsParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `joint.dynamics` returns.",
    "properties": {
      "damping": {
        "description": "The damping now saved.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "effort": {
        "description": "The effort now saved.",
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
      "friction": {
        "description": "The friction now saved.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "index": {
        "description": "The value set.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "joint": {
        "description": "The joint, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "velocity": {
        "description": "The velocity now saved.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "joint",
      "index",
      "effort",
      "velocity",
      "damping",
      "friction"
    ],
    "title": "JointDynamicsResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
