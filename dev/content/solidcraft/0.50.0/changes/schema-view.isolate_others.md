{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "view.isolate_others — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-view.isolate_others.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/view.isolate_others.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "IsolateShow": {
        "description": "How the view shows what an Isolate hid (#8120): not at all, see-through, or as its edges.",
        "oneOf": [
          {
            "const": "hidden",
            "description": "Hidden, as Isolate always has.",
            "type": "string"
          },
          {
            "const": "transparent",
            "description": "Drawn faded and see-through; clicks go through it.",
            "type": "string"
          },
          {
            "const": "wireframe",
            "description": "Drawn as its edges only, faded; clicks go through it.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`view.isolate_others`: how the view shows what an Isolate hid. A display setting the app\nkeeps; the design is not changed.",
    "properties": {
      "pick": {
        "default": null,
        "description": "Whether a click on a part shown transparent or wireframe selects it (true) or goes\nthrough it (false).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "show": {
        "anyOf": [
          {
            "$ref": "#/$defs/IsolateShow"
          },
          {
            "type": "null"
          }
        ],
        "default": null,
        "description": "How the parts show: hidden, transparent or wireframe."
      }
    },
    "title": "IsolateOthersParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "IsolateShow": {
        "description": "How the view shows what an Isolate hid (#8120): not at all, see-through, or as its edges.",
        "oneOf": [
          {
            "const": "hidden",
            "description": "Hidden, as Isolate always has.",
            "type": "string"
          },
          {
            "const": "transparent",
            "description": "Drawn faded and see-through; clicks go through it.",
            "type": "string"
          },
          {
            "const": "wireframe",
            "description": "Drawn as its edges only, faded; clicks go through it.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `view.isolate_others` returns.",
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
      "pick": {
        "type": [
          "boolean",
          "null"
        ]
      },
      "show": {
        "anyOf": [
          {
            "$ref": "#/$defs/IsolateShow"
          },
          {
            "type": "null"
          }
        ],
        "description": "What was set."
      }
    },
    "title": "IsolateOthersResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
