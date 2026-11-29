{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "tab.layout.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-tab.layout.list.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/tab.layout.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`tab.view.reopen` and `tab.view.list` take no parameters.",
    "title": "TabViewNoParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The app's saved layout names.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "layouts": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "layouts"
    ],
    "title": "TabLayoutListReply",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
