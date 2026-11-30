{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "drawing.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-drawing.export.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/drawing.export.md)

[Current command](../commands/drawing.export.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/CheckedKind ` | See value pair 1 | See value pair 1 |
| ` /$defs/CheckedObject ` | See value pair 2 | See value pair 2 |
| ` /$defs/Finding ` | See value pair 3 | See value pair 3 |
| ` /$defs/FindingKind ` | See value pair 4 | See value pair 4 |
| ` /properties/outside_sheet ` | **Not present** | `` {"description": "What lies outside the sheets written, as `drawing.check` lists it (`outside_sheet`): the\nfile is written all the same. In page order, then by the record each names.", "items": {"$ref": "#/$defs/Finding"}, "type": "array"} `` |

#### Value pair 1: ` /$defs/CheckedKind `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "What kind of record a finding names.",
  "oneOf": [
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
}
```

#### Value pair 2: ` /$defs/CheckedObject `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "The record a finding names.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "type": "string"
    },
    "kind": {
      "$ref": "#/$defs/CheckedKind"
    }
  },
  "required": [
    "kind",
    "id"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/Finding `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "One thing that makes the drawing wrong or incomplete.",
  "properties": {
    "cell": {
      "description": "A title block finding's cell, by name.",
      "type": [
        "string",
        "null"
      ]
    },
    "field": {
      "description": "An empty field, as `source.key` (`component.part_number`).",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "item": {
      "description": "A parts list row, by item (`1.2`).",
      "type": [
        "string",
        "null"
      ]
    },
    "kind": {
      "$ref": "#/$defs/FindingKind"
    },
    "object": {
      "$ref": "#/$defs/CheckedObject"
    },
    "sheet": {
      "description": "The sheet it is on, by id.",
      "type": "string"
    },
    "why": {
      "description": "Why, in words.",
      "type": "string"
    }
  },
  "required": [
    "kind",
    "sheet",
    "object",
    "why"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/FindingKind `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "What a finding is. A closed list: a new kind is a change of this schema, so a script can rely\non the set.",
  "oneOf": [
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
