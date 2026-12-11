{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "file.send_to_app — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-file.send_to_app.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/file.send_to_app.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "StringList": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "type": "string"
            },
            "maxItems": 10000,
            "type": "array"
          }
        ],
        "description": "A name, or a list of names."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Send the open design, or some of its bodies, to an app the user added under Send to App.",
    "properties": {
      "bodies": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "The bodies to send, by name (not read for `sc`, which sends the whole design). Default: the\nselected bodies."
      },
      "copy_overwrite": {
        "description": "With `copy_to`: true keeps one file named after the design and replaces it each time.\nDefault: false.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "copy_to": {
        "description": "A folder to keep the file in instead of this user's send folder (made if missing): the file\nis named after the design with the next free `-v<N>`, and is never replaced. The reply has\n`version` and `copy`.",
        "type": [
          "string",
          "null"
        ]
      },
      "format": {
        "description": "The format to send, in any case: `3mf`, `3mf-tagged`, `step`, `stl` or `sc` (the SolidCraft\ndesign file, the whole design as a copy, never the file you have open). It must be one the\napp takes. Default: the app's default format.",
        "type": [
          "string",
          "null"
        ]
      },
      "name": {
        "description": "File name without extension, validated as for `file.send_to_slicer`. Default: the design\nname and a distinguishing code. `sc` always adds a fresh `-v<N>`; ignored with `copy_to`.",
        "type": [
          "string",
          "null"
        ]
      },
      "target": {
        "description": "The app, by its id or name from `file.apps`. A program path is refused: only an app the\nuser added can be started.",
        "type": "string"
      },
      "wait": {
        "description": "Milliseconds to wait for the app to end, 0 to 10000. An app that ends within that time has\nits exit code in the reply, and a non-zero one in `app_error`; one that is still running is\nleft running. Default: 0 (do not wait).",
        "format": "uint32",
        "maximum": 10000,
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "required": [
      "target"
    ],
    "title": "SendToAppParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `file.send_to_app` returns: the file that was written, and what happened when the app was\nstarted with it. The file is saved whether or not the app started.",
    "properties": {
      "app": {
        "description": "The app's name: it was started with the file.",
        "type": [
          "string",
          "null"
        ]
      },
      "app_error": {
        "description": "Why the app did not take the file: it would not start, or it ended with a non-zero code.",
        "type": [
          "string",
          "null"
        ]
      },
      "bytes": {
        "description": "Its size in bytes.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "command": {
        "description": "The command that was started (or would have been, when it did not start), with its real\nvalues: the program, then each argument as it was handed over. No shell reads it.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "copy": {
        "description": "With `copy_to`: the file is the user's kept copy.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "exit_code": {
        "description": "With `wait`: the app's exit code, when it ended with one.",
        "format": "int32",
        "type": [
          "integer",
          "null"
        ]
      },
      "exited": {
        "description": "With `wait`: true when the app ended within the wait.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "format": {
        "description": "The format written: `3mf`, `stl`, `step` or `sc`.",
        "type": "string"
      },
      "numbered": {
        "description": "The file name had to be numbered because the name was in use.",
        "type": [
          "boolean",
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
      "pid": {
        "description": "The process id of the app as started.",
        "format": "uint32",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "print_faces": {
        "description": "The bodies written laid on their print face.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "stl_fallback": {
        "description": "A 3MF was asked for and could not be written, so the file is an STL.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "version": {
        "description": "With `copy_to` (without `copy_overwrite`), and for `sc`: the `-v<N>` of the file.",
        "format": "uint32",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "warnings": {
        "description": "Warnings of the export.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "path",
      "bytes",
      "format"
    ],
    "title": "SendToAppResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
