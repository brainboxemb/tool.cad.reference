{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.update_references — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-sketch.update_references.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.update_references.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "SketchKey": {
        "description": "A sketch's feature id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Read each reference where its source is now, solve and store the sketch, and rebuild what\nfollows it.",
    "properties": {
      "capture": {
        "default": null,
        "description": "First capture the uncaptured moves of the occurrence placements the references read.\nDefault: false.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "files": {
        "default": null,
        "description": "First update linked designs, one component at a time; a component whose file can't be\nread keeps its bodies and is reported unavailable. Default: false.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "sketch": {
        "anyOf": [
          {
            "$ref": "#/$defs/SketchKey"
          },
          {
            "type": "null"
          }
        ],
        "description": "The sketch. Default: the sketch being edited, else every sketch with references."
      }
    },
    "title": "UpdateReferencesParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "FailedFeature": {
        "description": "A feature after the updated sketches that failed to rebuild.",
        "properties": {
          "error": {
            "type": "string"
          },
          "feature": {
            "description": "The feature's id.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "name": {
            "type": "string"
          }
        },
        "required": [
          "feature",
          "name",
          "error"
        ],
        "type": "object"
      },
      "FilesUpdate": {
        "description": "What updating linked designs did.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "unavailable": {
            "items": {
              "$ref": "#/$defs/UnavailableFile"
            },
            "type": "array"
          },
          "unchanged": {
            "description": "The ones it found unchanged, by name.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "updated": {
            "description": "The linked components `component.update_links` updated, by name.",
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "updated",
          "unchanged",
          "unavailable"
        ],
        "type": "object"
      },
      "LinkUpdate": {
        "anyOf": [
          {
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "link": {
                "description": "The link's id.",
                "type": "string"
              },
              "sketch": {
                "description": "The sketch's feature id.",
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              },
              "source": {
                "description": "The source, in words.",
                "type": "string"
              },
              "status": {
                "description": "`changed`, `unchanged`, `frozen` or `lost`.",
                "type": "string"
              }
            },
            "required": [
              "sketch",
              "link",
              "source",
              "status"
            ],
            "type": "object"
          },
          {
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "sketch": {
                "description": "The sketch's feature id.",
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              },
              "warnings": {
                "description": "What updating its references reported.",
                "items": {
                  "type": "string"
                },
                "type": "array"
              }
            },
            "required": [
              "sketch",
              "warnings"
            ],
            "type": "object"
          }
        ],
        "description": "One entry of what `sketch.update_references` did: a link and how it went, or a sketch's\nwarnings."
      },
      "UnavailableFile": {
        "description": "A linked component whose design file couldn't be read.",
        "properties": {
          "component": {
            "description": "The component's id.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "error": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          }
        },
        "required": [
          "component",
          "error"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.update_references` returns.",
    "properties": {
      "captured": {
        "description": "The occurrences whose moves were captured (with `capture`).",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "failed": {
        "items": {
          "$ref": "#/$defs/FailedFeature"
        },
        "type": "array"
      },
      "files": {
        "anyOf": [
          {
            "$ref": "#/$defs/FilesUpdate"
          },
          {
            "type": "null"
          }
        ],
        "description": "What updating linked designs did (with `files`), else `null`."
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "links": {
        "items": {
          "$ref": "#/$defs/LinkUpdate"
        },
        "type": "array"
      },
      "ok": {
        "description": "Nothing failed, no reference is lost and every linked design could be read.",
        "type": "boolean"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "links",
      "captured",
      "files",
      "failed",
      "ok"
    ],
    "title": "UpdateReferencesResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
