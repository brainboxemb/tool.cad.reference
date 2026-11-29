{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "tab.view.rename — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-tab.view.rename.html"
}

**Added** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Current command](../commands/tab.view.rename.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`tab.view.rename`: give a view a new name.",
    "properties": {
      "id": {
        "default": null,
        "description": "The view's id (`tab.view.list`). Default: the active view.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "name": {
        "default": null,
        "description": "The new name: 1 to 64 characters after trimming, no control characters. Left out, the window\nopens the name field of the view for typing.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "TabViewRenameParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "TabViewInfo": {
        "description": "One view in a `tab.view.list` reply.",
        "properties": {
          "active": {
            "description": "Whether it is the view shown.",
            "type": "boolean"
          },
          "id": {
            "description": "Unique within the design while it is open.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "kind": {
            "$ref": "#/$defs/TabViewKind"
          },
          "name": {
            "type": "string"
          },
          "subject": {
            "description": "The sketch or sheet it shows, when it shows one.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "id",
          "kind",
          "name",
          "active"
        ],
        "type": "object"
      },
      "TabViewKind": {
        "description": "What a view shows of its design.",
        "enum": [
          "model",
          "sketch",
          "sheet",
          "render",
          "animation"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What the `tab.view.*` commands return. The engine echoes the request it checked (the keys\nthe call gave); the window then fills in `id` (the view it opened, closed or now shows) and,\nfor `tab.view.list`, `views`. The design is not changed and nothing is added to undo.",
    "properties": {
      "from": {
        "description": "The place asked to move from (`tab.view.move`).",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "id": {
        "description": "The view acted on: asked for, or (from the window) the one opened, reopened, closed or\nnow shown.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "index": {
        "description": "The place asked for (`tab.view.activate`).",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "kind": {
        "anyOf": [
          {
            "$ref": "#/$defs/TabViewKind"
          },
          {
            "type": "null"
          }
        ],
        "description": "The kind asked for."
      },
      "name": {
        "description": "The name asked for, trimmed (`tab.view.rename`).",
        "type": [
          "string",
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
      "reuse": {
        "description": "Whether reuse was asked for (after the default).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "subject": {
        "description": "The subject asked for.",
        "type": [
          "string",
          "null"
        ]
      },
      "to": {
        "description": "The place asked to move to (`tab.view.move`).",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "views": {
        "description": "The views of the shown design in tab order (`tab.view.list`, from the window).",
        "items": {
          "$ref": "#/$defs/TabViewInfo"
        },
        "type": [
          "array",
          "null"
        ]
      }
    },
    "title": "TabViewReply",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
