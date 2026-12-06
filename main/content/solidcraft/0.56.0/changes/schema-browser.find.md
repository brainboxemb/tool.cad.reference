{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "browser.find — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-browser.find.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/browser.find.md)

[Current command](../commands/browser.find.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/FindKinds/description ` | ` "A list of kinds: a placement of a component, a body, a sketch, a construction plane, axis or point, a joint, or a canvas. An empty list means every kind." ` | ` "A list of kinds: a placement of a component, a body, a sketch, a construction plane, axis or point, a joint, a canvas, a feature, or a group. An empty list means every kind." ` |
| ` /$defs/FindKinds/items/enum ` | ` ["component", "body", "sketch", "construction", "joint", "canvas"] ` | ` ["component", "body", "sketch", "construction", "joint", "canvas", "feature", "group"] ` |
| ` /$defs/FindKinds/maxItems ` | ` 6 ` | ` 8 ` |

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/Kind/description ` | `` "What a match is; ordered as the browser lists them ([`Kind::ALL`])." `` | `` "What a match is; ordered as the kind filter lists them ([`Kind::ALL`])." `` |
| ` /$defs/Kind/oneOf ` | ` [{"enum": ["body", "sketch", "construction", "joint", "canvas"], "type": "string"}, {"const": "component", "description": "A placement of a component.", "type": "string"}] ` | ` [{"enum": ["body", "sketch", "construction", "joint", "canvas", "feature", "group"], "type": "string"}, {"const": "component", "description": "A placement of a component.", "type": "string"}] ` |

Native metadata comparison only; runtime compatibility is not verified.
