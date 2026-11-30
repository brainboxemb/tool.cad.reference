{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "sketch.edit_text — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-sketch.edit_text.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/sketch.edit_text.md)

[Current command](../commands/sketch.edit_text.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/TextEdit/properties/letter_spacing/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/TextEdit/properties/letter_spacing/description ` | ` "Extra space between letters, in mm. Default: 0. When editing, kept when left out." ` | ` "Extra space between letters: a number of mm or an expression. Default: 0. When editing,\nkept when left out." ` |
| ` /$defs/TextEdit/properties/letter_spacing/exclusiveMaximum ` | ` 1000000000.0 ` | **Not present** |
| ` /$defs/TextEdit/properties/letter_spacing/exclusiveMinimum ` | ` -1000000000.0 ` | **Not present** |
| ` /$defs/TextEdit/properties/letter_spacing/type ` | ` "number" ` | **Not present** |
| ` /$defs/TextEdit/properties/line_spacing/anyOf ` | See value pair 6 | See value pair 6 |
| ` /$defs/TextEdit/properties/line_spacing/description ` | ` "The line distance as a multiple of the font's (above 0). Default: 1. When editing, kept\nwhen left out." ` | ` "The line distance as a multiple of the font's (above 0), or an expression. Default: 1.\nWhen editing, kept when left out." ` |
| ` /$defs/TextEdit/properties/line_spacing/exclusiveMaximum ` | ` 1000000000.0 ` | **Not present** |
| ` /$defs/TextEdit/properties/line_spacing/exclusiveMinimum ` | ` 0 ` | **Not present** |
| ` /$defs/TextEdit/properties/line_spacing/type ` | ` "number" ` | **Not present** |
| ` /properties/letter_spacing/anyOf ` | See value pair 11 | See value pair 11 |
| ` /properties/letter_spacing/description ` | ` "Extra space between letters, in mm. Default: 0. When editing, kept when left out." ` | ` "Extra space between letters: a number of mm or an expression. Default: 0. When editing,\nkept when left out." ` |
| ` /properties/letter_spacing/exclusiveMaximum ` | ` 1000000000.0 ` | **Not present** |
| ` /properties/letter_spacing/exclusiveMinimum ` | ` -1000000000.0 ` | **Not present** |
| ` /properties/letter_spacing/type ` | ` "number" ` | **Not present** |
| ` /properties/line_spacing/anyOf ` | See value pair 16 | See value pair 16 |
| ` /properties/line_spacing/description ` | ` "The line distance as a multiple of the font's (above 0). Default: 1. When editing, kept\nwhen left out." ` | ` "The line distance as a multiple of the font's (above 0), or an expression. Default: 1.\nWhen editing, kept when left out." ` |
| ` /properties/line_spacing/exclusiveMaximum ` | ` 1000000000.0 ` | **Not present** |
| ` /properties/line_spacing/exclusiveMinimum ` | ` 0 ` | **Not present** |
| ` /properties/line_spacing/type ` | ` "number" ` | **Not present** |

#### Value pair 1: ` /$defs/TextEdit/properties/letter_spacing/anyOf `

**0.50.0**

Not present.

**0.52.0**

```json
[
  {
    "exclusiveMaximum": 1000000000.0,
    "exclusiveMinimum": -1000000000.0,
    "type": "number"
  },
  {
    "maxLength": 4096,
    "minLength": 1,
    "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
    "type": "string"
  }
]
```

#### Value pair 6: ` /$defs/TextEdit/properties/line_spacing/anyOf `

**0.50.0**

Not present.

**0.52.0**

```json
[
  {
    "exclusiveMaximum": 1000000000.0,
    "exclusiveMinimum": 0,
    "type": "number"
  },
  {
    "maxLength": 4096,
    "minLength": 1,
    "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
    "type": "string"
  }
]
```

#### Value pair 11: ` /properties/letter_spacing/anyOf `

**0.50.0**

Not present.

**0.52.0**

```json
[
  {
    "exclusiveMaximum": 1000000000.0,
    "exclusiveMinimum": -1000000000.0,
    "type": "number"
  },
  {
    "maxLength": 4096,
    "minLength": 1,
    "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
    "type": "string"
  }
]
```

#### Value pair 16: ` /properties/line_spacing/anyOf `

**0.50.0**

Not present.

**0.52.0**

```json
[
  {
    "exclusiveMaximum": 1000000000.0,
    "exclusiveMinimum": 0,
    "type": "number"
  },
  {
    "maxLength": 4096,
    "minLength": 1,
    "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
    "type": "string"
  }
]
```

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/TextExpressions/properties/letter_spacing ` | **Not present** | ` {"description": "The letter spacing.", "type": ["string", "null"]} ` |
| ` /$defs/TextExpressions/properties/line_spacing ` | **Not present** | ` {"description": "The line spacing.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
