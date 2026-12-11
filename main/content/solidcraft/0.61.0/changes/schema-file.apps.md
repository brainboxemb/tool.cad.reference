{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "file.apps — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-file.apps.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/file.apps.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`file.apps` takes no parameters.",
    "title": "AppsParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "AppInfo": {
        "description": "One app the user added.",
        "properties": {
          "args": {
            "description": "The argument template: `{file}`, `{name}`, `{dir}` and `{format}` are replaced inside an argument.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "default_format": {
            "description": "The format sent when none is asked for.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "formats": {
            "description": "The formats it takes.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "found": {
            "description": "Whether the program was found on this computer and can be started.",
            "type": "boolean"
          },
          "id": {
            "description": "What `file.send_to_app` takes as `target`.",
            "type": "string"
          },
          "kind": {
            "description": "`app`: the kind of target (a slicer is listed by `file.slicers`).",
            "type": "string"
          },
          "name": {
            "description": "The name shown to the user.",
            "type": "string"
          },
          "program": {
            "description": "The program that is started, as the user chose it.",
            "type": "string"
          }
        },
        "required": [
          "id",
          "name",
          "kind",
          "program",
          "args",
          "formats",
          "default_format",
          "found"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `file.apps` returns: the apps the user added, in the order they are listed (empty in the\nbrowser).",
    "properties": {
      "apps": {
        "description": "The apps.",
        "items": {
          "$ref": "#/$defs/AppInfo"
        },
        "type": "array"
      },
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
      }
    },
    "required": [
      "apps"
    ],
    "title": "AppsResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
