{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "motion.simulate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-motion.simulate.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/motion.simulate.md)

[Current command](../commands/motion.simulate.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/DamperModelParam ` | See value pair 1 | See value pair 1 |
| ` /$defs/DamperParam ` | See value pair 2 | See value pair 2 |
| ` /$defs/EndStopOverride ` | See value pair 3 | See value pair 3 |
| ` /$defs/EndStopsParam ` | See value pair 4 | See value pair 4 |
| ` /$defs/LimitBound ` | See value pair 5 | See value pair 5 |
| ` /$defs/ReturnSpringParam ` | See value pair 6 | See value pair 6 |
| ` /properties/dampers ` | See value pair 7 | See value pair 7 |
| ` /properties/end_stops ` | See value pair 8 | See value pair 8 |

#### Value pair 1: ` /$defs/DamperModelParam `

**0.53.0**

Not present.

**0.54.1**

```json
{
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
}
```

#### Value pair 2: ` /$defs/DamperParam `

**0.53.0**

Not present.

**0.54.1**

```json
{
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
}
```

#### Value pair 3: ` /$defs/EndStopOverride `

**0.53.0**

Not present.

**0.54.1**

```json
{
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
}
```

#### Value pair 4: ` /$defs/EndStopsParam `

**0.53.0**

Not present.

**0.54.1**

```json
{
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
}
```

#### Value pair 5: ` /$defs/LimitBound `

**0.53.0**

Not present.

**0.54.1**

```json
{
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
}
```

#### Value pair 6: ` /$defs/ReturnSpringParam `

**0.53.0**

Not present.

**0.54.1**

```json
{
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
}
```

#### Value pair 7: ` /properties/dampers `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "End-of-stroke dampers at joint limits, each {joint, index?, bound, stroke, model?, c?, table?,\nreturn_spring?, max_energy_per_impact_j?, max_energy_per_hour_j?}; the run reports every\nimpact and warns when one exceeds a damper's energy capacity.",
  "items": {
    "$ref": "#/$defs/DamperParam"
  },
  "type": [
    "array",
    "null"
  ]
}
```

#### Value pair 8: ` /properties/end_stops `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/EndStopsParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "How the joints' motion limits stop the motion (a rigid stop by default, or a compliant\nend-stop with a stiffness and damping): {stiffness?, damping?, limits?: [{joint, index?,\nbound?, stiffness?, damping?}]}."
}
```

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/ImpactElement ` | See value pair 1 | See value pair 1 |
| ` /$defs/ImpactReport ` | See value pair 2 | See value pair 2 |
| ` /$defs/LimitBound ` | See value pair 3 | See value pair 3 |
| ` /properties/impacts ` | **Not present** | ` {"description": "Every impact on a joint limit's end-stop or on a damper, by time (when there are any; at most\nthe first 1000 are listed, with a warning).", "items": {"$ref": "#/$defs/ImpactReport"}, "type": "array"} ` |

#### Value pair 1: ` /$defs/ImpactElement `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "What took the impact.",
  "oneOf": [
    {
      "const": "end_stop",
      "description": "The rigid stop at a joint limit (a hard stop with no bounce).",
      "type": "string"
    },
    {
      "const": "compliant_stop",
      "description": "A compliant end-stop at a joint limit.",
      "type": "string"
    },
    {
      "const": "damper",
      "description": "A damper.",
      "type": "string"
    }
  ]
}
```

#### Value pair 2: ` /$defs/ImpactReport `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "One impact of a joint value on an end-stop or a damper.",
  "properties": {
    "absorbed_energy_j": {
      "description": "The energy the impact took out of the motion, J: the kinetic energy a rigid stop took\nfrom what it stopped, or what the damping dissipated during the contact (a damper's\nreturn spring gives its part back).",
      "format": "double",
      "type": "number"
    },
    "arrival_speed": {
      "description": "The speed of the value toward the stop on arrival: degrees/s on an angle, mm/s on a length.",
      "format": "double",
      "type": "number"
    },
    "bottomed_out": {
      "description": "Whether the damper was compressed to the end of its stroke (dampers only).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "bound": {
      "$ref": "#/$defs/LimitBound",
      "description": "Which limit: \"min\" or \"max\"."
    },
    "element": {
      "$ref": "#/$defs/ImpactElement",
      "description": "What took the impact."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "impulse": {
      "description": "The impulse of a rigid end-stop, N·s or N·m·s.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "index": {
      "description": "Which of its values.",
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
    "peak_force": {
      "description": "The greatest force (N) or torque (N·m) a damper or compliant stop put on the value, at the\ninstants the run stepped through; left out for a rigid end-stop (its force is an impulse).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "stroke_used": {
      "description": "A damper's deepest compression, or a compliant stop's penetration: mm or degrees.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "time": {
      "description": "When the value reached it, s.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "time",
    "joint",
    "index",
    "bound",
    "element",
    "arrival_speed",
    "absorbed_energy_j"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/LimitBound `

**0.53.0**

Not present.

**0.54.1**

```json
{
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
