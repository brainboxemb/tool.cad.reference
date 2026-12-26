{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "browser.expand_visible — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-browser.expand_visible.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/browser.expand_visible.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "FoldComponent": {
        "description": "A component's id; 0 is the design.",
        "minimum": 0,
        "type": "integer"
      },
      "FoldFolder": {
        "description": "A component folder whose branch is expanded or collapsed.",
        "enum": [
          "bodies",
          "sketches",
          "construction"
        ],
        "type": "string"
      },
      "FoldGroup": {
        "description": "A browser group's id.",
        "minimum": 0,
        "type": "integer"
      },
      "FoldPath": {
        "description": "A placement, by the occurrence ids from the design down.",
        "items": {
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 64,
        "minItems": 1,
        "type": "array"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Open every row of the Browser below a row (`browser.expand_all`), open only the visible\nbranches while closing hidden and non-visibility rows (`browser.expand_visible`), or close\nthem, the row itself staying open (`browser.collapse_all`). Display only: not saved with the\ndesign and not an undo step. Give `path` or `component`, not both; and `folder` or `group`,\nnot both.",
    "properties": {
      "component": {
        "$ref": "#/$defs/FoldComponent",
        "description": "A component's own folders; 0 is the whole tree."
      },
      "folder": {
        "$ref": "#/$defs/FoldFolder",
        "description": "A folder (`bodies`, `sketches` or `construction`) to fold, scoped by `path` or `component`."
      },
      "group": {
        "$ref": "#/$defs/FoldGroup",
        "description": "A browser group to fold along with its nested subgroups, optionally scoped by `path` or `component`."
      },
      "path": {
        "$ref": "#/$defs/FoldPath",
        "description": "A placement and its descendants, by occurrence ids (1 to 64)."
      }
    },
    "title": "BrowserFoldParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `browser.expand_all`, `browser.expand_visible`, and `browser.collapse_all` return: which\nBrowser rows start open and which closed.",
    "properties": {
      "close": {
        "description": "Tree keys to close (`browser.expand_visible` closes hidden and non-visibility rows so only\nvisible branches remain open), sorted.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "closed_by_default": {
        "description": "Tree keys of the rows that start closed (Origin, Named Views, Features…), sorted.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "open": {
        "description": "True after `browser.expand_all` or `browser.expand_visible`, false after `browser.collapse_all`.",
        "type": "boolean"
      },
      "open_by_default": {
        "description": "Tree keys of the rows that start open, sorted.",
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
      }
    },
    "required": [
      "open",
      "open_by_default",
      "closed_by_default"
    ],
    "title": "BrowserFoldResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
