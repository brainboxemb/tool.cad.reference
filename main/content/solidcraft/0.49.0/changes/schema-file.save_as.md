{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "file.save_as — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-file.save_as.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/file.save_as.md)

[Current command](../commands/file.save_as.md)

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
  "default": null,
  "description": "Keep the bodies of linked designs (Insert Design) and linked STEP files (Insert STEP) in\nthe file, with the mesh bodies a linked design brings. false: the file keeps each link\nwithout its bodies, and opening the design reads them from the linked files again; a\ncontainer then has no saved model either. A link whose file cannot be read now\nkeeps its bodies, and the reply's warnings name it. Default: as the design was last saved\nor opened; true for a new design.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
