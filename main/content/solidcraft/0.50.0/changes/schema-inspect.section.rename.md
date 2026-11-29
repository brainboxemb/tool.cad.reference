{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "inspect.section.rename — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-inspect.section.rename.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.section.rename.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Rename a saved section (`inspect.section.rename`). One undo step.",
    "properties": {
      "name": {
        "description": "The new name, 1 to 128 characters once surrounding spaces are cut; no other saved\nsection may have it.",
        "type": "string"
      },
      "section": {
        "description": "The saved section to rename, by name.",
        "type": "string"
      }
    },
    "required": [
      "section",
      "name"
    ],
    "title": "SectionRenameParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `inspect.section.save` and `inspect.section.rename` return.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "planes": {
        "description": "How many planes it holds, hidden ones included.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "section": {
        "description": "The name the section is kept under.",
        "type": "string"
      }
    },
    "required": [
      "section",
      "planes"
    ],
    "title": "SectionSaved",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
