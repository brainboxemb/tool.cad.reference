{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "component.break_link — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-component.break_link.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/component.break_link.md)

[Current command](../commands/component.break_link.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.52.0**

```json
"Forget a component's link to its design file and keep its bodies as they are. One undo step."
```

**0.53.0**

```json
"Break a component's link to its design file: the design's history comes in and becomes the\ncomponent's own (a STEP or importer link, or a design that can't be read, keeps its bodies as\nthey are, without history, and says why). One undo step."
```

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/components ` | **Not present** | ` {"description": "How many subcomponents of the linked design came in with them.", "format": "uint", "minimum": 0, "type": "integer"} ` |
| ` /properties/features ` | **Not present** | ` {"description": "The features that came in, by name, in timeline order.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/history ` | **Not present** | `` {"description": "Whether the linked design's history came in. False: the component keeps the bodies it had,\nwithout history, and `warnings` or `notices` say why.", "type": "boolean"} `` |
| ` /properties/nested_links ` | **Not present** | ` {"description": "The links inside the linked design that were broken the same way, by file.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/notices ` | **Not present** | ` {"description": "What stayed behind or came in as it was: joints to the linked design's own bodies, STEP\nlinks that have no history.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/parameters ` | **Not present** | ` {"description": "The user parameters that came in, by the name they have here.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/renamed_parameters ` | **Not present** | ` {"description": "Those of them renamed because this design already had their name.", "items": {"$ref": "#/$defs/RenamedParameter"}, "type": "array"} ` |
| ` /properties/warnings ` | **Not present** | ` {"description": "What went wrong: a linked file that could not be read, so its history did not come in.", "items": {"type": "string"}, "type": "array"} ` |
| ` /required ` | ` ["component", "path"] ` | ` ["component", "path", "history", "features", "components", "parameters", "renamed_parameters", "nested_links", "notices", "warnings"] ` |

#### Value pair 1: ` /$defs `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "RenamedParameter": {
    "description": "A user parameter Break Link brought in under another name.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "from": {
        "description": "Its name in the linked design.",
        "type": "string"
      },
      "to": {
        "description": "Its name here.",
        "type": "string"
      }
    },
    "required": [
      "from",
      "to"
    ],
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
