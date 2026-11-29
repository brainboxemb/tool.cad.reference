{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "solid.pattern.rectangular — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-solid.pattern.rectangular.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/solid.pattern.rectangular.md)

[Current command](../commands/solid.pattern.rectangular.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/PatternDistanceParam ` | **Not present** | `` {"description": "A rectangular pattern direction's distance type, as `features::pattern_direction` reads it.", "enum": ["count_spacing", "count_extent", "spacing_extent"], "type": "string"} `` |
| ` /properties/copy_at_end1 ` | **Not present** | `` {"default": null, "description": "`spacing_extent`: one more copy exactly at the extent's end when the spacing doesn't divide\nit, so only the last gap is shorter. Default false.", "type": ["boolean", "null"]} `` |
| ` /properties/copy_at_end2 ` | **Not present** | `` {"default": null, "description": "As `copy_at_end1`, along the second direction.", "type": ["boolean", "null"]} `` |
| ` /properties/count1/description ` | ` "How many along the first direction, the original included: a whole number or an\nexpression that gives one." ` | `` "How many along the first direction, the original included: a whole number or an\nexpression that gives one. Not needed with `spacing_extent`." `` |
| ` /properties/distance1 ` | See value pair 5 | See value pair 5 |
| ` /properties/distance2 ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/PatternDistanceParam"}, {"type": "null"}], "description": "What sets the second direction's copies, as `distance1`."} `` |
| ` /properties/extent1 ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "The distance from the first copy to the last along the first direction, greater than\nzero, for `count_extent` and `spacing_extent`."} `` |
| ` /properties/extent2 ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "The extent along the second direction."} ` |
| ` /properties/spacing1/description ` | ` "The step between neighbours along the first direction." ` | `` "The step between neighbours along the first direction. Not needed with `count_extent`." `` |
| ` /required ` | ` ["dir1", "count1", "spacing1"] ` | ` ["dir1"] ` |

#### Value pair 5: ` /properties/distance1 `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/PatternDistanceParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "What sets the first direction's copies: `count_spacing` (the default: `count1` and\n`spacing1`), `count_extent` (`count1` and `extent1`; the spacing is the extent divided by\none less than the count) or `spacing_extent` (`spacing1` and `extent1`; as many copies as\nfit, none past the extent's end)."
}
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/FeatureNotice/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/FeatureResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/NoticeAction/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /anyOf ` | See value pair 4 | See value pair 4 |

#### Value pair 4: ` /anyOf `

**0.45.0**

```json
[
  {
    "$ref": "#/$defs/FeatureResult",
    "description": "With `features` or `bodies`."
  },
  {
    "description": "With `components`.",
    "properties": {
      "occurrences": {
        "description": "The new occurrences' ids.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "occurrences"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "$ref": "#/$defs/FeatureResult",
    "description": "With `features` or `bodies`."
  },
  {
    "description": "With `components`.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "occurrences": {
        "description": "The new occurrences' ids.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "occurrences"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
