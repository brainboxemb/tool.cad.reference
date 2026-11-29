{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.check.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.check.md)

## Native metadata

```json
{
  "input": {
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
  },
  "output": {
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
      },
      "CheckedObject": {
        "description": "The record a finding names.",
        "properties": {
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
      },
      "KindCount": {
        "description": "How many findings there are of one kind.",
        "properties": {
          "count": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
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
      "StateCount": {
        "description": "How many features are in one state.",
        "properties": {
          "count": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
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
      "param_warnings": {
        "items": {
          "type": "string"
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
      "coverage_counts"
    ],
    "title": "CheckResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
