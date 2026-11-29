{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "drawing.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-drawing.check.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/drawing.check.md)

[Current command](../commands/drawing.check.md)

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/CheckedKind/oneOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/FindingKind/oneOf ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/CheckedKind/oneOf `

**0.49.0**

```json
[
  {
    "enum": [
      "view",
      "sketch",
      "fill",
      "dimension",
      "balloon",
      "note",
      "table",
      "image",
      "revision_tag"
    ],
    "type": "string"
  },
  {
    "const": "title_block",
    "description": "A sheet's title block: its id is the sheet's.",
    "type": "string"
  },
  {
    "const": "view_label",
    "description": "A view's label: its id is the view's.",
    "type": "string"
  }
]
```

**0.50.0**

```json
[
  {
    "enum": [
      "view",
      "sketch",
      "fill",
      "dimension",
      "centre_line",
      "centre_mark",
      "balloon",
      "note",
      "table",
      "image",
      "revision_tag"
    ],
    "type": "string"
  },
  {
    "const": "title_block",
    "description": "A sheet's title block: its id is the sheet's.",
    "type": "string"
  },
  {
    "const": "view_label",
    "description": "A view's label: its id is the view's.",
    "type": "string"
  }
]
```

#### Value pair 2: ` /$defs/FindingKind/oneOf `

**0.49.0**

```json
[
  {
    "const": "lost",
    "description": "A dimension, balloon or note whose reference isn't found.",
    "type": "string"
  },
  {
    "const": "ambiguous",
    "description": "One whose reference is found more than once.",
    "type": "string"
  },
  {
    "const": "unmeasurable",
    "description": "A dimension whose references are found but can't be measured.",
    "type": "string"
  },
  {
    "const": "suppressed",
    "description": "One whose reference is on a suppressed feature.",
    "type": "string"
  },
  {
    "const": "failed",
    "description": "A dimension or a view that can't be worked out.",
    "type": "string"
  },
  {
    "const": "overridden",
    "description": "A dimension whose text hides its value, or a title block cell whose typed text hides one.",
    "type": "string"
  },
  {
    "const": "out_of_date",
    "description": "A view or dimension the sheet shows as it last was.",
    "type": "string"
  },
  {
    "const": "nothing_shown",
    "description": "A view with nothing to measure.",
    "type": "string"
  },
  {
    "const": "empty_field",
    "description": "A title block field with no value.",
    "type": "string"
  },
  {
    "const": "not_ballooned",
    "description": "A parts list row no balloon points at.",
    "type": "string"
  },
  {
    "const": "outside_sheet",
    "description": "A view outside its sheet's drawing space or over its title block, or another object off the\npaper.",
    "type": "string"
  }
]
```

**0.50.0**

```json
[
  {
    "const": "lost",
    "description": "A dimension, balloon or note whose reference isn't found.",
    "type": "string"
  },
  {
    "const": "ambiguous",
    "description": "One whose reference is found more than once.",
    "type": "string"
  },
  {
    "const": "unmeasurable",
    "description": "A dimension whose references are found but can't be measured.",
    "type": "string"
  },
  {
    "const": "suppressed",
    "description": "One whose reference is on a suppressed feature.",
    "type": "string"
  },
  {
    "const": "failed",
    "description": "A dimension, centre annotation or view that can't be worked out.",
    "type": "string"
  },
  {
    "const": "overridden",
    "description": "A dimension whose text hides its value, or a title block cell whose typed text hides one.",
    "type": "string"
  },
  {
    "const": "out_of_date",
    "description": "A view or dimension the sheet shows as it last was.",
    "type": "string"
  },
  {
    "const": "nothing_shown",
    "description": "A view with nothing to measure.",
    "type": "string"
  },
  {
    "const": "empty_field",
    "description": "A title block field with no value.",
    "type": "string"
  },
  {
    "const": "not_ballooned",
    "description": "A parts list row no balloon points at.",
    "type": "string"
  },
  {
    "const": "outside_sheet",
    "description": "A view outside its sheet's drawing space or over its title block, or another object off the\npaper.",
    "type": "string"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
