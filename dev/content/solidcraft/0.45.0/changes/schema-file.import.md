{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "file.import — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-file.import.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/file.import.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "OpenPath": {
        "description": "A file path: text with a character that is not white space, under 4096 bytes long (the schema's maxLength counts characters).",
        "maxLength": 4095,
        "minLength": 1,
        "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Open a file with an installed importer plugin, as a new, unsaved design. Never opens a dialog.",
    "properties": {
      "format": {
        "default": null,
        "description": "The importer, as `plugin_id.entry` (see `plugin.list`'s `importers`). Default: the one that\nclaims the file's extension.",
        "type": [
          "string",
          "null"
        ]
      },
      "named": {
        "default": false,
        "description": "Called as the importer's tool: a missing grant comes back naming the plugin, the grant and\nhow to approve it.",
        "type": "boolean"
      },
      "options": {
        "default": {},
        "description": "The importer's declared options. Default: its defaults."
      },
      "path": {
        "$ref": "#/$defs/OpenPath",
        "description": "The file to import; subject to the caller's file scope."
      }
    },
    "required": [
      "path"
    ],
    "title": "ImportParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "LossItem": {
        "additionalProperties": false,
        "description": "One thing an importer could not carry over as it was.",
        "properties": {
          "code": {
            "description": "The importer's stable code for this kind of loss, for bug reports. Shown under Details.",
            "type": "string"
          },
          "message": {
            "type": "string"
          },
          "severity": {
            "$ref": "#/$defs/LossSeverity"
          },
          "subject": {
            "default": "",
            "description": "What it is about: a feature, body or part name. May be empty.",
            "type": "string"
          },
          "title": {
            "description": "What kind of loss it is, in the user's words, the same for every item of that kind\n(\"Parts of the file kept as they are\"): the host shows one line per title with its count.\nMay be empty; the item then stands on its own.",
            "type": "string"
          }
        },
        "required": [
          "severity",
          "subject",
          "message"
        ],
        "type": "object"
      },
      "LossReport": {
        "additionalProperties": false,
        "description": "What an importer returns besides the design: what it could not carry over. The host shows\nthe summary and items to the user; `details` is the importer's own data, kept for programs.",
        "properties": {
          "details": true,
          "items": {
            "default": [],
            "items": {
              "$ref": "#/$defs/LossItem"
            },
            "type": "array"
          },
          "summary": {
            "default": "",
            "type": "string"
          }
        },
        "required": [
          "summary",
          "items"
        ],
        "type": "object"
      },
      "LossSeverity": {
        "description": "How bad one loss is: kept with a note, carried over in a lesser form, or left out.",
        "enum": [
          "info",
          "degraded",
          "dropped"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What an importer made: the new design, and what it could not carry over.",
    "properties": {
      "bodies": {
        "description": "How many bodies it has.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "errors": {
        "description": "How many of them failed to evaluate.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "features": {
        "description": "How many features the design has.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "format": {
        "description": "The importer that read it, as `plugin_id.entry`.",
        "type": "string"
      },
      "loss_report": {
        "$ref": "#/$defs/LossReport",
        "description": "What could not be carried over: a summary and one item per loss."
      },
      "name": {
        "description": "The new design's name.",
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "path": {
        "description": "The file imported.",
        "type": "string"
      },
      "plugin": {
        "description": "That importer plugin's name.",
        "type": "string"
      }
    },
    "required": [
      "path",
      "format",
      "plugin",
      "name",
      "features",
      "errors",
      "bodies",
      "loss_report"
    ],
    "title": "ImportedDesign",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
