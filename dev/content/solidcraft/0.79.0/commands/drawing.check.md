{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.check",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.check.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.check.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.check.json)

## Input JSON Schema

Check the open drawing, or one of its sheets. Read-only.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sheet ` | ` string ` | No | The sheet, by id or name (default: every sheet). |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Check the open drawing, or one of its sheets. Read-only.",
  "properties": {
    "sheet": {
      "description": "The sheet, by id or name (default: every sheet).",
      "type": "string"
    }
  },
  "title": "CheckParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.check\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` counts ` | ` array ` of ([` KindCount `](#output-json-schema-type-kindcount)) | Yes | Each kind found, with how many, in the schema's order. |  |
| ` coverage ` | ` array ` of ([` Coverage `](#output-json-schema-type-coverage)) | Yes | Each feature of the design, in timeline order. Not findings: a script reads the two apart. |  |
| ` coverage_counts ` | ` array ` of ([` StateCount `](#output-json-schema-type-statecount)) | Yes | Each state found, with how many, in the schema's order. |  |
| ` findings ` | ` array ` of ([` Finding `](#output-json-schema-type-finding)) | Yes | In sheet order, then by the record each names. |  |
| ` records ` | ` array ` of ([` SheetRecords `](#output-json-schema-type-sheetrecords)) | Yes | Each sheet checked, in sheet order, with what it holds of the record limit. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` sheet ` | ` string \| null ` | No | The sheet checked, by id, when the request named one. |  |


### Structure: ` counts `

- ` Array item ` — [` KindCount `](#output-json-schema-type-kindcount)

### Structure: ` coverage `

- ` Array item ` — [` Coverage `](#output-json-schema-type-coverage)

### Structure: ` coverage_counts `

- ` Array item ` — [` StateCount `](#output-json-schema-type-statecount)

### Structure: ` findings `

- ` Array item ` — [` Finding `](#output-json-schema-type-finding)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` records `

- ` Array item ` — [` SheetRecords `](#output-json-schema-type-sheetrecords)

### Referenced types

#### Output JSON Schema type CheckedKind

` string ` \| ` "symbol" ` \| ` "title_block" ` \| ` "view_label" `

What kind of record a finding names.

- ` oneOf 1 ` — ` string `: enum: ` ["view", "sketch", "fill", "dimension", "centre_line", "centre_mark", "balloon", "note", "table", "image", "revision_tag", "feature_frame", "datum_feature", "weld_annotation"] `
- ` oneOf 2 ` — ` "symbol" `: A placed symbol: its id is the placement's.
- ` oneOf 3 ` — ` "title_block" `: A sheet's title block: its id is the sheet's.
- ` oneOf 4 ` — ` "view_label" `: A view's label: its id is the view's.

#### Output JSON Schema type CheckedObject

` object `

The record a finding names.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes |  |  |
| ` kind ` | [` CheckedKind `](#output-json-schema-type-checkedkind) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Coverage

` object `

One feature of the design, and whether the drawing dimensions or notes it. This is coverage: a dimension or a note points at it, not that it is fully dimensioned.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name in the timeline. |  |
| ` state ` | [` CoverageState `](#output-json-schema-type-coveragestate) | Yes |  |  |
| ` by ` | ` array ` of ([` CheckedObject `](#output-json-schema-type-checkedobject)) | No | The dimensions and notes that point at a face it made. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` why ` | ` string \| null ` | No | Why it is unknown or not applicable, in words. |  |


#### Output JSON Schema type CoverageState

` "covered" ` \| ` "not_covered" ` \| ` "unknown" ` \| ` "not_applicable" `

Whether the drawing dimensions or notes a feature. A closed list, as \[\`FindingKind\`\] is.

- ` oneOf 1 ` — ` "covered" `: A dimension or note points at a face it made.
- ` oneOf 2 ` — ` "not_covered" `: It made a face a view draws, named from exact history, and nothing points at one.
- ` oneOf 3 ` — ` "unknown" `: The faces it made that a view draws aren't named from exact history.
- ` oneOf 4 ` — ` "not_applicable" `: It makes no face a view draws, or it is suppressed or rolled back.

#### Output JSON Schema type Finding

` object `

One thing that makes the drawing wrong or incomplete.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | [` FindingKind `](#output-json-schema-type-findingkind) | Yes |  |  |
| ` object ` | [` CheckedObject `](#output-json-schema-type-checkedobject) | Yes |  |  |
| ` sheet ` | ` string ` | Yes | The sheet it is on, by id. |  |
| ` why ` | ` string ` | Yes | Why, in words. |  |
| ` cell ` | ` string \| null ` | No | A title block finding's cell, by name. |  |
| ` field ` | ` string \| null ` | No | An empty field, as \`source.key\` (\`component.part\_number\`). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` item ` | ` string \| null ` | No | A parts list row, by item (\`1.2\`). |  |


#### Output JSON Schema type FindingKind

` "lost" ` \| ` "ambiguous" ` \| ` "unmeasurable" ` \| ` "suppressed" ` \| ` "failed" ` \| ` "overridden" ` \| ` "out_of_date" ` \| ` "nothing_shown" ` \| ` "empty_field" ` \| ` "text_too_long" ` \| ` "not_ballooned" ` \| ` "outside_sheet" ` \| ` "overlapping_tables" ` \| ` "overlapping_views" ` \| ` "missing_datum" ` \| ` "invalid_frame" ` \| ` "duplicate_datum" ` \| ` "other_configuration" `

What a finding is. A closed list: a new kind is a change of this schema, so a script can rely on the set.

- ` oneOf 1 ` — ` "lost" `: A dimension, balloon, note or placed symbol whose reference isn't found.
- ` oneOf 2 ` — ` "ambiguous" `: One whose reference is found more than once.
- ` oneOf 3 ` — ` "unmeasurable" `: A dimension whose references are found but can't be measured.
- ` oneOf 4 ` — ` "suppressed" `: One whose reference is on a suppressed feature.
- ` oneOf 5 ` — ` "failed" `: A dimension, centre annotation or view that can't be worked out, a flat pattern view that leaves its perforations' holes out, a cut body a section view draws unhatched, a table the sheet doesn't draw, or a refused sheet note.
- ` oneOf 6 ` — ` "overridden" `: A dimension whose text hides its value, or a title block cell whose typed text hides one.
- ` oneOf 7 ` — ` "out_of_date" `: A view or dimension the sheet shows as it last was.
- ` oneOf 8 ` — ` "nothing_shown" `: A view with nothing to measure.
- ` oneOf 9 ` — ` "empty_field" `: A title block's field with no value, or a placed symbol's.
- ` oneOf 10 ` — ` "text_too_long" `: A title block cell whose text is too long for it, even in the smallest letters: it prints smaller than those, or cut in a drawing an older release saved.
- ` oneOf 11 ` — ` "not_ballooned" `: A parts list row no balloon points at.
- ` oneOf 12 ` — ` "outside_sheet" `: A view outside its sheet's drawing space or over its title block, a table that reaches past that space, or another object off the paper.
- ` oneOf 13 ` — ` "overlapping_tables" `: A balloon, note or placed symbol drawn over a parts list.
- ` oneOf 14 ` — ` "overlapping_views" `: A view whose boundary shares paper area with another view on its sheet, or a dimension, note, placed symbol or parts list drawn over a view.
- ` oneOf 15 ` — ` "missing_datum" `: A feature control frame naming a datum letter no datum feature on the drawing has.
- ` oneOf 16 ` — ` "invalid_frame" `: A feature control frame whose grammar the drawing's standard or its pick refuses.
- ` oneOf 17 ` — ` "duplicate_datum" `: A datum feature whose letters another datum feature has too.
- ` oneOf 18 ` — ` "other_configuration" `: A title block's mass or material, or a parts list's quantity, mass or material, that is the active configuration's while every view on the sheet shows another one, where it differs.

#### Output JSON Schema type KindCount

` object `

How many findings there are of one kind.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` kind ` | [` FindingKind `](#output-json-schema-type-findingkind) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SheetRecords

` object `

What one sheet holds of a paper scene's record limit: an export refuses a sheet over it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` limit ` | ` integer ` | Yes | The most a sheet holds. | minimum: ` 0 `; format: ` "uint" ` |
| ` records ` | ` integer ` | Yes | The records of everything drawn on it: views, dimensions, notes, tables, the border, the text's fonts. | minimum: ` 0 `; format: ` "uint" ` |
| ` sheet ` | ` string ` | Yes | The sheet, by id. |  |
| ` views ` | ` array ` of ([` ViewRecords `](#output-json-schema-type-viewrecords)) | Yes | Each view with lines, in id order. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StateCount

` object `

How many features are in one state.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` state ` | [` CoverageState `](#output-json-schema-type-coveragestate) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ViewRecords

` object `

What one view's lines count toward its sheet's record limit.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` records ` | ` integer ` | Yes | The records its lines count, whether they are on the sheet or were refused at the limit. | minimum: ` 0 `; format: ` "uint" ` |
| ` view ` | ` string ` | Yes | The view, by id. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CheckedKind": {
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
    },
    "CheckedObject": {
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
    },
    "Coverage": {
      "description": "One feature of the design, and whether the drawing dimensions or notes it. This is coverage:\na dimension or a note points at it, not that it is fully dimensioned.",
      "properties": {
        "by": {
          "description": "The dimensions and notes that point at a face it made.",
          "items": {
            "$ref": "#/$defs/CheckedObject"
          },
          "type": "array"
        },
        "feature": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "Its name in the timeline.",
          "type": "string"
        },
        "state": {
          "$ref": "#/$defs/CoverageState"
        },
        "why": {
          "description": "Why it is unknown or not applicable, in words.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "feature",
        "name",
        "state"
      ],
      "type": "object"
    },
    "CoverageState": {
      "description": "Whether the drawing dimensions or notes a feature. A closed list, as [`FindingKind`] is.",
      "oneOf": [
        {
          "const": "covered",
          "description": "A dimension or note points at a face it made.",
          "type": "string"
        },
        {
          "const": "not_covered",
          "description": "It made a face a view draws, named from exact history, and nothing points at one.",
          "type": "string"
        },
        {
          "const": "unknown",
          "description": "The faces it made that a view draws aren't named from exact history.",
          "type": "string"
        },
        {
          "const": "not_applicable",
          "description": "It makes no face a view draws, or it is suppressed or rolled back.",
          "type": "string"
        }
      ]
    },
    "Finding": {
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
    },
    "FindingKind": {
      "description": "What a finding is. A closed list: a new kind is a change of this schema, so a script can rely\non the set.",
      "oneOf": [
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
          "description": "A dimension, centre annotation or view that can't be worked out, a flat pattern view that leaves its\nperforations' holes out, a cut body a section view draws unhatched, a table the sheet doesn't draw, or a refused sheet note.",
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
          "const": "text_too_long",
          "description": "A title block cell whose text is too long for it, even in the smallest letters: it prints smaller than\nthose, or cut in a drawing an older release saved.",
          "type": "string"
        },
        {
          "const": "not_ballooned",
          "description": "A parts list row no balloon points at.",
          "type": "string"
        },
        {
          "const": "outside_sheet",
          "description": "A view outside its sheet's drawing space or over its title block, a table that reaches past\nthat space, or another object off the paper.",
          "type": "string"
        },
        {
          "const": "overlapping_tables",
          "description": "A balloon, note or placed symbol drawn over a parts list.",
          "type": "string"
        },
        {
          "const": "overlapping_views",
          "description": "A view whose boundary shares paper area with another view on its sheet, or a dimension, note,\nplaced symbol or parts list drawn over a view.",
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
        },
        {
          "const": "other_configuration",
          "description": "A title block's mass or material, or a parts list's quantity, mass or material, that is the active\nconfiguration's while every view on the sheet shows another one, where it differs.",
          "type": "string"
        }
      ]
    },
    "KindCount": {
      "description": "How many findings there are of one kind.",
      "properties": {
        "count": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "$ref": "#/$defs/FindingKind"
        }
      },
      "required": [
        "kind",
        "count"
      ],
      "type": "object"
    },
    "SheetRecords": {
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
    },
    "StateCount": {
      "description": "How many features are in one state.",
      "properties": {
        "count": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "state": {
          "$ref": "#/$defs/CoverageState"
        }
      },
      "required": [
        "state",
        "count"
      ],
      "type": "object"
    },
    "ViewRecords": {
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
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.check` returns.",
  "properties": {
    "counts": {
      "description": "Each kind found, with how many, in the schema's order.",
      "items": {
        "$ref": "#/$defs/KindCount"
      },
      "type": "array"
    },
    "coverage": {
      "description": "Each feature of the design, in timeline order. Not findings: a script reads the two apart.",
      "items": {
        "$ref": "#/$defs/Coverage"
      },
      "type": "array"
    },
    "coverage_counts": {
      "description": "Each state found, with how many, in the schema's order.",
      "items": {
        "$ref": "#/$defs/StateCount"
      },
      "type": "array"
    },
    "findings": {
      "description": "In sheet order, then by the record each names.",
      "items": {
        "$ref": "#/$defs/Finding"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "records": {
      "description": "Each sheet checked, in sheet order, with what it holds of the record limit.",
      "items": {
        "$ref": "#/$defs/SheetRecords"
      },
      "type": "array"
    },
    "sheet": {
      "description": "The sheet checked, by id, when the request named one.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "findings",
    "counts",
    "coverage",
    "coverage_counts",
    "records"
  ],
  "title": "CheckResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sheet?: id or name (default: every sheet) → {sheet?, findings: [{kind, sheet, object: {kind: view|sketch|fill|dimension|centre_line|centre_mark|balloon|note|symbol|table|image|title_block|view_label|revision_tag|feature_frame|datum_feature|weld_annotation, id}, cell?, field?, item?, why}], counts: [{kind, count}], coverage: [{feature, name, state, by?: [{kind: dimension|note, id}], why?}], coverage_counts: [{state, count}], records: [{sheet, records, limit, views: [{view, records}]}]}: what makes the drawing wrong or incomplete, in sheet order, then by the record each names. kind is one of a closed list: lost, ambiguous, unmeasurable, suppressed, failed (a dimension, balloon, note or placed symbol whose reference isn't found as one thing, can't be measured, or depends on a suppressed or failed feature; failed is also a view, centre annotation, feature control frame, datum feature or weld annotation that can't be drawn, a flat pattern view that leaves its perforations' holes out, a shaded view whose part failed to tessellate, a section view whose cutting line no longer crosses its parts, or a refused sheet note; an automatic centre mark failure names its view, and so does a cut body that a section view draws unhatched), overridden (a dimension whose text is typed over its value, or a title block cell whose typed text hides a value), out_of_date (a view, a dimension, balloon or note on a view, or a sketch or fill on the sheet, that a deferred drawing shows as it last was), nothing_shown (a view with nothing to measure), empty_field (a title block field with no value, as source.key; a revision field only once the drawing has a revision row; a cell whose typed text fills it is none; or a placed symbol's, each once, a prompt it doesn't answer as prompt.key), text_too_long (a title block cell whose text is too long for it, so its letters are below the least size), not_ballooned (a row of a parts list on the sheet that no balloon points at, by item), outside_sheet (a view or an automatically placed view label outside the drawing space or over the title block; other objects off the paper), overlapping_views (a view whose boundary shares paper area with another view on the same sheet, or a dimension drawn over another view than its own, its lines passing inside that view's boundary or its texts sharing area with it, or a note or placed symbol whose text, or a parts list whose outline, has a view's lines or fills in it, the note's or symbol's own view included: a note's leader, a symbol's lines, a view's blank paper and a view shaded without its edges don't count; why lists the views' ids in numeric order; edge and corner contact is allowed), overlapping_tables (a balloon with its circle or leader inside a parts list's outline, or a note or placed symbol whose text lies on a line or a text of a parts list, or whose lines or fills run through a text of one: a note or symbol on the blank paper of a cell doesn't count; why lists the parts lists' ids in numeric order), missing_datum (a feature control frame naming a datum letter no datum feature has), invalid_frame (a frame whose grammar the drawing's GD&T standard or its pick refuses), duplicate_datum (a datum feature whose letters another has too), other_configuration (a title block cell showing a mass or material, or a parts list showing a quantity, mass or material, that is the active configuration's, while every view on the sheet shows another configuration, where it differs: why gives both values; a parts list once, by its first such row); a frame, datum feature or weld annotation's lost or ambiguous reference is lost or ambiguous as a dimension's is. coverage lists each feature of the design in timeline order, apart from the findings: covered (a dimension or note points at a face it made: an edge covers the latest feature among the faces it separates, a corner the latest among its edges' faces, a pattern's copy the pattern; by lists them), not_covered (a view draws a face it made, named from exact history, and nothing points at it), unknown (the faces a view draws of it aren't named from exact history), not_applicable (it is suppressed or rolled back, only reference parts draw it, or no view draws a face it made: a sketch, a plane). Coverage says a dimension or a note points at a feature, not that it is fully dimensioned. With sheet, the findings and the coverage are of that sheet only, and sheet echoes its id. The sheet is read as an export reads it: a deferred drawing is checked as it shows the model, with what it shows as it last was listed. Read-only: nothing is drawn or saved, and the same drawing always gives the same answer.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.check",
  "label": "Check Drawing",
  "panel": "",
  "params": "sheet?: id or name (default: every sheet) → {sheet?, findings: [{kind, sheet, object: {kind: view|sketch|fill|dimension|centre_line|centre_mark|balloon|note|symbol|table|image|title_block|view_label|revision_tag|feature_frame|datum_feature|weld_annotation, id}, cell?, field?, item?, why}], counts: [{kind, count}], coverage: [{feature, name, state, by?: [{kind: dimension|note, id}], why?}], coverage_counts: [{state, count}], records: [{sheet, records, limit, views: [{view, records}]}]}: what makes the drawing wrong or incomplete, in sheet order, then by the record each names. kind is one of a closed list: lost, ambiguous, unmeasurable, suppressed, failed (a dimension, balloon, note or placed symbol whose reference isn't found as one thing, can't be measured, or depends on a suppressed or failed feature; failed is also a view, centre annotation, feature control frame, datum feature or weld annotation that can't be drawn, a flat pattern view that leaves its perforations' holes out, a shaded view whose part failed to tessellate, a section view whose cutting line no longer crosses its parts, or a refused sheet note; an automatic centre mark failure names its view, and so does a cut body that a section view draws unhatched), overridden (a dimension whose text is typed over its value, or a title block cell whose typed text hides a value), out_of_date (a view, a dimension, balloon or note on a view, or a sketch or fill on the sheet, that a deferred drawing shows as it last was), nothing_shown (a view with nothing to measure), empty_field (a title block field with no value, as source.key; a revision field only once the drawing has a revision row; a cell whose typed text fills it is none; or a placed symbol's, each once, a prompt it doesn't answer as prompt.key), text_too_long (a title block cell whose text is too long for it, so its letters are below the least size), not_ballooned (a row of a parts list on the sheet that no balloon points at, by item), outside_sheet (a view or an automatically placed view label outside the drawing space or over the title block; other objects off the paper), overlapping_views (a view whose boundary shares paper area with another view on the same sheet, or a dimension drawn over another view than its own, its lines passing inside that view's boundary or its texts sharing area with it, or a note or placed symbol whose text, or a parts list whose outline, has a view's lines or fills in it, the note's or symbol's own view included: a note's leader, a symbol's lines, a view's blank paper and a view shaded without its edges don't count; why lists the views' ids in numeric order; edge and corner contact is allowed), overlapping_tables (a balloon with its circle or leader inside a parts list's outline, or a note or placed symbol whose text lies on a line or a text of a parts list, or whose lines or fills run through a text of one: a note or symbol on the blank paper of a cell doesn't count; why lists the parts lists' ids in numeric order), missing_datum (a feature control frame naming a datum letter no datum feature has), invalid_frame (a frame whose grammar the drawing's GD&T standard or its pick refuses), duplicate_datum (a datum feature whose letters another has too), other_configuration (a title block cell showing a mass or material, or a parts list showing a quantity, mass or material, that is the active configuration's, while every view on the sheet shows another configuration, where it differs: why gives both values; a parts list once, by its first such row); a frame, datum feature or weld annotation's lost or ambiguous reference is lost or ambiguous as a dimension's is. coverage lists each feature of the design in timeline order, apart from the findings: covered (a dimension or note points at a face it made: an edge covers the latest feature among the faces it separates, a corner the latest among its edges' faces, a pattern's copy the pattern; by lists them), not_covered (a view draws a face it made, named from exact history, and nothing points at it), unknown (the faces a view draws of it aren't named from exact history), not_applicable (it is suppressed or rolled back, only reference parts draw it, or no view draws a face it made: a sketch, a plane). Coverage says a dimension or a note points at a feature, not that it is fully dimensioned. With sheet, the findings and the coverage are of that sheet only, and sheet echoes its id. The sheet is read as an export reads it: a deferred drawing is checked as it shows the model, with what it shows as it last was listed. Read-only: nothing is drawn or saved, and the same drawing always gives the same answer.",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | metadata changed | output: modified |
| 0.75.0 | metadata changed | output: modified |
| 0.74.0 | metadata changed | output: modified |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | metadata changed | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | output: modified |
| 0.54.1 | metadata changed | output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | output: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
