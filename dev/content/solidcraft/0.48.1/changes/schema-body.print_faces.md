{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "body.print_faces — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-body.print_faces.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/body.print_faces.md)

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
    "description": "Say whether bodies have a print face (`body.print_face`), without changing anything.\nRead-only.",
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
        "description": "The bodies to check: a name or a list of names. Default: every body of the design."
      }
    },
    "title": "PrintFacesParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "BodyPrintFace": {
        "description": "One body's print face.",
        "properties": {
          "body": {
            "description": "The body.",
            "type": "string"
          },
          "face": {
            "description": "The persistent name of the face marked as its print face. Absent for `none`.",
            "type": [
              "string",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "problem": {
            "description": "For `lost` only: why the face can't be found.",
            "type": [
              "string",
              "null"
            ]
          },
          "status": {
            "$ref": "#/$defs/PrintFaceStatus",
            "description": "Whether it has a print face."
          }
        },
        "required": [
          "body",
          "status"
        ],
        "type": "object"
      },
      "PrintFaceStatus": {
        "description": "Whether a body has a print face.",
        "oneOf": [
          {
            "const": "set",
            "description": "It has a print face, and the face is still there and flat: an export lays the body on it.",
            "type": "string"
          },
          {
            "const": "none",
            "description": "It has no print face: an export writes it as it lies.",
            "type": "string"
          },
          {
            "const": "lost",
            "description": "It has one, but the face was cut away or is no longer flat: an export writes the body as\nit lies and warns.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `body.print_faces` returns.",
    "properties": {
      "all_set": {
        "description": "True when at least one body was checked and every one has the status `set`.",
        "type": "boolean"
      },
      "bodies": {
        "description": "Each body checked, in the order asked for (the design's order by default).",
        "items": {
          "$ref": "#/$defs/BodyPrintFace"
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
      "bodies",
      "all_set"
    ],
    "title": "PrintFacesResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
