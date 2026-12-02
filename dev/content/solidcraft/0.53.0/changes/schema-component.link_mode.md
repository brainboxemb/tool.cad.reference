{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "component.link_mode — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-component.link_mode.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/component.link_mode.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "ComponentRef": {
        "description": "A component's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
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
    "description": "Change how a link keeps its linked design, reading that design again: as one component\n(`structure: false`), or as a subassembly (its components kept) whose occurrences are each\nrigid (moving as one, as the design was saved) or flexible (the design's joints are joints\nhere too, on that occurrence's own copy of its components). Making an occurrence rigid needs\nno reading of the linked design; anything else reads it again. One undo step.",
    "properties": {
      "component": {
        "$ref": "#/$defs/ComponentRef",
        "description": "The linked component, by id or name."
      },
      "flexible": {
        "default": null,
        "description": "Flexible (true) or rigid (false). Default: each occurrence as it is. Flexible needs\n`structure`.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "occurrence": {
        "$ref": "#/$defs/OccurrenceRef",
        "description": "One of its occurrences, by id or name: `flexible` is then for that occurrence only.\nDefault: every occurrence."
      },
      "structure": {
        "default": null,
        "description": "Keep the linked design's own components as components inside the linked one. Default:\nas the link is.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "required": [
      "component"
    ],
    "title": "LinkModeParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `component.link_mode` returns.",
    "properties": {
      "component": {
        "description": "The linked component, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "flexible": {
        "description": "Its occurrences that are flexible now, by id. The others are rigid.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "joints": {
        "description": "The linked design's joints that each flexible occurrence has: 0 when none is flexible.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "structure": {
        "description": "Whether the link now keeps the design's components.",
        "type": "boolean"
      },
      "subcomponents": {
        "description": "The components it keeps inside the linked one.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "warnings": {
        "description": "What did not come across, and joints that no longer solve.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "component",
      "structure",
      "flexible",
      "subcomponents",
      "joints",
      "warnings"
    ],
    "title": "LinkModeResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
