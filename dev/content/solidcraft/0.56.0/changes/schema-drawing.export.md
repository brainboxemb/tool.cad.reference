{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.export.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/drawing.export.md)

[Current command](../commands/drawing.export.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/stamp ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/stamp `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "PDF, SVG and PNG: draw a small provenance line in the sheet's bottom left corner (the\ndesign's name, the drawing revision, a short design ID and provenance hash, and the signer\nwhen the saved design is signed) and, in a PDF or SVG, carry the full values as metadata,\nfor `file.verify_export`. Default: true for a PDF, false for an SVG or PNG; refused for DXF.",
  "type": "boolean"
}
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/CheckedKind/oneOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/FindingKind/oneOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/StampReport ` | See value pair 3 | See value pair 3 |
| ` /properties/stamp ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/StampReport"}, {"type": "null"}], "description": "The provenance stamp the file carries, when it is stamped."} ` |
| ` /properties/stamp_note ` | **Not present** | ` {"description": "Why a stamp that was asked for is not in the file: the file is written all the same.", "type": ["string", "null"]} ` |

#### Value pair 1: ` /$defs/CheckedKind/oneOf `

**0.54.1**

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

**0.56.0**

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

#### Value pair 2: ` /$defs/FindingKind/oneOf `

**0.54.1**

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
  },
  {
    "const": "overlapping_views",
    "description": "A view whose boundary shares paper area with another view on its sheet.",
    "type": "string"
  }
]
```

**0.56.0**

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

#### Value pair 3: ` /$defs/StampReport `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "What a provenance stamp says, as an export carries it. Digests are SHA-256 in lowercase hex.",
  "properties": {
    "design": {
      "description": "The design's name.",
      "type": "string"
    },
    "design_hash": {
      "description": "The design's content fingerprint: SHA-256 of its document and every authoritative part,\nthe content a signature binds (caches, previews and signatures left out).",
      "type": "string"
    },
    "drawing": {
      "description": "The drawing the export shows (drawing exports only).",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "line": {
      "description": "The line drawn on the sheet (drawing exports only). It names the signer by name and the\nlast 8 hex digits of its key's fingerprint, never the user id's email address.",
      "type": [
        "string",
        "null"
      ]
    },
    "provenance_head": {
      "description": "The SHA-256 of the newest record of the design's provenance chain, when it had one.",
      "type": [
        "string",
        "null"
      ]
    },
    "revision": {
      "description": "The drawing's newest revision when it was exported.",
      "type": [
        "string",
        "null"
      ]
    },
    "signer": {
      "description": "Who signed exactly the content exported: an OpenPGP user id, or a key's short id.",
      "type": [
        "string",
        "null"
      ]
    },
    "signer_fingerprint": {
      "description": "That signer's key fingerprint.",
      "type": [
        "string",
        "null"
      ]
    },
    "version": {
      "description": "The SolidCraft version that wrote the export.",
      "type": "string"
    }
  },
  "required": [
    "design",
    "design_hash",
    "version"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
