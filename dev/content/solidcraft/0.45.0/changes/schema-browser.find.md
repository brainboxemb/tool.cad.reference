{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "browser.find — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-browser.find.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/browser.find.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "FindKinds": {
        "description": "A list of kinds: a placement of a component, a body, a sketch, a construction plane, axis or point, a joint. An empty list means every kind.",
        "items": {
          "enum": [
            "component",
            "body",
            "sketch",
            "construction",
            "joint"
          ]
        },
        "maxItems": 5,
        "type": "array"
      },
      "FindText": {
        "description": "Text anywhere in the name, ignoring case. With `*` (any text) or `?` (any one character) it must match the whole name instead: `*:1` is every name that ends in `:1`. Spaces around it don't count, and blank text counts as none.",
        "maxLength": 256,
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Search the Browser by name, as its search field does. Give `text`, `kinds` or both. Read-only.",
    "properties": {
      "kinds": {
        "anyOf": [
          {
            "$ref": "#/$defs/FindKinds"
          },
          {
            "type": "null"
          }
        ],
        "description": "The kinds of thing to list. Default: every kind."
      },
      "text": {
        "anyOf": [
          {
            "$ref": "#/$defs/FindText"
          },
          {
            "type": "null"
          }
        ],
        "description": "What the names hold. Default: every name of the `kinds` given."
      }
    },
    "title": "FindParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Found": {
        "description": "One thing a search found, as the browser lists it.",
        "properties": {
          "item": {
            "additionalProperties": true,
            "description": "What `select.set` takes for it (none for a joint).",
            "type": [
              "object",
              "null"
            ]
          },
          "key": {
            "description": "The browser's key for it: a body's name in its component, a sketch's or construction\nfeature's id, a placement's occurrence id, a joint's id.",
            "type": "string"
          },
          "kind": {
            "$ref": "#/$defs/Kind"
          },
          "name": {
            "description": "The name it is listed under.",
            "type": "string"
          },
          "path": {
            "description": "The placement it is listed in, or a component's own placement (empty: the design itself).",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          }
        },
        "required": [
          "kind",
          "name",
          "key",
          "path"
        ],
        "type": "object"
      },
      "Kind": {
        "description": "What a match is; ordered as the browser lists them ([`Kind::ALL`]).",
        "oneOf": [
          {
            "enum": [
              "body",
              "sketch",
              "construction",
              "joint"
            ],
            "type": "string"
          },
          {
            "const": "component",
            "description": "A placement of a component.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `browser.find` returns.",
    "properties": {
      "found": {
        "description": "The matches in browser order (folders, then joints, then placements, each placement's\ncontents after it), at most 10000 (`MAX_LISTED`).",
        "items": {
          "$ref": "#/$defs/Found"
        },
        "type": "array"
      },
      "incomplete": {
        "description": "The search stopped at 100000 placements (`MAX_PLACEMENTS`): there may be more.",
        "type": "boolean"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "total": {
        "description": "Every match, listed or not.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "found",
      "total",
      "incomplete"
    ],
    "title": "FindResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
