{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "browser.find — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-browser.find.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/browser.find.md)

[Current command](../commands/browser.find.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/FindKinds/description ` | ` "A list of kinds: a placement of a component, a body, a sketch, a construction plane, axis or point, a joint. An empty list means every kind." ` | ` "A list of kinds: a placement of a component, a body, a sketch, a construction plane, axis or point, a joint, or a canvas. An empty list means every kind." ` |
| ` /$defs/FindKinds/items/enum ` | ` ["component", "body", "sketch", "construction", "joint"] ` | ` ["component", "body", "sketch", "construction", "joint", "canvas"] ` |
| ` /$defs/FindKinds/maxItems ` | ` 5 ` | ` 6 ` |

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/Found/properties/item/description ` | `` "What `select.set` takes for it (none for a joint)." `` | `` "What `select.set` takes for it (none for a joint or a canvas)." `` |
| ` /$defs/Found/properties/key/description ` | ` "The browser's key for it: a body's name in its component, a sketch's or construction\nfeature's id, a placement's occurrence id, a joint's id." ` | ` "The browser's key for it: a body's name in its component, a sketch's or construction\nfeature's id, a placement's occurrence id, a joint's id, or a canvas's id." ` |
| ` /$defs/Kind/oneOf ` | ` [{"enum": ["body", "sketch", "construction", "joint"], "type": "string"}, {"const": "component", "description": "A placement of a component.", "type": "string"}] ` | ` [{"enum": ["body", "sketch", "construction", "joint", "canvas"], "type": "string"}, {"const": "component", "description": "A placement of a component.", "type": "string"}] ` |
| ` /properties/found/description ` | `` "The matches in browser order (folders, then joints, then placements, each placement's\ncontents after it), at most 10000 (`MAX_LISTED`)." `` | `` "The matches in browser order (canvases, folders, then joints, then placements, each\nplacement's contents after it), at most 10000 (`MAX_LISTED`)." `` |

Native metadata comparison only; runtime compatibility is not verified.
