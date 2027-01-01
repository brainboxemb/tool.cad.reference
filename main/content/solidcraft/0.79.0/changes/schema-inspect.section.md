{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.section — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-inspect.section.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.section.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/SectionBoxParams ` | See value pair 1 | See value pair 1 |
| ` /$defs/StringList ` | **Not present** | ` {"anyOf": [{"type": "string"}, {"items": {"type": "string"}, "maxItems": 10000, "type": "array"}], "description": "A name, or a list of names."} ` |
| ` /properties/box ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/SectionBoxParams"}, {"type": "null"}], "description": "Cut to a box: hide everything outside it. It is made of three slices, one square to each\nworld axis, so it uses all 6 planes and stands alone."} ` |

#### Value pair 1: ` /$defs/SectionBoxParams `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "additionalProperties": false,
  "description": "The box to cut to: `around` parts with `space` between, or from `min` to `max`.",
  "properties": {
    "around": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The parts to put it around: world bodies, or components (with everything inside them), by\nname. Default: every visible body."
    },
    "max": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "The box's highest corner [x, y, z], in the world (mm)."
    },
    "min": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "The box's lowest corner [x, y, z], in the world (mm); give it with `max`, without `around`\nand `space`."
    },
    "space": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far the box stands off the parts on every side, 0 or more, in design units or an\nexpression (default 5 mm)."
    }
  },
  "type": "object"
}
```

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/SectionBox ` | See value pair 1 | See value pair 1 |
| ` /properties/box ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/SectionBox"}, {"type": "null"}], "description": "The box the section cuts to, when its planes are the three slices of one."} ` |

#### Value pair 1: ` /$defs/SectionBox `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "A box a section cuts to, in the world (mm).",
  "properties": {
    "around": {
      "description": "The bodies it was put around, when `around` named some.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "max": {
      "description": "Its highest corner.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "min": {
      "description": "Its lowest corner.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "note": {
      "description": "Why nothing shows, when no visible body reaches into the box.",
      "type": [
        "string",
        "null"
      ]
    },
    "size": {
      "description": "Its size along X, Y and Z.",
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
    "min",
    "max",
    "size"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
