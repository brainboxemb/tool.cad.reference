{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "weld.status — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-weld.status.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.status.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Where the design's welds stand with their parts as they are now: each found again by its picks'\nnames and built there. Read only: nothing is saved.",
    "properties": {
      "id": {
        "description": "One weld, by the identity weld.create returned; left out: every weld.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "title": "WeldStatusParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "WeldStatusEntry": {
        "description": "One weld's status.",
        "properties": {
          "faces": {
            "description": "ambiguous: the pieces it was split into (that part's face indices), offered to pick from.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "fits_mm": {
            "description": "no_longer_fits: that size's value, mm.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "id": {
            "description": "Weld identity.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "number": {
            "description": "Visible weld number, W1, W2, etc.",
            "type": "string"
          },
          "part": {
            "description": "ambiguous: the part whose face was split.",
            "type": [
              "string",
              "null"
            ]
          },
          "size": {
            "description": "no_longer_fits: the size that fits, its name among the weld's sizes (d, w, …).",
            "type": [
              "string",
              "null"
            ]
          },
          "status": {
            "$ref": "#/$defs/WeldStatusKind"
          },
          "why": {
            "description": "Why, in the builder's words: for every status but built.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "id",
          "number",
          "status"
        ],
        "type": "object"
      },
      "WeldStatusKind": {
        "description": "Built: where its picks' names are now. no_longer_fits: its picks are found but a size no longer\nfits. lost: a part, face or edge it was picked on is gone. ambiguous: a face it was picked on is\nsplit into pieces. failed: its picks are found but it does not build there. suppressed: a part,\nface or edge it was picked on is made by a suppressed or rolled back feature. weld.status only\nreports this: it builds each weld on a copy of the design and keeps no shape.",
        "enum": [
          "built",
          "no_longer_fits",
          "lost",
          "ambiguous",
          "failed",
          "suppressed"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "Each weld's status, in the design's order.",
    "properties": {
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
      "welds": {
        "items": {
          "$ref": "#/$defs/WeldStatusEntry"
        },
        "type": "array"
      }
    },
    "required": [
      "welds"
    ],
    "title": "WeldStatuses",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
