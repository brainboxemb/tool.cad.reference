{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "motion.motor_check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-motion.motor_check.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/motion.motor_check.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
      "ConverterParam": {
        "additionalProperties": false,
        "description": "The power electronics of one motor, able to drive and brake both ways round.",
        "properties": {
          "efficiency": {
            "description": "Share of the power that gets through, both ways (above 0, at most 1; default 1).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "max_duty": {
            "description": "The largest share of the supply's voltage the motor gets (above 0, at most 1; default 1).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "standing_loss": {
            "description": "What it takes at all times of the run, W (default 0).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          }
        },
        "type": "object"
      },
      "DamperModelParam": {
        "description": "How a damper's force follows the compression and its speed.",
        "oneOf": [
          {
            "const": "linear",
            "description": "`c·v`, with `c` in N·s/mm (N·m·s/rad on an angle).",
            "type": "string"
          },
          {
            "const": "quadratic",
            "description": "`c·v²`, with `c` in N·s²/mm² (N·m·s²/rad² on an angle).",
            "type": "string"
          },
          {
            "const": "table",
            "description": "A force-stroke curve, `table`: [[stroke, force], ...]. It does not depend on the speed, except that it ramps up\nfrom nothing at rest to its full value over the first mm/s (deg/s) of compression speed (more with a long step on a\nlight mass), so that a damper under a steady push settles instead of chattering.",
            "type": "string"
          }
        ]
      },
      "DamperParam": {
        "additionalProperties": false,
        "description": "An end-of-stroke damper at one limit of a joint value. It is a force element that starts\n`stroke` before the limit and is compressed as the value goes on toward it: while the\ncompression grows it resists with a force of the compression speed (`c·v`, `c·v²`) or of the\ncompression (`table`), and its return spring pushes back. The joint's end-stop behind it takes\nover where the stroke is used up (the damper has bottomed out, and the run says so).",
        "properties": {
          "bound": {
            "$ref": "#/$defs/LimitBound",
            "description": "Which limit the damper is at."
          },
          "c": {
            "description": "The coefficient of \"linear\" and \"quadratic\" (≥ 0).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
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
            "description": "The joint (id or name); it must be simulated and have a limit at `bound`."
          },
          "max_energy_per_hour_j": {
            "description": "What it can absorb in an hour, J: the run warns when the energy it absorbed, over the\nsimulated time and extrapolated to an hour, is more.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "max_energy_per_impact_j": {
            "description": "What the damper can absorb in one impact, J: the run warns of an impact that absorbs more.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "model": {
            "anyOf": [
              {
                "$ref": "#/$defs/DamperModelParam"
              },
              {
                "type": "null"
              }
            ],
            "description": "How its force follows the compression and speed (default \"linear\" with `c`, or \"table\" with `table`)."
          },
          "return_spring": {
            "anyOf": [
              {
                "$ref": "#/$defs/ReturnSpringParam"
              },
              {
                "type": "null"
              }
            ],
            "description": "The internal return spring (default none)."
          },
          "stroke": {
            "description": "How far it can be compressed, mm (degrees on an angle); at most the width of the limits\n(less the other damper's stroke, if the joint has one at the other limit too).",
            "format": "double",
            "type": "number"
          },
          "table": {
            "description": "The points [stroke, force] of \"table\" (stroke in mm or degrees, from 0, increasing; force in N or N·m, ≥ 0): linear in between, held outside; the force ramps up with the speed over the first mm/s (deg/s), lengthened with a long fixed step on a light mass.",
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "type": [
              "array",
              "null"
            ]
          }
        },
        "required": [
          "joint",
          "bound",
          "stroke"
        ],
        "type": "object"
      },
      "DemandSource": {
        "description": "What of the run a motor has to deliver.",
        "oneOf": [
          {
            "const": "drive",
            "description": "What the run's drive on the joint value takes to make it follow.",
            "type": "string"
          },
          {
            "const": "motor",
            "description": "The effort of the run's motors (`forces`) on the joint value.",
            "type": "string"
          }
        ]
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
      "EndStopOverride": {
        "additionalProperties": false,
        "description": "One limit (or both limits) of a joint value that stops differently from the rest.",
        "properties": {
          "bound": {
            "anyOf": [
              {
                "$ref": "#/$defs/LimitBound"
              },
              {
                "type": "null"
              }
            ],
            "description": "Which limit (default both)."
          },
          "damping": {
            "description": "Its damping (needs a stiffness, here or in `end_stops`).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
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
            "description": "The joint (id or name); it must be simulated and have the limit."
          },
          "stiffness": {
            "description": "A compliant end-stop with this stiffness (> 0).",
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
        "type": "object"
      },
      "EndStopsParam": {
        "additionalProperties": false,
        "description": "How the joints' motion limits stop the motion. Each saved limit of a simulated joint is a rigid\nstop by default (a hard stop with no bounce: the value that reaches it loses its speed toward\nit, and the impact is reported); a `stiffness` makes them compliant, one-sided spring-dampers\nthat only push back, both limits of a value alike. A compliant end-stop a value starts past\npushes it back at once. A value that a drive or a motion link imposes keeps its rigid stops\n(the run says so).",
        "properties": {
          "damping": {
            "description": "Damping of the compliant end-stops (default 0), N·s/mm or N·m·s/rad; needs `stiffness`.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "limits": {
            "description": "End-stops that differ from the others, each {joint, index?, bound?, stiffness?, damping?}.",
            "items": {
              "$ref": "#/$defs/EndStopOverride"
            },
            "type": [
              "array",
              "null"
            ]
          },
          "stiffness": {
            "description": "Makes every end-stop compliant: its stiffness, N/mm on a length, N·m/rad on an angle (> 0).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          }
        },
        "type": "object"
      },
      "ExportFormat": {
        "description": "The file format of `output_path`.",
        "oneOf": [
          {
            "const": "json",
            "description": "The result as JSON, every instant included.",
            "type": "string"
          },
          {
            "const": "csv",
            "description": "One row per output instant and source, columns `time_s,source,name,fx,fy,fz,mx,my,mz`\n(forces in N, moments in N·m; a bolt row has its shear along x and y and its axial force\nalong z, and no moments).",
            "type": "string"
          }
        ]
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
      "LimitBound": {
        "description": "Which end of a joint value's limits.",
        "oneOf": [
          {
            "const": "min",
            "description": "The lower limit: stops the value going down.",
            "type": "string"
          },
          {
            "const": "max",
            "description": "The upper limit: stops the value going up.",
            "type": "string"
          }
        ]
      },
      "MotorAxisParam": {
        "additionalProperties": false,
        "description": "A joint value and the motor on it.",
        "properties": {
          "converter": {
            "anyOf": [
              {
                "$ref": "#/$defs/ConverterParam"
              },
              {
                "type": "null"
              }
            ],
            "description": "The converter between the supply and the motor (default: an ideal one at full duty)."
          },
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
            "description": "The joint (id or name); the run must simulate it."
          },
          "load_includes_rotor_inertia": {
            "description": "Whether the moving parts of the run already include the rotor's inertia. Needed with\n`motor.rotor_inertia`: when false, the torque that speeds the rotor up is added.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "motor": {
            "$ref": "#/$defs/MotorParam"
          },
          "source": {
            "anyOf": [
              {
                "$ref": "#/$defs/DemandSource"
              },
              {
                "type": "null"
              }
            ],
            "description": "What the motor has to deliver: the run's \"drive\" on the value or its \"motor\" forces.\nDefault: the drive when there is one, otherwise the motors."
          },
          "transmission": {
            "anyOf": [
              {
                "$ref": "#/$defs/TransmissionParam"
              },
              {
                "type": "null"
              }
            ],
            "description": "What is between the motor's shaft and the joint (default: nothing, direct drive)."
          }
        },
        "required": [
          "joint",
          "motor"
        ],
        "type": "object"
      },
      "MotorParam": {
        "additionalProperties": false,
        "description": "A brushed DC motor. The check names every number it lacks.",
        "properties": {
          "back_emf_constant": {
            "description": "Ke, V·s/rad. Needed; the same number as Kt for a motor without iron losses.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "continuous_current": {
            "description": "The current the winding carries for good, A: compared with the RMS current over the duty\nperiod, and what overloads are counted from.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "name": {
            "description": "What the motor is called in the result (default: the joint's name).",
            "type": [
              "string",
              "null"
            ]
          },
          "occurrence": {
            "anyOf": [
              {
                "$ref": "#/$defs/IdOrName"
              },
              {
                "type": "null"
              }
            ],
            "description": "The part (occurrence id or name) that is the motor, for a thermal analysis of its loss."
          },
          "peak_current": {
            "description": "The largest current at any instant, A.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "resistance": {
            "description": "Winding resistance, ohm, at the temperature it runs at. Needed.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "rotor_inertia": {
            "description": "The rotor's inertia about its shaft, kg·mm² (1 kg·cm² = 100 kg·mm²).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "torque_constant": {
            "description": "Kt, N·m/A. Needed.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          }
        },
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
      "ReturnSpringParam": {
        "additionalProperties": false,
        "description": "A damper's internal return spring: it pushes the value back out by `stiffness·x + preload`\n(x the compression) whatever the speed.",
        "properties": {
          "preload": {
            "description": "Its force at the start of the stroke, N or N·m (default 0).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "stiffness": {
            "description": "N/mm on a length, N·m/rad on an angle (≥ 0).",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "stiffness"
        ],
        "type": "object"
      },
      "SimulateParams": {
        "additionalProperties": false,
        "description": "Simulate the assembly's moving rigid groups as rigid bodies under gravity, through its joints\nand motion links, from where they are now and at rest. Read-only: the design does not move.",
        "properties": {
          "dampers": {
            "description": "End-of-stroke dampers at joint limits, each {joint, index?, bound, stroke, model?, c?, table?,\nreturn_spring?, max_energy_per_impact_j?, max_energy_per_hour_j?}; the run reports every\nimpact and warns when one exceeds a damper's energy capacity.",
            "items": {
              "$ref": "#/$defs/DamperParam"
            },
            "type": [
              "array",
              "null"
            ]
          },
          "drives": {
            "description": "Imposed motions: joint values made to follow a profile (the run reports what they take),\neach {joint, index?, profile} or {study, duration?}. Units: degrees for angular values and\nmm for linear ones (rates per second); the profile should start at the joint's own value.",
            "items": {
              "$ref": "#/$defs/DriveParam"
            },
            "type": [
              "array",
              "null"
            ]
          },
          "duration": {
            "description": "Simulated time, s (> 0, at most 3600).",
            "format": "double",
            "type": "number"
          },
          "end_stops": {
            "anyOf": [
              {
                "$ref": "#/$defs/EndStopsParam"
              },
              {
                "type": "null"
              }
            ],
            "description": "How the joints' motion limits stop the motion (a rigid stop by default, or a compliant\nend-stop with a stiffness and damping): {stiffness?, damping?, limits?: [{joint, index?,\nbound?, stiffness?, damping?}]}."
          },
          "forces": {
            "description": "Force elements: motors, joint springs, springs between two parts and loads. Units: N, N·m,\nmm, degrees, N/mm, N·m/rad (see each).",
            "items": {
              "$ref": "#/$defs/ForceParam"
            },
            "type": [
              "array",
              "null"
            ]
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
          "include_reactions": {
            "description": "Return the force and torque each joint puts on its B side at every sample (default false).",
            "type": [
              "boolean",
              "null"
            ]
          },
          "integrator": {
            "anyOf": [
              {
                "$ref": "#/$defs/IntegratorParam"
              },
              {
                "type": "null"
              }
            ],
            "description": "How the equations are stepped: \"rk4\" (default: fixed steps of `step`) or an adaptive\nDormand–Prince 5(4) with error control, {\"type\": \"adaptive\", \"rel_tol\"?, \"abs_tol\"?,\n\"min_step\"?, \"max_step\"?} (tolerances default 1e-6, steps 1e-9 s to the output interval;\n`step` is then unused)."
          },
          "output_interval": {
            "description": "Time between the samples returned, s (default: duration / 100; at least the step with \"rk4\").",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "output_path": {
            "description": "Also write the whole result, samples included, to this JSON file.",
            "type": [
              "string",
              "null"
            ]
          },
          "require_closure": {
            "description": "Reject joint separation at any accepted step, including between output samples. Defaults to true\nfor drives starting at the assembly pose. Set true for load plots,\neven when the first key repositions a joint.",
            "type": [
              "boolean",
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
          },
          "study": {
            "anyOf": [
              {
                "$ref": "#/$defs/IdOrName"
              },
              {
                "type": "null"
              }
            ],
            "description": "A motion study followed as drives over the simulated duration (as `drives: [{study}]`)."
          },
          "summary_only": {
            "description": "Return the `summary` only, no samples (default false).",
            "type": [
              "boolean",
              "null"
            ]
          },
          "use_joint_dynamics": {
            "description": "Apply the damping of `joint.dynamics` as a damper on each joint value (default false: joint\ndynamics are ignored; friction is not simulated).",
            "type": [
              "boolean",
              "null"
            ]
          }
        },
        "required": [
          "duration"
        ],
        "type": "object"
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
      },
      "SupplyParam": {
        "additionalProperties": false,
        "description": "The supply the axes share.",
        "properties": {
          "accepts_regeneration": {
            "description": "Whether it takes power back that braking axes return and no other axis uses.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "continuous_current": {
            "description": "The current it gives for good, A: compared with the RMS current over the duty period, and\nwhat overloads are counted from.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "peak_current": {
            "description": "The largest current at any instant, A.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "voltage": {
            "description": "Its voltage, V, held at any load. Needed.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          }
        },
        "type": "object"
      },
      "TransmissionParam": {
        "additionalProperties": false,
        "description": "A reduction or a screw between the motor and the joint value.",
        "properties": {
          "efficiency": {
            "description": "Share of the power that gets through, both ways (above 0, at most 1; default 1).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "lead": {
            "description": "How far the joint moves in one motor turn, mm (> 0). For lengths, where it is needed.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "ratio": {
            "description": "Motor turns per turn of the joint (> 0, default 1). For angles.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "reversed": {
            "description": "Whether the motor turns backwards while the joint value grows (default false).",
            "type": [
              "boolean",
              "null"
            ]
          }
        },
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Check a motion run against the motors that shall drive it and the supply they share: the\ncurrent and voltage each instant takes and what there is, where that first falls short, the\nlosses and the energy fed back. The run is that of `motion.simulate` and stays as it is: a\nmotor that can't follow is reported, not simulated. Steady-state brushed DC motors.\nRead-only: the design does not move.",
    "properties": {
      "axes": {
        "description": "The axes, each a joint value and the motor on it (1 to 64).",
        "items": {
          "$ref": "#/$defs/MotorAxisParam"
        },
        "type": "array"
      },
      "duty_period": {
        "description": "How often the run repeats, s (at least its duration, the default): the motors are off and\nat rest for the remainder. RMS currents and average losses are over this time.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "format": {
        "anyOf": [
          {
            "$ref": "#/$defs/ExportFormat"
          },
          {
            "type": "null"
          }
        ],
        "description": "\"json\" or \"csv\" (default: \"csv\" for a path ending in .csv, otherwise \"json\")."
      },
      "include_samples": {
        "description": "Return every instant of the axes and the supply (default false: peaks, sums and intervals\nonly). A file written with `output_path` always holds every instant.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "output_path": {
        "description": "Also write the check to this file (the files an agent may write only): JSON, the whole\nresult with every instant, or CSV, one row per instant and axis (see `format`).",
        "type": [
          "string",
          "null"
        ]
      },
      "simulation": {
        "$ref": "#/$defs/SimulateParams",
        "description": "The run, with the inputs `motion.simulate` takes. Its `output_interval` sets the instants\nchecked. Its `output_path`, `summary_only` and `include_reactions` are not accepted here."
      },
      "supply": {
        "$ref": "#/$defs/SupplyParam",
        "description": "The supply all the axes share."
      }
    },
    "required": [
      "simulation",
      "axes",
      "supply"
    ],
    "title": "MotorCheckParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "DemandSource": {
        "description": "What of the run a motor has to deliver.",
        "oneOf": [
          {
            "const": "drive",
            "description": "What the run's drive on the joint value takes to make it follow.",
            "type": "string"
          },
          {
            "const": "motor",
            "description": "The effort of the run's motors (`forces`) on the joint value.",
            "type": "string"
          }
        ]
      },
      "FirstInfeasible": {
        "description": "The first stretch of the run that can't be driven as asked.",
        "properties": {
          "available": {
            "format": "double",
            "type": "number"
          },
          "axis": {
            "description": "The axis it is on (its place in `axes`); none for the supply.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "end_s": {
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "first_sample": {
            "description": "The first and the last instant in it, as the samples of the run count them (from 0).",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "last_sample": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "limit": {
            "$ref": "#/$defs/MotorLimit"
          },
          "name": {
            "description": "The motor's name, or \"supply\".",
            "type": "string"
          },
          "required": {
            "description": "What it takes there, and the limit: V for a voltage, A for a current, W for a regeneration.",
            "format": "double",
            "type": "number"
          },
          "start_s": {
            "description": "Where it starts and ends, s of the run; between two instants, where the straight line\nbetween them passes the limit.",
            "format": "double",
            "type": "number"
          },
          "worst_s": {
            "description": "The instant furthest past the limit.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "name",
          "limit",
          "start_s",
          "end_s",
          "first_sample",
          "last_sample",
          "worst_s",
          "required",
          "available"
        ],
        "type": "object"
      },
      "LimitInterval": {
        "description": "A stretch of the run past a limit.",
        "properties": {
          "available": {
            "format": "double",
            "type": "number"
          },
          "end_s": {
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "first_sample": {
            "description": "The first and the last instant in it, as the samples of the run count them (from 0).",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "last_sample": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "limit": {
            "$ref": "#/$defs/MotorLimit"
          },
          "required": {
            "description": "What it takes there, and the limit: V for a voltage, A for a current, W for a regeneration.",
            "format": "double",
            "type": "number"
          },
          "start_s": {
            "description": "Where it starts and ends, s of the run; between two instants, where the straight line\nbetween them passes the limit.",
            "format": "double",
            "type": "number"
          },
          "worst_s": {
            "description": "The instant furthest past the limit.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "limit",
          "start_s",
          "end_s",
          "first_sample",
          "last_sample",
          "worst_s",
          "required",
          "available"
        ],
        "type": "object"
      },
      "MotorAxisResult": {
        "description": "An axis of the check.",
        "properties": {
          "angle": {
            "description": "Whether the joint value is an angle (N·m, deg/s) or a length (N, mm/s).",
            "type": "boolean"
          },
          "energy": {
            "$ref": "#/$defs/MotorEnergy"
          },
          "feasible": {
            "description": "Whether voltage and peak current suffice at every instant.",
            "type": "boolean"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "heat": {
            "$ref": "#/$defs/MotorHeat"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "infeasible": {
            "description": "The stretches past the voltage or the peak current, by time.",
            "items": {
              "$ref": "#/$defs/LimitInterval"
            },
            "type": "array"
          },
          "joint": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "joint_name": {
            "type": "string"
          },
          "name": {
            "description": "The motor's name.",
            "type": "string"
          },
          "overloads": {
            "description": "The stretches past the continuous current, by time.",
            "items": {
              "$ref": "#/$defs/LimitInterval"
            },
            "type": "array"
          },
          "peak_current_a": {
            "$ref": "#/$defs/Peak"
          },
          "peak_mechanical_power_w": {
            "$ref": "#/$defs/Peak"
          },
          "peak_speed_rad_s": {
            "$ref": "#/$defs/Peak"
          },
          "peak_torque_nm": {
            "$ref": "#/$defs/Peak"
          },
          "peak_voltage_v": {
            "$ref": "#/$defs/Peak"
          },
          "rms_current_a": {
            "format": "double",
            "type": "number"
          },
          "rms_torque_nm": {
            "description": "Root mean squares over the duty period.",
            "format": "double",
            "type": "number"
          },
          "samples": {
            "items": {
              "$ref": "#/$defs/MotorSample"
            },
            "type": "array"
          },
          "shaft": {
            "$ref": "#/$defs/MotorShaft"
          },
          "source": {
            "$ref": "#/$defs/DemandSource"
          },
          "within_continuous": {
            "description": "Whether the RMS current over the duty period is within the continuous one; none when that isn't given.",
            "type": [
              "boolean",
              "null"
            ]
          }
        },
        "required": [
          "name",
          "joint",
          "joint_name",
          "index",
          "angle",
          "source",
          "shaft",
          "feasible",
          "peak_torque_nm",
          "peak_speed_rad_s",
          "peak_current_a",
          "peak_voltage_v",
          "peak_mechanical_power_w",
          "rms_torque_nm",
          "rms_current_a",
          "energy",
          "heat",
          "infeasible",
          "overloads"
        ],
        "type": "object"
      },
      "MotorEnergy": {
        "description": "The energies of an axis over one run, J.",
        "properties": {
          "braking_work_j": {
            "format": "double",
            "type": "number"
          },
          "converter_loss_j": {
            "description": "Heat of the converter.",
            "format": "double",
            "type": "number"
          },
          "copper_loss_j": {
            "description": "Heat of the winding.",
            "format": "double",
            "type": "number"
          },
          "drawn_j": {
            "description": "Taken from the supply, and fed back to it, after the converter.",
            "format": "double",
            "type": "number"
          },
          "driving_work_j": {
            "description": "The work the motor does while it drives, and what it takes up while it brakes.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "joint_work_j": {
            "description": "The work the run puts in along the joint value, in all.",
            "format": "double",
            "type": "number"
          },
          "returned_j": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "joint_work_j",
          "driving_work_j",
          "braking_work_j",
          "copper_loss_j",
          "converter_loss_j",
          "drawn_j",
          "returned_j"
        ],
        "type": "object"
      },
      "MotorHeat": {
        "description": "A motor's heat for a thermal analysis: a loss in W over time (`samples[].copper_loss_w`), of\nthe winding alone, that repeats every `duty_period_s`.",
        "properties": {
          "average_loss_w": {
            "format": "double",
            "type": "number"
          },
          "duty_period_s": {
            "format": "double",
            "type": "number"
          },
          "energy_j": {
            "description": "Heat of one period, J.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "motor": {
            "type": "string"
          },
          "occurrence": {
            "description": "The part that is the motor, when given.",
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "peak_loss_w": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "motor",
          "duty_period_s",
          "average_loss_w",
          "peak_loss_w",
          "energy_j"
        ],
        "type": "object"
      },
      "MotorLimit": {
        "description": "A limit a stretch of the run is past.",
        "oneOf": [
          {
            "const": "voltage",
            "description": "The voltage the converter can give the motor.",
            "type": "string"
          },
          {
            "const": "peak_current",
            "description": "The peak current of the motor or the supply.",
            "type": "string"
          },
          {
            "const": "continuous_current",
            "description": "The continuous current of the motor or the supply: an overload, allowed for a while.",
            "type": "string"
          },
          {
            "const": "regeneration",
            "description": "Power comes back and the supply doesn't take it.",
            "type": "string"
          }
        ]
      },
      "MotorSample": {
        "description": "A motor at one instant of the run, at its own shaft unless said otherwise.",
        "properties": {
          "available_current_a": {
            "description": "null as for the torque.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "available_torque_nm": {
            "description": "What the voltage and the peak current allow at this speed, in the direction asked for.\nnull: no current in that direction, not even 0, keeps both.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "converter_loss_w": {
            "description": "The converter's heat.",
            "format": "double",
            "type": "number"
          },
          "copper_loss_w": {
            "description": "The winding's heat, R·I².",
            "format": "double",
            "type": "number"
          },
          "current_a": {
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "joint_effort": {
            "description": "What the joint value asks for: N·m for an angle, N for a length.",
            "format": "double",
            "type": "number"
          },
          "joint_velocity": {
            "description": "Its rate: deg/s or mm/s.",
            "format": "double",
            "type": "number"
          },
          "mechanical_power_w": {
            "description": "Torque times speed; negative while the mechanism drives the motor.",
            "format": "double",
            "type": "number"
          },
          "speed_rad_s": {
            "format": "double",
            "type": "number"
          },
          "supply_power_w": {
            "description": "What the axis takes from the supply; negative while it feeds back.",
            "format": "double",
            "type": "number"
          },
          "time": {
            "format": "double",
            "type": "number"
          },
          "torque_nm": {
            "format": "double",
            "type": "number"
          },
          "voltage_v": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "time",
          "joint_effort",
          "joint_velocity",
          "speed_rad_s",
          "torque_nm",
          "available_torque_nm",
          "current_a",
          "available_current_a",
          "voltage_v",
          "mechanical_power_w",
          "copper_loss_w",
          "converter_loss_w",
          "supply_power_w"
        ],
        "type": "object"
      },
      "MotorShaft": {
        "description": "Where the joint's and the motor's numbers part: what the check was made with.",
        "properties": {
          "added_rotor_inertia_kg_mm2": {
            "description": "The rotor inertia whose torque was added, kg·mm² (0: none given, or the run includes it).",
            "format": "double",
            "type": "number"
          },
          "available_voltage_v": {
            "description": "The largest voltage the converter gives the motor, V.",
            "format": "double",
            "type": "number"
          },
          "converter_efficiency": {
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "ratio": {
            "description": "Motor radians per joint radian, or per mm for a length; negative when it turns backwards.",
            "format": "double",
            "type": "number"
          },
          "transmission_efficiency": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "ratio",
          "transmission_efficiency",
          "converter_efficiency",
          "available_voltage_v",
          "added_rotor_inertia_kg_mm2"
        ],
        "type": "object"
      },
      "Peak": {
        "description": "The largest size a number reaches (kept with its sign), and when it first does.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "time_s": {
            "format": "double",
            "type": "number"
          },
          "value": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "value",
          "time_s"
        ],
        "type": "object"
      },
      "SupplyResult": {
        "description": "The supply of the check.",
        "properties": {
          "drawn_j": {
            "description": "Energy given, taken back, and fed back that it doesn't take, J per run.",
            "format": "double",
            "type": "number"
          },
          "feasible": {
            "description": "Whether the peak current is enough at every instant.",
            "type": "boolean"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "infeasible": {
            "items": {
              "$ref": "#/$defs/LimitInterval"
            },
            "type": "array"
          },
          "overloads": {
            "description": "The stretches past the continuous current, and those where it doesn't take power back.",
            "items": {
              "$ref": "#/$defs/LimitInterval"
            },
            "type": "array"
          },
          "peak_current_a": {
            "$ref": "#/$defs/Peak"
          },
          "peak_power_w": {
            "$ref": "#/$defs/Peak"
          },
          "regeneration": {
            "items": {
              "$ref": "#/$defs/LimitInterval"
            },
            "type": "array"
          },
          "rejected_j": {
            "format": "double",
            "type": "number"
          },
          "returned_j": {
            "format": "double",
            "type": "number"
          },
          "rms_current_a": {
            "format": "double",
            "type": "number"
          },
          "samples": {
            "items": {
              "$ref": "#/$defs/SupplySample"
            },
            "type": "array"
          },
          "shared_j": {
            "description": "Energy one axis fed back and another used at the same time, J per run.",
            "format": "double",
            "type": "number"
          },
          "voltage_v": {
            "format": "double",
            "type": "number"
          },
          "within_continuous": {
            "type": [
              "boolean",
              "null"
            ]
          }
        },
        "required": [
          "voltage_v",
          "feasible",
          "peak_current_a",
          "rms_current_a",
          "peak_power_w",
          "drawn_j",
          "returned_j",
          "rejected_j",
          "shared_j",
          "infeasible",
          "overloads",
          "regeneration"
        ],
        "type": "object"
      },
      "SupplySample": {
        "description": "The supply at one instant.",
        "properties": {
          "current_a": {
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "power_w": {
            "description": "The sum over the axes; what one feeds back another uses first.",
            "format": "double",
            "type": "number"
          },
          "rejected_w": {
            "description": "What comes back and the supply doesn't take.",
            "format": "double",
            "type": "number"
          },
          "time": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "time",
          "power_w",
          "current_a",
          "rejected_w"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `motion.motor_check` returns.",
    "properties": {
      "assumptions": {
        "description": "What was taken as ideal or left out because it wasn't given.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "axes": {
        "items": {
          "$ref": "#/$defs/MotorAxisResult"
        },
        "type": "array"
      },
      "duration_s": {
        "description": "The run's length, how often it repeats, and its number of instants.",
        "format": "double",
        "type": "number"
      },
      "duty_period_s": {
        "format": "double",
        "type": "number"
      },
      "feasible": {
        "description": "Whether every motor and the supply can follow the run: voltage and peak currents.",
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "first_infeasible": {
        "anyOf": [
          {
            "$ref": "#/$defs/FirstInfeasible"
          },
          {
            "type": "null"
          }
        ],
        "description": "The first stretch that can't be driven as asked."
      },
      "instants": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "output_path": {
        "description": "The file the check was written to.",
        "type": [
          "string",
          "null"
        ]
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "supply": {
        "$ref": "#/$defs/SupplyResult"
      },
      "unchecked": {
        "description": "The checks that could not be made, and the input each needs.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "within_continuous": {
        "description": "Whether they can keep repeating it: the RMS currents against the continuous ones; none\nwhen no continuous current is given.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "required": [
      "feasible",
      "duration_s",
      "duty_period_s",
      "instants",
      "axes",
      "supply"
    ],
    "title": "MotorCheckResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
