{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.create.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.create.md)

[Current command](../commands/sketch.create.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/view ` | **Not present** | ` {"default": null, "description": "Open Model view to edit in; defaults to the focused or most recent Model view.", "format": "uint64", "maximum": 9007199254740992, "minimum": 1, "type": ["integer", "null"]} ` |

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/Activated/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Attachment/description ` | `` "How a new sketch is attached to its plane: `exact_face`, `sheet_face`, `internal_legacy_face`\nor `fixed`." `` | `` "How a new sketch is attached to its plane: `exact_face`, `internal_legacy_face` or `fixed`." `` |
| ` /$defs/Attachment/enum ` | ` ["exact_face", "sheet_face", "internal_legacy_face", "fixed"] ` | ` ["exact_face", "internal_legacy_face", "fixed"] ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/sketching_view ` | **Not present** | ` {"description": "The Model view owning this sketch edit. Runtime identity, not a design feature.", "format": "uint64", "minimum": 0, "type": "integer"} ` |
| ` /required ` | ` ["sketch", "name", "projected", "attachment"] ` | ` ["sketching_view", "sketch", "name", "projected", "attachment"] ` |

Native metadata comparison only; runtime compatibility is not verified.
