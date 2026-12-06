{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "selection.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-selection.delete.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/selection.delete.md)

[Current command](../commands/selection.delete.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.54.1**

```json
"Delete what is selected, in one undo step: sketch entities (while sketching), timeline features\nand sketches (with the features that depend on them), construction planes and axes, bodies (a\nRemove feature from here on in the timeline), occurrences and components, canvases, point\nclouds and joints. `dry_run` reports what would go and what would fail without changing\nanything. Give something to delete in `items` or one of the lists; otherwise the call is\nrefused. With a drawing open, `items` may instead name its views, dimensions, balloons and\nnotes (`{\"type\": \"drawing\", \"drawing\": id, \"object\": id}`), deleted apart from the model."
```

**0.56.0**

```json
"Delete what is selected, in one undo step: sketch entities (while sketching), timeline features\nand sketches (with the features that depend on them), construction planes and axes, bodies (a\nRemove feature from here on in the timeline), occurrences and components, canvases, point\nclouds and joints. `dry_run` reports what would go and what would fail without changing\nanything. Give something to delete in `items` or one of the lists; otherwise the call is\nrefused. With a drawing open, `items` may instead name its views, dimensions, balloons, notes\nand placed symbols (`{\"type\": \"drawing\", \"drawing\": id, \"object\": id}`), deleted apart from the model."
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/datum_features ` | **Not present** | ` {"description": "A drawing's delete: the ids of the datum features that went. Frames naming their letters stay\nand need attention.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /properties/feature_frames ` | **Not present** | ` {"description": "A drawing's delete: the ids of the feature control frames that went, with their views or\ndimensions or on their own.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /properties/placed_symbols ` | **Not present** | ` {"description": "A drawing's delete: the ids of the placed symbols that went, with their views or on their own.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /properties/warnings ` | **Not present** | `` {"description": "For each Delete Face it made that deleted faces beyond its pick, which (`GrownFaces::notice`).", "items": {"type": "string"}, "type": "array"} `` |

Native metadata comparison only; runtime compatibility is not verified.
