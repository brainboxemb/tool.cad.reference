{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "occurrence.rename — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-occurrence.rename.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/occurrence.rename.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "ComponentName": {
        "description": "Text with something in it; once surrounding blanks are cut, at most 128 characters.",
        "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
        "type": "string"
      },
      "OccurrenceRef": {
        "description": "An occurrence's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Rename one placement of a component. The component and its other placements keep their names.",
    "properties": {
      "name": {
        "$ref": "#/$defs/ComponentName",
        "description": "The new name. One another placement or component has takes the next free number:\n`Left (2)`. A bare number or `root` is refused, as commands read those as ids."
      },
      "occurrence": {
        "$ref": "#/$defs/OccurrenceRef",
        "description": "The occurrence, by id or name."
      }
    },
    "required": [
      "occurrence",
      "name"
    ],
    "title": "RenameOccurrenceParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `occurrence.rename` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "description": "Its name now, trimmed, with the number it took when the name was another's.",
        "type": "string"
      },
      "occurrence": {
        "description": "The occurrence, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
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
      "occurrence",
      "name"
    ],
    "title": "RenameOccurrenceResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
