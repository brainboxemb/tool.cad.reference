{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "doc.recover — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-doc.recover.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/doc.recover.md)

[Current command](../commands/doc.recover.md)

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
  "description": "For a design saved without the bodies of its linked designs, whose copy lacks the bodies\nof a link: which linked design files are read for them, as `doc.open`'s `linked_bodies`.\n`all` (the default): every link's file the caller may read. `folder`: only files in the\ndesign's own folder or below it; the other links have no bodies until\n`component.update_links` reads them. The reply's warnings name each link that was not read.",
  "enum": [
    "all",
    "folder"
  ],
  "type": "string"
}
```

## Output: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /properties/warnings ` | **Not present** | ` {"description": "The links of a design saved without linked bodies that were not read, or whose file\nchanged, each with why.", "items": {"type": "string"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
