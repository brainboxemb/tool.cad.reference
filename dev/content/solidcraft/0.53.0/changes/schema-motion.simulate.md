{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "motion.simulate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-motion.simulate.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/motion.simulate.md)

[Current command](../commands/motion.simulate.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/drives ` | See value pair 2 | See value pair 2 |
| ` /properties/forces ` | **Not present** | ` {"description": "Force elements: motors, joint springs, springs between two parts and loads. Units: N, N·m,\nmm, degrees, N/mm, N·m/rad (see each).", "items": {"$ref": "#/$defs/ForceParam"}, "type": ["array", "null"]} ` |
| ` /properties/include_reactions ` | **Not present** | ` {"description": "Return the force and torque each joint puts on its B side at every sample (default false).", "type": ["boolean", "null"]} ` |
| ` /properties/integrator ` | See value pair 5 | See value pair 5 |
| ` /properties/output_interval/description ` | ` "Time between the samples returned, s (default: duration / 100, at least the step)." ` | ` "Time between the samples returned, s (default: duration / 100; at least the step with \"rk4\")." ` |
| ` /properties/output_path ` | **Not present** | ` {"description": "Also write the whole result, samples included, to this JSON file.", "type": ["string", "null"]} ` |
| ` /properties/study ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/IdOrName"}, {"type": "null"}], "description": "A motion study followed as drives over the simulated duration (as `drives: [{study}]`)."} `` |
| ` /properties/summary_only ` | **Not present** | `` {"description": "Return the `summary` only, no samples (default false).", "type": ["boolean", "null"]} `` |
| ` /properties/use_joint_dynamics ` | **Not present** | `` {"description": "Apply the damping of `joint.dynamics` as a damper on each joint value (default false: joint\ndynamics are ignored; friction is not simulated).", "type": ["boolean", "null"]} `` |

#### Value pair 1: ` /$defs `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "AdaptiveIntegrator": {
    "additionalProperties": false,
    "description": "Dormand–Prince 5(4) with error control.",
    "properties": {
      "abs_tol": {
        "description": "Absolute error tolerance (default 1e-6).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "max_step": {
        "description": "Largest step, s (default: the output interval).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "min_step": {
        "description": "Smallest step, s (default 1e-9).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "rel_tol": {
        "description": "Relative error tolerance (default 1e-6).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "type": {
        "$ref": "#/$defs/AdaptiveTag"
      }
    },
    "required": [
      "type"
    ],
    "type": "object"
  },
  "AdaptiveTag": {
    "description": "The adaptive integrator's name.",
    "enum": [
      "adaptive"
    ],
    "type": "string"
  },
  "AnchorParam": {
    "additionalProperties": false,
    "description": "A point of a part, or of the ground.",
    "properties": {
      "occurrence": {
        "$ref": "#/$defs/IdOrName",
        "description": "The occurrence (id or name); a grounded one, or 0 (the root), is the ground."
      },
      "point": {
        "description": "The point in world mm where the run starts (default: the part's centre of mass, or the\nworld origin on the ground).",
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
      }
    },
    "required": [
      "occurrence"
    ],
    "type": "object"
  },
  "DriveParam": {
    "anyOf": [
      {
        "$ref": "#/$defs/JointDrive"
      },
      {
        "$ref": "#/$defs/StudyDrive"
      }
    ],
    "description": "A drive: a joint value on a profile, or a motion study."
  },
  "FixedIntegrator": {
    "description": "A fixed-step integrator's name.",
    "oneOf": [
      {
        "const": "rk4",
        "description": "Classical fourth-order Runge–Kutta with the run's `step`.",
        "type": "string"
      }
    ]
  },
  "ForceParam": {
    "description": "A force element.",
    "oneOf": [
      {
        "additionalProperties": false,
        "description": "A motor: an effort (N·m on an angular value, N on a linear one) along a joint value, on a\nprofile; it pushes B's side forward.",
        "properties": {
          "effort": {
            "$ref": "#/$defs/ProfileParam"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "joint": {
            "$ref": "#/$defs/IdOrName"
          },
          "type": {
            "const": "motor",
            "type": "string"
          }
        },
        "required": [
          "type",
          "joint",
          "effort"
        ],
        "type": "object"
      },
      {
        "additionalProperties": false,
        "description": "A spring and damper on a joint value: it pushes back by `stiffness·(value − rest) +\ndamping·rate`. Angular values: N·m/rad and N·m·s/rad, `rest` in degrees. Linear values:\nN/mm and N·s/mm, `rest` in mm.",
        "properties": {
          "damping": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "joint": {
            "$ref": "#/$defs/IdOrName"
          },
          "rest": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "stiffness": {
            "format": "double",
            "type": "number"
          },
          "type": {
            "const": "joint_spring",
            "type": "string"
          }
        },
        "required": [
          "type",
          "joint",
          "stiffness"
        ],
        "type": "object"
      },
      {
        "additionalProperties": false,
        "description": "A spring and damper between two points: its tension is `stiffness·(length − free_length) +\ndamping·(rate of length) + preload`. Stiffness in N/mm, damping in N·s/mm, free_length in\nmm, preload in N.",
        "properties": {
          "a": {
            "$ref": "#/$defs/AnchorParam"
          },
          "b": {
            "$ref": "#/$defs/AnchorParam"
          },
          "damping": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "free_length": {
            "format": "double",
            "type": "number"
          },
          "preload": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "stiffness": {
            "format": "double",
            "type": "number"
          },
          "type": {
            "const": "spring",
            "type": "string"
          }
        },
        "required": [
          "type",
          "a",
          "b",
          "stiffness",
          "free_length"
        ],
        "type": "object"
      },
      {
        "additionalProperties": false,
        "description": "A constant force (N, world) at a point of a moving part, and a constant torque (N·m, world).",
        "properties": {
          "force": {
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
          "occurrence": {
            "$ref": "#/$defs/IdOrName"
          },
          "point": {
            "description": "World mm where the run starts (default: the centre of mass).",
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
          "torque": {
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
          "type": {
            "const": "load",
            "type": "string"
          }
        },
        "required": [
          "type",
          "occurrence"
        ],
        "type": "object"
      }
    ]
  },
  "IdOrName": {
    "description": "A feature's id (a number) or its name.",
    "type": [
      "number",
      "string"
    ]
  },
  "IntegratorParam": {
    "anyOf": [
      {
        "$ref": "#/$defs/FixedIntegrator"
      },
      {
        "$ref": "#/$defs/AdaptiveIntegrator"
      }
    ],
    "description": "\"rk4\", or an adaptive integrator."
  },
  "JointDrive": {
    "additionalProperties": false,
    "description": "A joint value made to follow a profile.",
    "properties": {
      "index": {
        "description": "Which of its values (default 0).",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "joint": {
        "$ref": "#/$defs/IdOrName",
        "description": "The joint (id or name); it must be simulated."
      },
      "profile": {
        "$ref": "#/$defs/ProfileParam"
      }
    },
    "required": [
      "joint",
      "profile"
    ],
    "type": "object"
  },
  "ProfileParam": {
    "description": "A value along time (s). Its numbers are in the units of what it describes: degrees (and\ndegrees per second) for an angular drive, mm for a linear one, N·m for a motor on an angular\nvalue, N for one on a linear value. `phase` is in degrees and `frequency` in Hz.",
    "oneOf": [
      {
        "additionalProperties": false,
        "description": "`value`.",
        "properties": {
          "type": {
            "const": "constant",
            "type": "string"
          },
          "value": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "type",
          "value"
        ],
        "type": "object"
      },
      {
        "additionalProperties": false,
        "description": "`value + rate·t` (value default: a drive's joint value now, 0 for a motor).",
        "properties": {
          "rate": {
            "format": "double",
            "type": "number"
          },
          "type": {
            "const": "linear",
            "type": "string"
          },
          "value": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          }
        },
        "required": [
          "type",
          "rate"
        ],
        "type": "object"
      },
      {
        "additionalProperties": false,
        "description": "From `from` to `to` between `start` (default 0) and `start + duration`, along a cycloidal\nstep whose speed and acceleration start and end at zero.",
        "properties": {
          "duration": {
            "format": "double",
            "type": "number"
          },
          "from": {
            "format": "double",
            "type": "number"
          },
          "start": {
            "default": 0.0,
            "format": "double",
            "type": "number"
          },
          "to": {
            "format": "double",
            "type": "number"
          },
          "type": {
            "const": "ramp",
            "type": "string"
          }
        },
        "required": [
          "type",
          "from",
          "to",
          "duration"
        ],
        "type": "object"
      },
      {
        "additionalProperties": false,
        "description": "`offset + amplitude·sin(2π·frequency·t + phase)`.",
        "properties": {
          "amplitude": {
            "format": "double",
            "type": "number"
          },
          "frequency": {
            "format": "double",
            "type": "number"
          },
          "offset": {
            "default": 0.0,
            "format": "double",
            "type": "number"
          },
          "phase": {
            "default": 0.0,
            "format": "double",
            "type": "number"
          },
          "type": {
            "const": "harmonic",
            "type": "string"
          }
        },
        "required": [
          "type",
          "amplitude",
          "frequency"
        ],
        "type": "object"
      },
      {
        "additionalProperties": false,
        "description": "[time, value] points, times increasing: linear in between, held before the first and\nafter the last.",
        "properties": {
          "points": {
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "type": "array"
          },
          "type": {
            "const": "table",
            "type": "string"
          }
        },
        "required": [
          "type",
          "points"
        ],
        "type": "object"
      }
    ]
  },
  "StudyDrive": {
    "additionalProperties": false,
    "description": "The joint values of a motion study followed as drives.",
    "properties": {
      "duration": {
        "description": "Seconds the study's whole timeline takes (default: the simulated duration).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "study": {
        "$ref": "#/$defs/IdOrName",
        "description": "The motion study (id or name)."
      }
    },
    "required": [
      "study"
    ],
    "type": "object"
  }
}
```

#### Value pair 2: ` /properties/drives `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "Imposed motions: joint values made to follow a profile (the run reports what they take),\neach {joint, index?, profile} or {study, duration?}. Units: degrees for angular values and\nmm for linear ones (rates per second); the profile should start at the joint's own value.",
  "items": {
    "$ref": "#/$defs/DriveParam"
  },
  "type": [
    "array",
    "null"
  ]
}
```

#### Value pair 5: ` /properties/integrator `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/IntegratorParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "How the equations are stepped: \"rk4\" (default: fixed steps of `step`) or an adaptive\nDormand–Prince 5(4) with error control, {\"type\": \"adaptive\", \"rel_tol\"?, \"abs_tol\"?,\n\"min_step\"?, \"max_step\"?} (tolerances default 1e-6, steps 1e-9 s to the output interval;\n`step` is then unused)."
}
```

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/DriveSample ` | See value pair 1 | See value pair 1 |
| ` /$defs/DriveSummary ` | See value pair 2 | See value pair 2 |
| ` /$defs/JointReaction ` | See value pair 3 | See value pair 3 |
| ` /$defs/JointSummary ` | See value pair 4 | See value pair 4 |
| ` /$defs/JointValues/properties/at_stop ` | **Not present** | `` {"description": "Which of `values` sit at a saved limit (present only when the joint has saved limits).", "items": {"type": "boolean"}, "type": ["array", "null"]} `` |
| ` /$defs/SimulationEnergy/properties/dissipated ` | **Not present** | `` {"description": "Energy taken out since the start by dampers (only with `forces` or `use_joint_dynamics`).", "format": "double", "type": ["number", "null"]} `` |
| ` /$defs/SimulationEnergy/properties/input ` | **Not present** | ` {"description": "Work put in since the start by drives, motors and loads (only when the run has any).", "format": "double", "type": ["number", "null"]} ` |
| ` /$defs/SimulationEnergy/properties/spring ` | **Not present** | `` {"description": "Energy stored in springs, joint springs included (only with `forces` or `use_joint_dynamics`).", "format": "double", "type": ["number", "null"]} `` |
| ` /$defs/SimulationSample/properties/drives ` | **Not present** | ` {"description": "What each drive takes, in the order given (when there are drives).", "items": {"$ref": "#/$defs/DriveSample"}, "type": "array"} ` |
| ` /$defs/SimulationSample/properties/reactions ` | **Not present** | `` {"description": "Every simulated joint's reaction (when `include_reactions` is true).", "items": {"$ref": "#/$defs/JointReaction"}, "type": "array"} `` |
| ` /$defs/SimulationSummary ` | See value pair 11 | See value pair 11 |
| ` /properties/output_path ` | **Not present** | ` {"description": "The file the whole result was written to.", "type": ["string", "null"]} ` |
| ` /properties/samples/description ` | **Not present** | `` "Empty with `summary_only`." `` |
| ` /properties/summary ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/SimulationSummary"}, {"type": "null"}], "description": "Peaks and RMS values (with drives, forces, `include_reactions` or `summary_only`)."} `` |

#### Value pair 1: ` /$defs/DriveSample `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "What a drive takes at one time.",
  "properties": {
    "effort": {
      "description": "What the drive applies along the value: N·m for an angle, N for a distance.",
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "index": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "joint": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "power_w": {
      "description": "Effort times rate, W.",
      "format": "double",
      "type": "number"
    },
    "velocity": {
      "description": "The value's rate: degrees/s for an angle, mm/s for a distance.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "joint",
    "index",
    "effort",
    "velocity",
    "power_w"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/DriveSummary `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "A drive over the run.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "index": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "joint": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "max_effort": {
      "description": "Largest absolute effort over the output samples (N·m or N).",
      "format": "double",
      "type": "number"
    },
    "max_power_w": {
      "description": "Largest absolute power, W.",
      "format": "double",
      "type": "number"
    },
    "rms_effort": {
      "format": "double",
      "type": "number"
    },
    "rms_power_w": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "joint",
    "index",
    "max_effort",
    "rms_effort",
    "max_power_w",
    "rms_power_w"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/JointReaction `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "What a joint puts on its B side at one time.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "force": {
      "description": "World force, N.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "joint": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "torque": {
      "description": "World torque about the joint frame's origin, N·m.",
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
    "joint",
    "force",
    "torque"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/JointSummary `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "A joint's reaction over the run.",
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
    "max_force_n": {
      "description": "Largest force magnitude over the output samples, N.",
      "format": "double",
      "type": "number"
    },
    "max_torque_nm": {
      "description": "Largest torque magnitude over the output samples, N·m.",
      "format": "double",
      "type": "number"
    },
    "rms_force_n": {
      "description": "Root mean square of the force magnitude over the output samples, N.",
      "format": "double",
      "type": "number"
    },
    "rms_torque_nm": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "joint",
    "max_force_n",
    "rms_force_n",
    "max_torque_nm",
    "rms_torque_nm"
  ],
  "type": "object"
}
```

#### Value pair 11: ` /$defs/SimulationSummary `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "Peaks and root mean squares over the output samples (each counting once).",
  "properties": {
    "drives": {
      "items": {
        "$ref": "#/$defs/DriveSummary"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "joints": {
      "items": {
        "$ref": "#/$defs/JointSummary"
      },
      "type": "array"
    }
  },
  "required": [
    "joints"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
