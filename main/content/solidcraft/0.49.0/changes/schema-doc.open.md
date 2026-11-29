{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "doc.open — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-doc.open.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/doc.open.md)

[Current command](../commands/doc.open.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /properties/linked_bodies ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/linked_bodies `

**0.48.1**

Not present.

**0.49.0**

```json
{
  "description": "For a design saved without the bodies of its linked designs (`file.save`'s\n`linked_bodies: false`): which linked design files are read for those bodies as it opens.\nall (the default): every one the caller may read. folder: only those in the design's own\nfolder or below it; the other links have no bodies until `component.update_links` reads\nthem. The reply's warnings name each link that was not read.",
  "enum": [
    "all",
    "folder"
  ],
  "type": "string"
}
```

Native metadata comparison only; runtime compatibility is not verified.
