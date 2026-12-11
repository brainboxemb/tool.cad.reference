{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-drawing.check.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.check.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/FindingKind/oneOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/SheetRecords ` | See value pair 2 | See value pair 2 |
| ` /$defs/ViewRecords ` | See value pair 3 | See value pair 3 |
| ` /properties/records ` | **Not present** | ` {"description": "Each sheet checked, in sheet order, with what it holds of the record limit.", "items": {"$ref": "#/$defs/SheetRecords"}, "type": "array"} ` |
| ` /required ` | ` ["findings", "counts", "coverage", "coverage_counts"] ` | ` ["findings", "counts", "coverage", "coverage_counts", "records"] ` |

#### Value pair 1: ` /$defs/FindingKind/oneOf `

**0.57.0**

```json
[
  {
    "const": "lost",
    "description": "A dimension, balloon, note or placed symbol whose reference isn't found.",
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
    "description": "A title block's field with no value, or a placed symbol's.",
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
  },
  {
    "const": "overlapping_views",
    "description": "A view whose boundary shares paper area with another view on its sheet.",
    "type": "string"
  },
  {
    "const": "missing_datum",
    "description": "A feature control frame naming a datum letter no datum feature on the drawing has.",
    "type": "string"
  },
  {
    "const": "invalid_frame",
    "description": "A feature control frame whose grammar the drawing's standard or its pick refuses.",
    "type": "string"
  },
  {
    "const": "duplicate_datum",
    "description": "A datum feature whose letters another datum feature has too.",
    "type": "string"
  }
]
```

**0.61.0**

```json
[
  {
    "const": "lost",
    "description": "A dimension, balloon, note or placed symbol whose reference isn't found.",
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
    "description": "A dimension, centre annotation or view that can't be worked out, a table the sheet doesn't draw, or a refused sheet note.",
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
    "description": "A title block's field with no value, or a placed symbol's.",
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
  },
  {
    "const": "overlapping_views",
    "description": "A view whose boundary shares paper area with another view on its sheet.",
    "type": "string"
  },
  {
    "const": "missing_datum",
    "description": "A feature control frame naming a datum letter no datum feature on the drawing has.",
    "type": "string"
  },
  {
    "const": "invalid_frame",
    "description": "A feature control frame whose grammar the drawing's standard or its pick refuses.",
    "type": "string"
  },
  {
    "const": "duplicate_datum",
    "description": "A datum feature whose letters another datum feature has too.",
    "type": "string"
  }
]
```

#### Value pair 2: ` /$defs/SheetRecords `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "What one sheet holds of a paper scene's record limit: an export refuses a sheet over it.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "limit": {
      "description": "The most a sheet holds.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "records": {
      "description": "The records of everything drawn on it: views, dimensions, notes, tables, the border, the text's fonts.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "sheet": {
      "description": "The sheet, by id.",
      "type": "string"
    },
    "views": {
      "description": "Each view with lines, in id order.",
      "items": {
        "$ref": "#/$defs/ViewRecords"
      },
      "type": "array"
    }
  },
  "required": [
    "sheet",
    "records",
    "limit",
    "views"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/ViewRecords `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "What one view's lines count toward its sheet's record limit.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "records": {
      "description": "The records its lines count, whether they are on the sheet or were refused at the limit.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "view": {
      "description": "The view, by id.",
      "type": "string"
    }
  },
  "required": [
    "view",
    "records"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
