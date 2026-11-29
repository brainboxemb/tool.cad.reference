{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "component.update_links — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-component.update_links.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/component.update_links.md)

[Current command](../commands/component.update_links.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /description ` | `` "Read the linked designs again and replace the bodies of the components whose file changed,\nas one undo step. Without `component` or `components`, every linked component is read. A\ncomponent that is not linked is refused." `` | `` "Read the linked designs and STEP files again and replace the bodies of the components whose file changed,\nas one undo step. Without `component` or `components`, every linked component is read. A\ncomponent that is not linked is refused." `` |
| ` /properties/components/description ` | `` "Linked components, by id or name. Not with `component`. With a list, an update goes on\npast a design it cannot read: that component keeps its bodies, is named in `failed` and\ngets a warning." `` | `` "Linked components, by id or name. Not with `component`. With a list, or with neither key,\nan update goes on past a design or STEP file it cannot read: that component keeps its bodies, is named in `failed` and\ngets a warning." `` |
| ` /properties/linked_bodies ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /properties/linked_bodies `

**0.48.1**

Not present.

**0.49.0**

```json
{
  "description": "For a linked design that was itself saved without the bodies of its linked designs: which\nof those files are read for them. `all` (the default): every file the caller may read.\n`folder`: only files in this design's folder or the linked design's own; a linked design\nreaching further is not read, and is named in `failed` or refused.",
  "enum": [
    "all",
    "folder"
  ],
  "type": "string"
}
```

Native metadata comparison only; runtime compatibility is not verified.
