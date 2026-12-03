{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "assembly.stability — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-assembly.stability.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/assembly.stability.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "ContactParam": {
        "additionalProperties": false,
        "description": "One place the assembly touches the ground.",
        "properties": {
          "occurrence": {
            "anyOf": [
              {
                "$ref": "#/$defs/IdOrName"
              },
              {
                "type": "null"
              }
            ],
            "description": "The occurrence the contact belongs to: its `point` moves with it."
          },
          "point": {
            "description": "The contact point, mm: in the occurrence's own frame with `occurrence`, world without.",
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
          "point"
        ],
        "type": "object"
      },
      "IdOrName": {
        "description": "A feature's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      },
      "PayloadParam": {
        "additionalProperties": false,
        "description": "A payload mass at a point.",
        "properties": {
          "mass_kg": {
            "description": "Mass in kg (> 0).",
            "format": "double",
            "type": "number"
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
            "description": "The occurrence the payload sits on: its `point` moves with it."
          },
          "point": {
            "default": null,
            "description": "Where the payload sits, mm: in the occurrence's own frame with `occurrence`, world\nwithout.",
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
          "mass_kg"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `assembly.stability` takes.",
    "properties": {
      "contacts": {
        "description": "Where the assembly touches the ground, 2 to 16 contacts: {occurrence: id|name, point:\n[x,y,z]} (a point of that occurrence's own frame, moving with it) or {point: [x,y,z]}\n(world, mm). A wheel's contact is its own frame's [0, 0, −r].",
        "items": {
          "$ref": "#/$defs/ContactParam"
        },
        "type": "array"
      },
      "payload": {
        "anyOf": [
          {
            "$ref": "#/$defs/PayloadParam"
          },
          {
            "type": "null"
          }
        ],
        "description": "A payload mass that joins the answer: {mass_kg, occurrence?, point} (the point in that\noccurrence's own frame when `occurrence` is given, else world, mm)."
      },
      "samples": {
        "default": null,
        "description": "Samples along the study (3…1000, default the study's steps + 1).",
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
        "description": "A motion study: the margin at every sample of it (default: the pose now)."
      }
    },
    "required": [
      "contacts"
    ],
    "title": "StabilityParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "StabilitySample": {
        "description": "The margin at one sample of a study.",
        "properties": {
          "com": {
            "description": "The centre of mass at the step, world mm.",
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
          "margin_mm": {
            "description": "The margin at the step, mm.",
            "format": "double",
            "type": "number"
          },
          "stable": {
            "description": "The centre of mass is inside the polygon at the step.",
            "type": "boolean"
          },
          "step": {
            "description": "The study step.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "step",
          "com",
          "margin_mm",
          "stable"
        ],
        "type": "object"
      },
      "TipInfo": {
        "description": "The tilt about an edge that tips the assembly.",
        "properties": {
          "about": {
            "description": "The edge it tips about, ground mm.",
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "angle_deg": {
            "description": "The tilt from vertical that puts the centre of mass over the edge, degrees.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          }
        },
        "required": [
          "about",
          "angle_deg"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `assembly.stability` returns.",
    "properties": {
      "com": {
        "description": "Its centre of mass, payload included, world mm.",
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
      "margin_mm": {
        "description": "The shortest distance from the centre of mass to an edge of the polygon, mm: negative\nwhen it lies outside.",
        "format": "double",
        "type": "number"
      },
      "mass_kg": {
        "description": "The assembly's mass, payload included, kg.",
        "format": "double",
        "type": "number"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "polygon": {
        "description": "The support polygon: the contacts' convex hull, counter-clockwise, ground mm.",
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
      "samples": {
        "description": "With a study: the margin at every sample.",
        "items": {
          "$ref": "#/$defs/StabilitySample"
        },
        "type": "array"
      },
      "stable": {
        "description": "The centre of mass lies inside the polygon.",
        "type": "boolean"
      },
      "tip": {
        "anyOf": [
          {
            "$ref": "#/$defs/TipInfo"
          },
          {
            "type": "null"
          }
        ],
        "description": "The tilt about the nearest edge that tips the assembly. Omitted when it is already\noutside, or its centre of mass is not above the contacts."
      },
      "warnings": {
        "description": "Approximations made (two contacts standing on a line, contacts not level).",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "mass_kg",
      "com",
      "polygon",
      "margin_mm",
      "stable"
    ],
    "title": "StabilityResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
