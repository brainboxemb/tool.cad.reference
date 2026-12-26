{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.edit_text — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.edit_text.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.edit_text.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/TextEdit/properties/color ` | See value pair 1 | See value pair 1 |
| ` /$defs/TextEdit/properties/font/description ` | See value pair 2 | See value pair 2 |
| ` /$defs/TextEdit/properties/text/description ` | `` "The words, at most 4096 characters, `\\n` breaking lines; not blank. Not with\n`text_expression`. When editing, kept when left out." `` | `` "The words, at most 1000 characters, `\\n` breaking lines; not blank. Not with\n`text_expression`. When editing, kept when left out." `` |
| ` /properties/color ` | See value pair 4 | See value pair 4 |
| ` /properties/font/description ` | See value pair 5 | See value pair 5 |
| ` /properties/text/description ` | `` "The words, at most 4096 characters, `\\n` breaking lines; not blank. Not with\n`text_expression`. When editing, kept when left out." `` | `` "The words, at most 1000 characters, `\\n` breaking lines; not blank. Not with\n`text_expression`. When editing, kept when left out." `` |

#### Value pair 1: ` /$defs/TextEdit/properties/color `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "items": {
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "type": "null"
    }
  ],
  "description": "The text's RGB colour (0–255); `null` restores the theme colour.\nWhen editing, kept when left out."
}
```

#### Value pair 2: ` /$defs/TextEdit/properties/font/description `

**0.61.0**

```json
"An installed font's family or full name, or a .ttf or .otf file path (`~` and `%VAR%`\nexpand); empty: the built-in Liberation Sans. Default: the built-in font. When editing,\nkept when left out."
```

**0.73.0**

```json
"An installed font's family or full name, or a .ttf or .otf file path (`~` and `%VAR%`\nexpand). Use `=LabelFont` to follow a text parameter naming an installed family.\nEmpty selects the built-in Liberation Sans (the default). Omit to keep the current\nchoice when editing. Choosing a literal font removes the parameter reference."
```

#### Value pair 4: ` /properties/color `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "items": {
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "type": "null"
    }
  ],
  "description": "The text's RGB colour (0–255); `null` restores the theme colour.\nWhen editing, kept when left out."
}
```

#### Value pair 5: ` /properties/font/description `

**0.61.0**

```json
"An installed font's family or full name, or a .ttf or .otf file path (`~` and `%VAR%`\nexpand); empty: the built-in Liberation Sans. Default: the built-in font. When editing,\nkept when left out."
```

**0.73.0**

```json
"An installed font's family or full name, or a .ttf or .otf file path (`~` and `%VAR%`\nexpand). Use `=LabelFont` to follow a text parameter naming an installed family.\nEmpty selects the built-in Liberation Sans (the default). Omit to keep the current\nchoice when editing. Choosing a literal font removes the parameter reference."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/TextEditsResult/properties/warnings ` | **Not present** | ` {"description": "Warnings about the edited texts, such as characters a chosen font lacks.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/TextExpressions/description ` | ` "The expressions behind a text's numbers and words." ` | ` "The expressions behind a text's numbers, words and font family." ` |
| ` /$defs/TextExpressions/properties/font ` | **Not present** | `` {"description": "The name of the text parameter supplying the font family, without the leading `=`.", "type": ["string", "null"]} `` |
| ` /$defs/TextResult/properties/warnings ` | **Not present** | ` {"description": "Warnings about the text, such as characters the chosen font lacks.", "items": {"type": "string"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
