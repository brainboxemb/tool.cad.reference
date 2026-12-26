{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "browser.find — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-browser.find.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/browser.find.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/Found/properties/item/description ` | `` "What `select.set` takes for it (none for a joint or a canvas)." `` | `` "What `select.set` takes for it (named joint origins have an item, joints and canvases do not)." `` |
| ` /$defs/Found/properties/key/description ` | ` "The browser's key for it: a body's name in its component, a sketch's or construction\nfeature's id, a placement's occurrence id, a joint's id, or a canvas's id." ` | `` "The browser's key for it: a body's name in its component, a sketch's or construction\nfeature's id, a placement's occurrence id, a joint's id, `joint-origin:<name>` for a named\njoint origin, or a canvas's id." `` |

Native metadata comparison only; runtime compatibility is not verified.
