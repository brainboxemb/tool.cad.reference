{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "annotation.zone.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-annotation.zone.check.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.zone.check.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/applied_filters ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/applied_filters `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "default": [],
  "description": "Which filters were applied before supplying these points. The checker applies none.",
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
| ` /properties/reason/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/reason/description `

**0.77.0**

```json
"Why the verdict is `undecided`. A status of `annotation.zone` when there is no zone to check\nagainst, `unmeasurable` too for a point that can't be measured to the face; else\n`too_few_points`, `off_the_face`, `not_along_the_face`, `missing_sector`, `uncertainty` (the\npoints' uncertainty covers the limit) or `not_settled` (the tolerance is between the two\nbounds the search for the least width stopped at, or closer to the width than the points'\ncoordinates have digits for)."
```

**0.79.0**

```json
"Why the verdict is `undecided`. A status of `annotation.zone` when there is no zone to check\nagainst, `unmeasurable` too for a point that can't be measured to the face; else\n`filter_mismatch`, `too_few_points`, `off_the_face`, `not_along_the_face`, `missing_sector`, `uncertainty` (the\npoints' uncertainty covers the limit) or `not_settled` (the tolerance is between the two\nbounds the search for the least width stopped at, or closer to the width than the points'\ncoordinates have digits for)."
```

Native metadata comparison only; runtime compatibility is not verified.
