{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "annotation.frame.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-annotation.frame.add.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.frame.add.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/DatumRefParam/properties/material/default ` | **Not present** | ` null ` |
| ` /properties/filters ` | See value pair 2 | See value pair 2 |
| ` /properties/material/default ` | **Not present** | ` null ` |

#### Value pair 2: ` /properties/filters `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "default": [],
  "description": "Filter declarations for flatness on a face. Omitted means no filter.",
  "items": {
    "additionalProperties": false,
    "properties": {
      "kind": {
        "enum": [
          "gaussian"
        ],
        "type": "string"
      },
      "owner": {
        "enum": [
          "feature",
          "tolerance"
        ],
        "type": "string"
      },
      "parameters": {
        "description": "Cut-off length first. Keep subsequent length and count parameters in order.",
        "items": {
          "additionalProperties": false,
          "maxProperties": 1,
          "minProperties": 1,
          "properties": {
            "count": {
              "maximum": 4294967295,
              "minimum": 1,
              "type": "integer"
            },
            "mm": {
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "um": {
              "exclusiveMinimum": 0,
              "type": "number"
            }
          },
          "type": "object"
        },
        "maxItems": 8,
        "minItems": 1,
        "type": "array"
      }
    },
    "required": [
      "kind",
      "owner",
      "parameters"
    ],
    "type": "object"
  },
  "maxItems": 2,
  "type": "array"
}
```

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/CheckApplicability ` | **Not present** | ` {"enum": ["matches_requirement", "historical"], "type": "string"} ` |
| ` /$defs/FlatnessInspection ` | See value pair 2 | See value pair 2 |
| ` /properties/inspection ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FlatnessInspection"}, {"type": "null"}]} ` |

#### Value pair 2: ` /$defs/FlatnessInspection `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "properties": {
    "checks": {
      "description": "In record.checks order. A match compares the requirement, not the condition of a manufactured part.",
      "items": {
        "$ref": "#/$defs/CheckApplicability"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "standard": {
      "description": "The component's current standard including its edition.",
      "type": "string"
    }
  },
  "required": [
    "standard",
    "checks"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
