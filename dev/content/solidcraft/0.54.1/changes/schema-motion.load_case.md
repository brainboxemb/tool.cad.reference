{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "motion.load_case — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-motion.load_case.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/motion.load_case.md)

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
      "BoltGroupParam": {
        "additionalProperties": false,
        "description": "A group of bolts at an interface. The interface wrench is distributed over the bolts as over a\nrigid group of fasteners clamping two rigid plates: the plates stay rigid and plane, each bolt\nhas the same stiffness and no preload or prying is modelled. Axial: N/n plus bending, the\nmoment about the group's centroid shared as `M·y/Σy²` (the 2 × 2 form with the product term\nwhen the group is not symmetric). Shear: in-plane force/n plus torsion, `T·r/Σr²` along the\nperpendicular of each bolt's radius.",
        "properties": {
          "interface": {
            "$ref": "#/$defs/IdOrName",
            "description": "The interface: a joint (id or name) that is one of the interfaces of the result (a rigid cut\nor a moving joint). The bolts are in the plane through the joint's frame, normal to its z."
          },
          "name": {
            "description": "A name for the group in the result (default \"bolts N\").",
            "type": [
              "string",
              "null"
            ]
          },
          "occurrences": {
            "description": "Bolt parts seated at the interface (occurrence ids or names): the origin of each part's\nframe at the start is its position. A bolt farther than `seat_tolerance` from the interface\nplane is used all the same, with a warning.",
            "items": {
              "$ref": "#/$defs/IdOrName"
            },
            "type": [
              "array",
              "null"
            ]
          },
          "positions": {
            "description": "Bolt positions, world mm at the start of the run; each is projected onto the interface plane.",
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": [
              "array",
              "null"
            ]
          },
          "seat_tolerance": {
            "description": "How far from the interface plane a seated bolt's origin may be, mm (default 1).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          }
        },
        "required": [
          "interface"
        ],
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "The loads one part carries during a simulated motion: every interface wrench (moving joints,\nforces cut across rigid joints, springs and loads applied to the part), the weight and the\ninertial loads, the worst instants and the envelope of each, and optionally how the wrench of\nan interface splits over a group of bolts. Read-only: the design does not move.",
    "properties": {
      "bolts": {
        "description": "Bolt groups: how the wrench of an interface splits over bolts (see `BoltGroupParam`).",
        "items": {
          "$ref": "#/$defs/BoltGroupParam"
        },
        "type": [
          "array",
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
        "description": "Return the wrench of every interface at every output instant (default false: the peaks and\nthe envelope only). A file written with `output_path` always holds every instant.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "occurrence": {
        "$ref": "#/$defs/IdOrName",
        "description": "The part (occurrence id or name) whose loads are wanted. It must be in a moving rigid group."
      },
      "output_path": {
        "description": "Also write the load case to this file (the files an agent may write only): JSON, the whole\nresult with every instant, or CSV, one row per instant and interface (see `format`).",
        "type": [
          "string",
          "null"
        ]
      },
      "rigid_joints": {
        "description": "The rigid joints to cut (ids or names, as `joint.list` gives them; a rigid group's joints\nare named after the group). Each must touch the part: another is refused, and a repeat is\ncut once. Default: every rigid joint that ties the part to a neighbour in its rigid group.\nAn empty list cuts none. Each cut gives the wrench the far side of the joint puts on the\npart, found by Newton-Euler equilibrium of the far side alone; a joint on a closed loop of\nrigid joints is statically indeterminate and is left out with a warning. A part tied to its\ngroup by nesting rather than a joint has that interface unreported: `balance.complete` is\nfalse, with a warning.",
        "items": {
          "$ref": "#/$defs/IdOrName"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "simulation": {
        "$ref": "#/$defs/SimulateParams",
        "description": "The run, with the inputs `motion.simulate` takes ({duration, step?, output_interval?,\ngravity?, integrator?, drives?, study?, forces?, use_joint_dynamics?, end_stops?,\ndampers?}). Its `output_path`, `summary_only` and `include_reactions` are not accepted here."
      }
    },
    "required": [
      "occurrence",
      "simulation"
    ],
    "title": "LoadCaseParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Balance": {
        "description": "How well the part's loads balance.",
        "properties": {
          "complete": {
            "description": "Whether every interface of the part is in the result (no rigid cut left out), so that the\nweight, the inertial loads and the interface wrenches should sum to zero.",
            "type": "boolean"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "max_force_residual": {
            "description": "Largest size of that sum over the run: a force (N) and a moment about the centre of mass\n(N·m). Near zero when `complete`; otherwise what the left-out interfaces carry.",
            "format": "double",
            "type": "number"
          },
          "max_moment_residual": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "complete",
          "max_force_residual",
          "max_moment_residual"
        ],
        "type": "object"
      },
      "BoltGroupResult": {
        "description": "A bolt group's result.",
        "properties": {
          "bending_carried": {
            "description": "False when the bolts cannot carry some bending (a line of bolts, or one bolt) at some instant.",
            "type": "boolean"
          },
          "bolts": {
            "items": {
              "$ref": "#/$defs/BoltLoad"
            },
            "type": "array"
          },
          "centroid": {
            "description": "The group's centroid in the part's coordinates, mm.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "interface": {
            "description": "The interface's name.",
            "type": "string"
          },
          "name": {
            "type": "string"
          },
          "torsion_carried": {
            "description": "False when the bolts cannot carry some torsion (one bolt) at some instant.",
            "type": "boolean"
          }
        },
        "required": [
          "name",
          "interface",
          "centroid",
          "bending_carried",
          "torsion_carried",
          "bolts"
        ],
        "type": "object"
      },
      "BoltLoad": {
        "description": "One bolt of a group.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "in_plane": {
            "description": "The bolt in the interface frame's x and y, mm, from the interface's origin.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "max_axial": {
            "format": "double",
            "type": "number"
          },
          "max_shear": {
            "description": "Largest shear force magnitude, N, and when.",
            "format": "double",
            "type": "number"
          },
          "min_axial": {
            "description": "Smallest and largest axial force over the run, N, and when.",
            "format": "double",
            "type": "number"
          },
          "position": {
            "description": "The bolt in the part's coordinates, mm (on the interface plane).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "samples": {
            "description": "Every output instant (with `include_samples`, and in files).",
            "items": {
              "$ref": "#/$defs/BoltSample"
            },
            "type": "array"
          },
          "time_of_max_axial": {
            "format": "double",
            "type": "number"
          },
          "time_of_max_shear": {
            "format": "double",
            "type": "number"
          },
          "time_of_min_axial": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "index",
          "position",
          "in_plane",
          "min_axial",
          "time_of_min_axial",
          "max_axial",
          "time_of_max_axial",
          "max_shear",
          "time_of_max_shear"
        ],
        "type": "object"
      },
      "BoltSample": {
        "description": "What one bolt carries at one instant.",
        "properties": {
          "axial": {
            "description": "N along the interface's z: the force the bolt puts on the part, positive along z.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "shear": {
            "description": "N along the interface's x and y.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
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
          "axial",
          "shear"
        ],
        "type": "object"
      },
      "ComponentRange": {
        "description": "The smallest and the largest value of one component over the run.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "max": {
            "format": "double",
            "type": "number"
          },
          "min": {
            "format": "double",
            "type": "number"
          },
          "time_of_max": {
            "format": "double",
            "type": "number"
          },
          "time_of_min": {
            "description": "s.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "min",
          "max",
          "time_of_min",
          "time_of_max"
        ],
        "type": "object"
      },
      "Envelope": {
        "description": "The min/max envelope of the six components of an interface wrench (N and N·m).",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "fx": {
            "$ref": "#/$defs/ComponentRange"
          },
          "fy": {
            "$ref": "#/$defs/ComponentRange"
          },
          "fz": {
            "$ref": "#/$defs/ComponentRange"
          },
          "mx": {
            "$ref": "#/$defs/ComponentRange"
          },
          "my": {
            "$ref": "#/$defs/ComponentRange"
          },
          "mz": {
            "$ref": "#/$defs/ComponentRange"
          }
        },
        "required": [
          "fx",
          "fy",
          "fz",
          "mx",
          "my",
          "mz"
        ],
        "type": "object"
      },
      "FaceRef": {
        "description": "A face that carries an interface, as a joint origin names it (a persistent face name).",
        "properties": {
          "face": {
            "description": "The face's persistent name.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "occurrence": {
            "description": "The occurrence the face belongs to.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "role": {
            "description": "What the joint origin uses it for: \"face\" (the face itself), \"end\" (the face across the\nrim of a hole), \"edge_face\" (the face an edge origin lies on).",
            "type": "string"
          },
          "side": {
            "description": "\"near\" (the joint origin on the part's side of the interface) or \"far\" (the neighbour's).",
            "type": "string"
          }
        },
        "required": [
          "side",
          "occurrence",
          "face",
          "role"
        ],
        "type": "object"
      },
      "InertialLoads": {
        "description": "The weight and the inertial loads over the run.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "max_acceleration": {
            "description": "Largest acceleration of the centre of mass, mm/s², and when.",
            "format": "double",
            "type": "number"
          },
          "max_angular_acceleration": {
            "description": "Largest angular acceleration, rad/s², and when.",
            "format": "double",
            "type": "number"
          },
          "max_angular_velocity": {
            "description": "Largest angular velocity, rad/s, and when.",
            "format": "double",
            "type": "number"
          },
          "max_inertial_force": {
            "description": "Largest inertial force, N, and when.",
            "format": "double",
            "type": "number"
          },
          "samples": {
            "description": "Every output instant (with `include_samples`, and in files).",
            "items": {
              "$ref": "#/$defs/InertialSample"
            },
            "type": "array"
          },
          "time_of_max_acceleration": {
            "format": "double",
            "type": "number"
          },
          "time_of_max_angular_acceleration": {
            "format": "double",
            "type": "number"
          },
          "time_of_max_angular_velocity": {
            "format": "double",
            "type": "number"
          },
          "time_of_max_inertial_force": {
            "format": "double",
            "type": "number"
          },
          "weight_n": {
            "description": "The weight's size, N.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "weight_n",
          "max_acceleration",
          "time_of_max_acceleration",
          "max_angular_velocity",
          "time_of_max_angular_velocity",
          "max_angular_acceleration",
          "time_of_max_angular_acceleration",
          "max_inertial_force",
          "time_of_max_inertial_force"
        ],
        "type": "object"
      },
      "InertialSample": {
        "description": "The weight and the inertial loads of the part at one instant (d'Alembert: the loads that make\nthe interface wrenches balance).",
        "properties": {
          "acceleration": {
            "description": "Acceleration of the part's centre of mass, mm/s², in the part's axes (the frame's linear\nacceleration).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "angular_acceleration": {
            "description": "rad/s² (the frame's angular acceleration).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "angular_velocity": {
            "description": "rad/s.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "gravity": {
            "description": "Gravity, mm/s², in the part's axes.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "inertial_force": {
            "description": "−m·a, N.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "inertial_moment": {
            "description": "−(I·α + ω×(I·ω)), N·m about the centre of mass.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "time": {
            "description": "s.",
            "format": "double",
            "type": "number"
          },
          "weight": {
            "description": "m·g, N.",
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
          "time",
          "gravity",
          "acceleration",
          "angular_velocity",
          "angular_acceleration",
          "weight",
          "inertial_force",
          "inertial_moment"
        ],
        "type": "object"
      },
      "Interface": {
        "description": "One interface of the part and what it carries.",
        "properties": {
          "envelope": {
            "$ref": "#/$defs/Envelope"
          },
          "faces": {
            "description": "The faces that carry the interface, where the joint origins name them.",
            "items": {
              "$ref": "#/$defs/FaceRef"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "frame": {
            "$ref": "#/$defs/InterfaceFrame",
            "description": "The interface's frame; the wrench is referred to its origin. For an applied load the\norigin is the load's point at the start and the axes are the part's."
          },
          "joint": {
            "description": "The joint's id (not for an applied load).",
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "joint_kind": {
            "description": "The joint's kind (\"rigid\", \"revolute\", ...).",
            "type": [
              "string",
              "null"
            ]
          },
          "kind": {
            "$ref": "#/$defs/InterfaceKind"
          },
          "name": {
            "description": "A name for the interface: the joint's, or \"spring 0\" / \"load 1\" (the index in `forces`).",
            "type": "string"
          },
          "other_occurrence": {
            "description": "The occurrence on the other side of the joint.",
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "peaks": {
            "$ref": "#/$defs/InterfacePeaks"
          },
          "samples": {
            "description": "The wrench at every output instant (with `include_samples`, and in files).",
            "items": {
              "$ref": "#/$defs/WrenchSample"
            },
            "type": "array"
          }
        },
        "required": [
          "name",
          "kind",
          "frame",
          "peaks",
          "envelope"
        ],
        "type": "object"
      },
      "InterfaceFrame": {
        "description": "An interface's frame in the part's coordinates: where the wrench is referred to and its axes\n(z is the joint's axis, the normal of the interface).",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "origin": {
            "description": "mm.",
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
          "origin",
          "x",
          "y",
          "z"
        ],
        "type": "object"
      },
      "InterfaceKind": {
        "description": "What an interface is.",
        "oneOf": [
          {
            "const": "moving_joint",
            "description": "A joint between the part's rigid group and another body (or the ground) that is solved:\nthe constraint wrench plus what motors, joint springs and drives apply across it.",
            "type": "string"
          },
          {
            "const": "rigid_cut",
            "description": "A rigid joint inside the part's rigid group, cut: the wrench of the far side on the part.",
            "type": "string"
          },
          {
            "const": "applied_load",
            "description": "A spring or a load applied to the part by the run's `forces`.",
            "type": "string"
          }
        ]
      },
      "InterfacePeaks": {
        "description": "The worst instants of an interface.",
        "properties": {
          "combined": {
            "$ref": "#/$defs/Peak",
            "description": "Largest of force and moment taken together (each over its own peak)."
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "max_force": {
            "$ref": "#/$defs/Peak",
            "description": "Largest force magnitude."
          },
          "max_moment": {
            "$ref": "#/$defs/Peak",
            "description": "Largest moment magnitude."
          }
        },
        "required": [
          "max_force",
          "max_moment",
          "combined"
        ],
        "type": "object"
      },
      "Peak": {
        "description": "One instant that is worst by some measure.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "force": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "moment": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "score": {
            "description": "The measure at this instant: the force's size (N), the moment's size (N·m), or for the\ncombined peak `|F|/max|F| + |M|/max|M|` over the run (0 to 2).",
            "format": "double",
            "type": "number"
          },
          "time": {
            "description": "s.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "time",
          "score",
          "force",
          "moment"
        ],
        "type": "object"
      },
      "WrenchSample": {
        "description": "A force (N) and a moment (N·m) at one instant.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "force": {
            "description": "N, in the part's axes.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "moment": {
            "description": "N·m about the interface's point, in the part's axes.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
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
          "force",
          "moment"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `motion.load_case` returns.",
    "properties": {
      "balance": {
        "$ref": "#/$defs/Balance"
      },
      "bolt_groups": {
        "items": {
          "$ref": "#/$defs/BoltGroupResult"
        },
        "type": "array"
      },
      "center_of_mass": {
        "description": "Centre of mass, mm, in the part's coordinates.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "gravity": {
        "description": "Gravity of the run, mm/s², world.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "group": {
        "description": "Its rigid group, as `assembly.mass_properties` numbers them.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "inertia_kg_mm2": {
        "description": "Inertia tensor about the centre of mass in the part's axes, kg·mm².",
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "inertial": {
        "$ref": "#/$defs/InertialLoads"
      },
      "instants": {
        "description": "The number of output instants.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "interfaces": {
        "items": {
          "$ref": "#/$defs/Interface"
        },
        "type": "array"
      },
      "mass_kg": {
        "format": "double",
        "type": "number"
      },
      "max_constraint_error": {
        "description": "Largest residual of the joint equations at the output instants (mm, rad or unitless).",
        "format": "double",
        "type": "number"
      },
      "name": {
        "type": "string"
      },
      "occurrence": {
        "description": "The part.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "output_path": {
        "description": "The file the load case was written to.",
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
      "occurrence",
      "name",
      "group",
      "mass_kg",
      "center_of_mass",
      "inertia_kg_mm2",
      "gravity",
      "instants",
      "interfaces",
      "inertial",
      "balance",
      "steps",
      "max_constraint_error"
    ],
    "title": "LoadCaseResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
