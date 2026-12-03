{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "sketch.pattern.rectangular — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-sketch.pattern.rectangular.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/sketch.pattern.rectangular.md)

[Current command](../commands/sketch.pattern.rectangular.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /anyOf ` | See value pair 1 | See value pair 1 |
| ` /properties/copy_at_end1 ` | **Not present** | `` {"description": "With `spacing_extent`: one more copy exactly at the extent's end when the spacing doesn't\ndivide it, so only the last gap is shorter. Default: false.", "type": "boolean"} `` |
| ` /properties/copy_at_end2 ` | **Not present** | `` {"description": "With `spacing_extent`: one more copy exactly at the extent's end when the spacing doesn't\ndivide it, so only the last gap is shorter. Default: false.", "type": "boolean"} `` |
| ` /properties/count/description ` | `` "How many along the first direction, the original included: a whole number from 1 to 500\nor a unitless expression. Left out only with `pattern`." `` | `` "How many along the first direction, the original included: a whole number from 1 to 500\nor a unitless expression. Left out only with `pattern`, or when `distance1` works it out." `` |
| ` /properties/distance1 ` | See value pair 5 | See value pair 5 |
| ` /properties/distance2 ` | See value pair 6 | See value pair 6 |
| ` /properties/extent1 ` | See value pair 7 | See value pair 7 |
| ` /properties/extent2 ` | See value pair 8 | See value pair 8 |
| ` /properties/spacing/description ` | `` "The distance between copies along the first direction, in mm: a number or a length\nexpression. Left out only with `pattern`." `` | `` "The distance between copies along the first direction, in mm: a number or a length\nexpression. Left out only with `pattern`, or when `distance1` works it out." `` |
| ` /properties/spacing_list1 ` | See value pair 10 | See value pair 10 |
| ` /properties/spacing_list2 ` | See value pair 11 | See value pair 11 |

#### Value pair 1: ` /anyOf `

**0.53.0**

```json
[
  {
    "required": [
      "pattern"
    ]
  },
  {
    "required": [
      "entities",
      "count",
      "spacing"
    ]
  }
]
```

**0.54.1**

```json
[
  {
    "required": [
      "pattern"
    ]
  },
  {
    "required": [
      "entities",
      "count",
      "spacing"
    ]
  },
  {
    "required": [
      "entities",
      "count",
      "distance1",
      "extent1"
    ]
  },
  {
    "required": [
      "entities",
      "spacing",
      "distance1",
      "extent1"
    ]
  },
  {
    "required": [
      "entities",
      "count",
      "distance1",
      "spacing_list1"
    ]
  }
]
```

#### Value pair 5: ` /properties/distance1 `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "What sets the copies along the first direction, as a solid Rectangular Pattern's\ndistance type does: `count_spacing` (`count` and `spacing`), `count_extent` (`count` copies\nspread evenly over `extent1`), `spacing_extent` (as many copies `spacing` apart as fit in\n`extent1`) or `count_list` (`count` copies with the gaps of `spacing_list1`). The count\nor spacing a type works out is not read. Default: count_spacing.",
  "enum": [
    "count_spacing",
    "count_extent",
    "spacing_extent",
    "count_list"
  ],
  "type": "string"
}
```

#### Value pair 6: ` /properties/distance2 `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "What sets the copies along the second direction, as a solid Rectangular Pattern's\ndistance type does: `count_spacing` (`count2` and `spacing2`), `count_extent` (`count2` copies\nspread evenly over `extent2`), `spacing_extent` (as many copies `spacing2` apart as fit in\n`extent2`) or `count_list` (`count2` copies with the gaps of `spacing_list2`). The count\nor spacing a type works out is not read. Default: count_spacing.",
  "enum": [
    "count_spacing",
    "count_extent",
    "spacing_extent",
    "count_list"
  ],
  "type": "string"
}
```

#### Value pair 7: ` /properties/extent1 `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "anyOf": [
    {
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    },
    {
      "type": "string"
    }
  ],
  "description": "The distance from the original to the last copy along the first direction, in mm: a number\nor a length expression, greater than zero. Needed by `count_extent` and `spacing_extent`."
}
```

#### Value pair 8: ` /properties/extent2 `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "anyOf": [
    {
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    },
    {
      "type": "string"
    }
  ],
  "description": "The distance from the original to the last copy along the second direction, in mm: a number\nor a length expression, greater than zero. Needed by `count_extent` and `spacing_extent`."
}
```

#### Value pair 10: ` /properties/spacing_list1 `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "The gaps between neighbours along the first direction for `count_list`, each in mm (a\nnumber or a length expression, greater than zero), used in turn and from the start again.",
  "items": {
    "anyOf": [
      {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": 0,
        "type": "number"
      },
      {
        "type": "string"
      }
    ]
  },
  "maxItems": 500,
  "minItems": 1,
  "type": "array"
}
```

#### Value pair 11: ` /properties/spacing_list2 `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "The gaps between neighbours along the second direction for `count_list`, each in mm (a\nnumber or a length expression, greater than zero), used in turn and from the start again.",
  "items": {
    "anyOf": [
      {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": 0,
        "type": "number"
      },
      {
        "type": "string"
      }
    ]
  },
  "maxItems": 500,
  "minItems": 1,
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
