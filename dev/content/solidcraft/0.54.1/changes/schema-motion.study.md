{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "motion.study — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-motion.study.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/motion.study.md)

[Current command](../commands/motion.study.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/configs ` | See value pair 2 | See value pair 2 |
| ` /properties/keys/items/properties/curves ` | See value pair 3 | See value pair 3 |
| ` /properties/keys/items/properties/easings ` | See value pair 4 | See value pair 4 |
| ` /properties/params ` | See value pair 5 | See value pair 5 |

#### Value pair 1: ` /description `

**0.53.0**

```json
"Make a motion study, which drives joints along a timeline of steps: each key gives one value of\none joint at some steps, linear in between and held before the first and after the last. With\n`study`, change that study instead. One undo step."
```

**0.54.1**

```json
"Make a motion study, which drives joints along a timeline of steps: each key gives one value of\none joint at some steps, linear in between and held before the first and after the last, with\noptional step-keyed configuration switches (`configs`) and parameter overrides (`params`). With\n`study`, change that study instead. One undo step."
```

#### Value pair 2: ` /properties/configs `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "Step-keyed configuration row switches `[{step, config}]`, replacing any the study has.",
  "items": {
    "properties": {
      "config": {
        "maxLength": 128,
        "minLength": 1,
        "type": "string"
      },
      "step": {
        "maximum": 100000,
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "step",
      "config"
    ],
    "type": "object"
  },
  "maxItems": 256,
  "type": "array"
}
```

#### Value pair 3: ` /properties/keys/items/properties/curves `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "Per-segment formula expressions evaluated with local `step` and normalized `t` (`0..=1`) plus design parameters, or null to use the segment's easing. Requires `points` in strictly increasing step order when non-empty.",
  "items": {
    "anyOf": [
      {
        "type": "null"
      },
      {
        "type": "string"
      }
    ]
  },
  "maxItems": 10000,
  "type": "array"
}
```

#### Value pair 4: ` /properties/keys/items/properties/easings `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "Per-segment easing curves parallel to consecutive point intervals: `linear` (default), `ease_in`, `ease_out`, `ease_in_out`, or `step`. Requires `points` in strictly increasing step order when non-empty.",
  "items": {
    "enum": [
      "linear",
      "ease_in",
      "ease_out",
      "ease_in_out",
      "step"
    ]
  },
  "maxItems": 10000,
  "type": "array"
}
```

#### Value pair 5: ` /properties/params `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "Step-keyed parameter overrides `[{step, name, value}]`, replacing any the study has.",
  "items": {
    "properties": {
      "name": {
        "maxLength": 128,
        "minLength": 1,
        "type": "string"
      },
      "step": {
        "maximum": 100000,
        "minimum": 0,
        "type": "integer"
      },
      "value": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "type": "number"
          }
        ]
      }
    },
    "required": [
      "step",
      "name",
      "value"
    ],
    "type": "object"
  },
  "maxItems": 1024,
  "type": "array"
}
```

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/warnings ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/warnings `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "One for each key that asks a joint value for more than its limits allow (how many of its\npoints do, and the furthest): playing the study holds the value at the limit. Left out\nwhen there is none.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
