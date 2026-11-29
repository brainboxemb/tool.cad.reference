{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "view.browser — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-view.browser.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/view.browser.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`view.browser`: show or hide the Browser tree panel, the design's tree of components, bodies\nand sketches. A window setting the app keeps: not saved with the design, not an undo step,\nand it never opens a dialog.",
    "properties": {
      "visible": {
        "description": "True shows the Browser tree panel, false hides it; omitted toggles it.",
        "type": "boolean"
      }
    },
    "title": "BrowserTreeParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `view.browser` returns: the request echoed. The window applies it to the Browser tree\npanel and the design is not changed.",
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
      "visible": {
        "description": "The requested state; absent when the call asked to toggle it.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "title": "BrowserTreeResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
