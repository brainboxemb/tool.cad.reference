{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "sketch.toggle_driven — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-sketch.toggle_driven.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/sketch.toggle_driven.md)

[Current command](../commands/sketch.toggle_driven.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /description ` | ` "Make a dimension driven (it measures, and is no longer a parameter) or driving again (it gets\na parameter holding its current value)." ` | `` "Make a dimension driven (it measures; with `name`, exposes its value as a read-only parameter)\nor driving again (it gets a parameter holding its current value)." `` |
| ` /properties/name ` | **Not present** | ` {"default": null, "description": "Optional read-only parameter name for a driven dimension (#14426).", "type": ["string", "null"]} ` |

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/param ` | **Not present** | ` {"description": "The read-only parameter name when a driven dimension was named (#14426).", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
