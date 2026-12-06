{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "browser.visibility — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-browser.visibility.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/browser.visibility.md)

[Current command](../commands/browser.visibility.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/ShownItems/description ` | ` "Sketches (id or name), bodies, construction items, joints or origin items (O, X, Y, Z, XY, XZ, YZ), by name." ` | ` "Sketches (id as a number, or name), bodies, construction items, joints or origin items (O, X, Y, Z, XY, XZ, YZ), by name. Text is a name first: a body named 1 is that body; text that names nothing is read as an id." ` |
| ` /properties/contents ` | **Not present** | `` {"default": null, "description": "With `tree_folders` of groups only: also the groups inside them and every item in them,\nin one step. Default: false.", "type": ["boolean", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
