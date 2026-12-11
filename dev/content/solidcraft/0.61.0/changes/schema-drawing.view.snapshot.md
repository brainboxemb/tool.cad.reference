{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.view.snapshot — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-drawing.view.snapshot.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.snapshot.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/SnapshotSheet/properties/size/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/VisualStyle/description ` | ` "How the model draws: visible (the default), visible_hidden, shaded, shaded_visible or shaded_visible_hidden." ` | ` "How the model draws: visible (the default), visible_hidden, shaded, shaded_visible, shaded_visible_hidden or unlit_visible (assigned colours without lighting, with visible edges)." ` |
| ` /$defs/VisualStyle/enum ` | ` ["visible", "visible_hidden", "shaded", "shaded_visible", "shaded_visible_hidden"] ` | ` ["visible", "visible_hidden", "shaded", "shaded_visible", "shaded_visible_hidden", "unlit_visible"] ` |

#### Value pair 1: ` /$defs/SnapshotSheet/properties/size/anyOf `

**0.57.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "standard": {
        "enum": [
          "a0",
          "a1",
          "a2",
          "a3",
          "a4",
          "a5",
          "letter",
          "legal",
          "ansi_a",
          "ansi_b",
          "ansi_c",
          "ansi_d",
          "ansi_e",
          "ansi_f",
          "arch_a",
          "arch_b",
          "arch_c",
          "arch_d",
          "arch_e",
          "arch_e1"
        ],
        "type": "string"
      }
    },
    "required": [
      "standard"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "custom": {
        "additionalProperties": false,
        "properties": {
          "sides_mm": {
            "items": {
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "sides_mm"
        ],
        "type": "object"
      }
    },
    "required": [
      "custom"
    ],
    "type": "object"
  }
]
```

**0.61.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "standard": {
        "enum": [
          "a0",
          "a1",
          "a2",
          "a3",
          "a4",
          "a5",
          "letter",
          "legal",
          "ansi_a",
          "ansi_b",
          "ansi_c",
          "ansi_d",
          "ansi_e",
          "ansi_f",
          "arch_a",
          "arch_b",
          "arch_c",
          "arch_d",
          "arch_e",
          "arch_e1",
          "a0x2",
          "a0x3",
          "a1x3",
          "a1x4",
          "a2x3",
          "a2x4",
          "a2x5",
          "a3x3",
          "a3x4",
          "a3x5",
          "a3x6",
          "a3x7",
          "a4x3",
          "a4x4",
          "a4x5",
          "a4x6",
          "a4x7",
          "a4x8",
          "a4x9"
        ],
        "type": "string"
      }
    },
    "required": [
      "standard"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "custom": {
        "additionalProperties": false,
        "properties": {
          "sides_mm": {
            "items": {
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "sides_mm"
        ],
        "type": "object"
      }
    },
    "required": [
      "custom"
    ],
    "type": "object"
  }
]
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/SnapshotSheet/properties/size/anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/SnapshotSheet/properties/size/anyOf `

**0.57.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "standard": {
        "enum": [
          "a0",
          "a1",
          "a2",
          "a3",
          "a4",
          "a5",
          "letter",
          "legal",
          "ansi_a",
          "ansi_b",
          "ansi_c",
          "ansi_d",
          "ansi_e",
          "ansi_f",
          "arch_a",
          "arch_b",
          "arch_c",
          "arch_d",
          "arch_e",
          "arch_e1"
        ],
        "type": "string"
      }
    },
    "required": [
      "standard"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "custom": {
        "additionalProperties": false,
        "properties": {
          "sides_mm": {
            "items": {
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "sides_mm"
        ],
        "type": "object"
      }
    },
    "required": [
      "custom"
    ],
    "type": "object"
  }
]
```

**0.61.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "standard": {
        "enum": [
          "a0",
          "a1",
          "a2",
          "a3",
          "a4",
          "a5",
          "letter",
          "legal",
          "ansi_a",
          "ansi_b",
          "ansi_c",
          "ansi_d",
          "ansi_e",
          "ansi_f",
          "arch_a",
          "arch_b",
          "arch_c",
          "arch_d",
          "arch_e",
          "arch_e1",
          "a0x2",
          "a0x3",
          "a1x3",
          "a1x4",
          "a2x3",
          "a2x4",
          "a2x5",
          "a3x3",
          "a3x4",
          "a3x5",
          "a3x6",
          "a3x7",
          "a4x3",
          "a4x4",
          "a4x5",
          "a4x6",
          "a4x7",
          "a4x8",
          "a4x9"
        ],
        "type": "string"
      }
    },
    "required": [
      "standard"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "custom": {
        "additionalProperties": false,
        "properties": {
          "sides_mm": {
            "items": {
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "sides_mm"
        ],
        "type": "object"
      }
    },
    "required": [
      "custom"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
