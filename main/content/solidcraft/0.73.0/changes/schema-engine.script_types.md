{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "engine.script_types — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-engine.script_types.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/engine.script_types.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Which commands' TypeScript declarations to write.",
    "properties": {
      "commands": {
        "default": null,
        "description": "Command ids or families (`solid.box`, `sketch`); the declarations of these only, with the\nruntime's own. Left out: every command a script can call (large: over a megabyte).",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      }
    },
    "title": "ScriptTypesParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `engine.script_types` returns.",
    "properties": {
      "commands": {
        "description": "How many commands it declares.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "declarations": {
        "description": "The `.d.ts` text: the globals of a TypeScript code-mode script.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "declarations",
      "commands"
    ],
    "title": "ScriptTypesResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
