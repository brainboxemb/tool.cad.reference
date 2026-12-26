{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.export.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.export.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ExportLines ` | See value pair 1 | See value pair 1 |
| ` /$defs/LineColours ` | See value pair 2 | See value pair 2 |
| ` /properties/line_colours ` | **Not present** | `` {"$ref": "#/$defs/LineColours", "default": {}, "description": "Your own colours for kinds of line, used when `lines` is kinds; each kind not given keeps\nSolidCraft's."} `` |
| ` /properties/lines ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /$defs/ExportLines `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "How a sheet file colours its lines on white paper.",
  "oneOf": [
    {
      "const": "kinds",
      "description": "Hidden lines, centre lines, dimension lines and annotation text each in their own colour.",
      "type": "string"
    },
    {
      "const": "black",
      "description": "Every line in black: the default, as a drawing is printed.",
      "type": "string"
    }
  ]
}
```

#### Value pair 2: ` /$defs/LineColours `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "description": "A person's own colour for each kind of line on white paper, as opaque sRGB bytes; a kind not\ngiven keeps SolidCraft's (hidden magenta, centre red, dimension lines green, their words blue).",
  "properties": {
    "centre": {
      "description": "Centre lines and other chain lines.",
      "items": {
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "hidden": {
      "description": "Hidden lines.",
      "items": {
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "line": {
      "description": "Dimension, extension and leader lines and arrowheads.",
      "items": {
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "text": {
      "description": "The words and numbers of dimensions, notes and balloons.",
      "items": {
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    }
  },
  "type": "object"
}
```

#### Value pair 4: ` /properties/lines `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "$ref": "#/$defs/ExportLines",
  "default": "black",
  "description": "How the lines are coloured on white paper (all black when not given; `kinds` for each kind\nin its own colour). A blue paper, a grey or black and white PNG and a DXF are one ink either\nway."
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/CheckedKind/oneOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/FindingKind/oneOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/SheetSceneView/description ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/CheckedKind/oneOf `

**0.61.0**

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
      "revision_tag",
      "feature_frame",
      "datum_feature"
    ],
    "type": "string"
  },
  {
    "const": "symbol",
    "description": "A placed symbol: its id is the placement's.",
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

**0.73.0**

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
      "revision_tag",
      "feature_frame",
      "datum_feature",
      "weld_annotation"
    ],
    "type": "string"
  },
  {
    "const": "symbol",
    "description": "A placed symbol: its id is the placement's.",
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

**0.73.0**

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
    "description": "A dimension, centre annotation or view that can't be worked out, a flat pattern view that leaves its\nperforations' holes out, a table the sheet doesn't draw, or a refused sheet note.",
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

#### Value pair 3: ` /$defs/SheetSceneView/description `

**0.61.0**

```json
"One view on the sheet: `drawn`, `placeholder` (nothing to measure, so no lines) or `failed`,\nwith why. A drawn view can say why too, as a note does: its position names joints that are gone."
```

**0.73.0**

```json
"One view on the sheet: `drawn`, `placeholder` (nothing to measure, so no lines) or `failed`,\nwith why. A drawn view can say why too, as a note does: its position names joints that are gone, or\na flat pattern view leaves its perforations' holes out."
```

Native metadata comparison only; runtime compatibility is not verified.
