{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "timeline.use_rebuilt — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-timeline.use_rebuilt.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/timeline.use_rebuilt.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Show bodies kept as they were saved as this version of SolidCraft rebuilds them. When a design\nopens and a body comes out differently from the saved one, the saved one is kept by two features\n(`Remove <body>` and `<body> Saved Model`), and edits of earlier features do not show in it. This\ndeletes the two, as one undo step. A body a join keeps as one because it was saved so becomes\nthe separate bodies its pieces are.",
    "properties": {
      "bodies": {
        "default": null,
        "description": "The bodies, by name. Every body kept as it was saved when absent.",
        "items": {
          "type": "string"
        },
        "minItems": 1,
        "type": [
          "array",
          "null"
        ]
      }
    },
    "title": "TimelineUseRebuiltParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "FailingFeature": {
        "description": "A feature that worked before a change and now fails to build.",
        "properties": {
          "error": {
            "description": "Why it fails.",
            "type": "string"
          },
          "feature": {
            "description": "The feature's name.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          }
        },
        "required": [
          "feature",
          "error"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `timeline.use_rebuilt` returns.",
    "properties": {
      "bodies": {
        "description": "The bodies shown as rebuilt now.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "deleted": {
        "description": "The features that kept them as they were saved, deleted, by id.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "failing": {
        "description": "Later features that worked before and fail now. Absent when there are none.",
        "items": {
          "$ref": "#/$defs/FailingFeature"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "no_longer_built": {
        "description": "Saved bodies taken away with them, since the design no longer builds these.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "still_saved": {
        "description": "Bodies that are still kept as they were saved.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "bodies",
      "deleted"
    ],
    "title": "TimelineUseRebuiltResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
