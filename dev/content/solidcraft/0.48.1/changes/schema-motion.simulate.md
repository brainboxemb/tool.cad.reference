{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "motion.simulate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-motion.simulate.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/motion.simulate.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Simulate the assembly's moving rigid groups as rigid bodies under gravity, through its joints\nand motion links, from where they are now and at rest. Read-only: the design does not move.",
    "properties": {
      "duration": {
        "description": "Simulated time, s (> 0, at most 3600).",
        "format": "double",
        "type": "number"
      },
      "gravity": {
        "description": "Gravity, mm/s² (default [0, 0, −9806.65]: standard gravity along −Z).",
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
      "output_interval": {
        "description": "Time between the samples returned, s (default: duration / 100, at least the step).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "step": {
        "description": "Integration step, s (default 0.001).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "duration"
    ],
    "title": "SimulateParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "GroupPose": {
        "description": "A rigid group's frame at one time (world, mm): its origin and unit axes.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "group": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "origin": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "x": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "y": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "z": {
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
          "group",
          "origin",
          "x",
          "y",
          "z"
        ],
        "type": "object"
      },
      "JointValues": {
        "description": "A joint's values at one time, in the units `joint.list` gives (degrees and mm).",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "joint": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "values": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "type": "array"
          }
        },
        "required": [
          "joint",
          "values"
        ],
        "type": "object"
      },
      "SimulatedGroup": {
        "description": "A moving rigid group of the run.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "group": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "mass_kg": {
            "format": "double",
            "type": "number"
          },
          "occurrences": {
            "description": "Its occurrences (as `assembly.mass_properties` lists them).",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          }
        },
        "required": [
          "group",
          "occurrences",
          "mass_kg"
        ],
        "type": "object"
      },
      "SimulationEnergy": {
        "description": "Energies at one time, J.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "kinetic": {
            "format": "double",
            "type": "number"
          },
          "potential": {
            "description": "Gravity's potential energy, zero at the world origin.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "kinetic",
          "potential"
        ],
        "type": "object"
      },
      "SimulationSample": {
        "description": "The assembly at one time.",
        "properties": {
          "energy": {
            "$ref": "#/$defs/SimulationEnergy"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "groups": {
            "description": "Every moving rigid group's frame.",
            "items": {
              "$ref": "#/$defs/GroupPose"
            },
            "type": "array"
          },
          "joints": {
            "items": {
              "$ref": "#/$defs/JointValues"
            },
            "type": "array"
          },
          "time": {
            "description": "s.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "time",
          "groups",
          "joints",
          "energy"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `motion.simulate` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "groups": {
        "items": {
          "$ref": "#/$defs/SimulatedGroup"
        },
        "type": "array"
      },
      "joints": {
        "description": "The joints simulated (between two rigid groups, one at least moving), by id.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "links": {
        "description": "The motion links simulated, by index.",
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "max_constraint_error": {
        "description": "Maximum absolute constraint-equation residual at output samples.\nTranslation equations use mm. Angular links use radians, and axis alignment\nequations use dimensionless residuals.",
        "format": "double",
        "type": "number"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "redundant_equations": {
        "description": "Joint equations that repeat others (a planar linkage of revolutes).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "samples": {
        "items": {
          "$ref": "#/$defs/SimulationSample"
        },
        "type": "array"
      },
      "steps": {
        "description": "Integration steps taken.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "groups",
      "joints",
      "links",
      "samples",
      "steps",
      "max_constraint_error",
      "redundant_equations"
    ],
    "title": "SimulateResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
