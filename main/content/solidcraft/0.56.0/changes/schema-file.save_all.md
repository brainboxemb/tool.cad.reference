{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "file.save_all — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-file.save_all.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/file.save_all.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Save every open design that has unsaved changes and a writable file.",
    "title": "SaveAllParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "SaveAllSkipped": {
        "description": "A dirty open design skipped by `file.save_all`.",
        "properties": {
          "document_id": {
            "description": "The design's id (`document_id`).",
            "type": "string"
          },
          "error": {
            "description": "Error detail when `reason` is `error`.",
            "type": [
              "string",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "name": {
            "description": "The design's name.",
            "type": "string"
          },
          "path": {
            "description": "The design's file path, when it has one within the caller's allowed folders.",
            "type": [
              "string",
              "null"
            ]
          },
          "reason": {
            "description": "Why it was not saved: `untitled`, `read_only`, `changed_on_disk`, `active_form`,\n`uncaptured_position`, `outside_allowed_paths`, `refreshing`, `busy`, or `error`.",
            "type": "string"
          }
        },
        "required": [
          "document_id",
          "name",
          "reason"
        ],
        "type": "object"
      },
      "SaveResult": {
        "description": "What `file.save` and `file.save_as` return.",
        "properties": {
          "bytes": {
            "description": "Its size in bytes.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "cache_not_saved": {
            "description": "A requested model cache was omitted and the next open will rebuild the design (#18815).\nAbsent when the cache was included, disabled, or the format does not support it.",
            "type": [
              "string",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "kept_format": {
            "description": "A file a newer SolidCraft saved: the format number it keeps.",
            "type": [
              "string",
              "null"
            ]
          },
          "name": {
            "description": "The design's name once saved (a design with no name of its own takes the file's).",
            "type": "string"
          },
          "not_kept": {
            "description": "A newer file: what could not be kept, one item each, when something could not.",
            "items": {
              "type": "string"
            },
            "type": [
              "array",
              "null"
            ]
          },
          "param_warnings": {
            "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "path": {
            "description": "The file written.",
            "type": "string"
          },
          "signature": {
            "anyOf": [
              {
                "$ref": "#/$defs/SignedSave"
              },
              {
                "type": "null"
              }
            ],
            "description": "With `sign: true`: who signed the file that was written."
          },
          "warnings": {
            "description": "Save notices shown in the desktop app, including an omitted model cache.",
            "items": {
              "type": "string"
            },
            "type": [
              "array",
              "null"
            ]
          }
        },
        "required": [
          "path",
          "bytes",
          "name"
        ],
        "type": "object"
      },
      "SignedSave": {
        "description": "What a signed save put in the file.",
        "properties": {
          "fingerprint": {
            "description": "The fingerprint of the (sub)key that signed, uppercase hex.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "method": {
            "description": "The signature scheme: `gpg` for an OpenPGP record made by GnuPG.",
            "type": "string"
          },
          "user_id": {
            "description": "The primary user id of the signing key.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "method",
          "fingerprint"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `file.save_all` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "saved": {
        "description": "Files written, in tab order.",
        "items": {
          "$ref": "#/$defs/SaveResult"
        },
        "type": "array"
      },
      "saved_count": {
        "description": "Number of designs saved.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "skipped": {
        "description": "Dirty tabs that were skipped without writing.",
        "items": {
          "$ref": "#/$defs/SaveAllSkipped"
        },
        "type": "array"
      },
      "skipped_count": {
        "description": "Number of dirty designs skipped.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "saved",
      "saved_count",
      "skipped_count"
    ],
    "title": "SaveAllResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
