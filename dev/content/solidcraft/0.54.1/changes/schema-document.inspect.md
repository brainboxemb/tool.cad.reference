{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "document.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-document.inspect.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/document.inspect.md)

[Current command](../commands/document.inspect.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/timeline/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/timeline/description `

**0.53.0**

```json
"How much of the timeline to give: true (the default) each feature with its state and\ntiming; `\"summary\"` each as its id, name and type, with `error`, `warning`, `suppressed`\nand `rolled_back` only when it has them (a reply a large design keeps small); false leaves\n`timeline` out."
```

**0.54.1**

```json
"How much of the timeline to give: true (the default) each feature with its state and\ntiming; `\"summary\"` each as its id, name and type, with `error`, `warning`, `suppressed`\nand `rolled_back` only when it has them (a reply a large design keeps small). Both include\n`timeline_folders`; false leaves out `timeline` and `timeline_folders`."
```

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/TimelineFolder ` | See value pair 1 | See value pair 1 |
| ` /properties/timeline_folders ` | **Not present** | `` {"description": "Its timeline folders, including empty folders. Left out with `timeline: false`.", "items": {"$ref": "#/$defs/TimelineFolder"}, "type": ["array", "null"]} `` |

#### Value pair 1: ` /$defs/TimelineFolder `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "A folder in `document.inspect`'s timeline.",
  "properties": {
    "features": {
      "description": "The feature ids directly in this folder.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "The folder id, as `timeline.inspect {group}` takes it.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "joints": {
      "description": "The joint ids directly in this folder.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "name": {
      "type": "string"
    },
    "parent": {
      "description": "The parent folder id, or `null` at the top level.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "id",
    "name",
    "parent",
    "features",
    "joints"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
