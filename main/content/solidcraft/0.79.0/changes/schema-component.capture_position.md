{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "component.capture_position — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-component.capture_position.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.capture_position.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/reverted ` | **Not present** | ` {"description": "The occurrences whose move was not kept, by name: the joints put them back where they hold\nthem. Left out when there are none.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/warning ` | **Not present** | `` {"description": "With `reverted`: what to change instead.", "type": ["string", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
