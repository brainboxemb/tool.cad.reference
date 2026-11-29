{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "plugin.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-plugin.check.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/plugin.check.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Check a plugin package without running it: what Install and a call would check.",
    "properties": {
      "path": {
        "description": "A package folder (`plugin.json` and its component; its `tests` folder is left out) or a\nplugin `.zip`; subject to the caller's file scope.",
        "type": "string"
      }
    },
    "required": [
      "path"
    ],
    "title": "CheckParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "CheckProblem": {
        "description": "One thing wrong with a package, and how to fix it.",
        "properties": {
          "field": {
            "description": "The manifest field (`runtime.limits.fuel`), `plugin.json`, `package` or `component`.",
            "type": "string"
          },
          "fix": {
            "description": "What to change.",
            "type": "string"
          },
          "problem": {
            "description": "What is wrong, as the app says it when it refuses the package.",
            "type": "string"
          },
          "severity": {
            "$ref": "#/$defs/Severity"
          }
        },
        "required": [
          "severity",
          "field",
          "problem",
          "fix"
        ],
        "type": "object"
      },
      "Effect": {
        "oneOf": [
          {
            "const": "read",
            "description": "Reads the open design and changes nothing.",
            "type": "string"
          },
          {
            "const": "edit",
            "description": "Changes the open design.",
            "type": "string"
          },
          {
            "const": "open",
            "description": "Opens a file as a new design and leaves the open one as it is: every importer's effect.",
            "type": "string"
          }
        ]
      },
      "Entry": {
        "properties": {
          "effect": {
            "$ref": "#/$defs/Effect"
          },
          "extensions": {
            "description": "The file extensions an importer claims: lowercase, without the dot. Empty for a command.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "input_schema": true,
          "kind": {
            "$ref": "#/$defs/EntryKind"
          },
          "name": {
            "type": "string"
          },
          "slots": {
            "items": {
              "$ref": "#/$defs/UiSlot"
            },
            "type": "array"
          }
        },
        "required": [
          "name",
          "kind",
          "extensions",
          "effect",
          "input_schema",
          "slots"
        ],
        "type": "object"
      },
      "EntryKind": {
        "description": "What an entry is: a command the plugin runs on the open design, or an importer that turns a\nfile of a claimed extension into a new design.",
        "enum": [
          "command",
          "importer"
        ],
        "type": "string"
      },
      "Severity": {
        "description": "How bad a problem is: an error stops the plugin installing or running; a warning does not.",
        "enum": [
          "error",
          "warning"
        ],
        "type": "string"
      },
      "UiSlot": {
        "description": "Apps decide which named slots exist. Plugins only declare placement preferences.",
        "oneOf": [
          {
            "additionalProperties": false,
            "properties": {
              "kind": {
                "const": "menu",
                "type": "string"
              },
              "name": {
                "type": "string"
              }
            },
            "required": [
              "kind",
              "name"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "kind": {
                "const": "ribbon",
                "type": "string"
              },
              "name": {
                "type": "string"
              }
            },
            "required": [
              "kind",
              "name"
            ],
            "type": "object"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "approval": {
        "description": "SHA-256 of the exact manifest and component, as `plugin.inspect` and `plugin.install` report it.",
        "type": [
          "string",
          "null"
        ]
      },
      "entries": {
        "description": "The entries it declares.",
        "items": {
          "$ref": "#/$defs/Entry"
        },
        "type": "array"
      },
      "id": {
        "type": [
          "string",
          "null"
        ]
      },
      "kind": {
        "description": "`command`, `importer`, or `metadata` for a manifest with no runtime.",
        "type": [
          "string",
          "null"
        ]
      },
      "name": {
        "type": [
          "string",
          "null"
        ]
      },
      "ok": {
        "description": "Whether the package has no errors: it installs, and its component links to this app.",
        "type": "boolean"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "path": {
        "type": "string"
      },
      "problems": {
        "description": "Every problem found, errors first.",
        "items": {
          "$ref": "#/$defs/CheckProblem"
        },
        "type": "array"
      },
      "version": {
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "ok",
      "path",
      "problems"
    ],
    "title": "CheckResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
