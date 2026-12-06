{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "document.certify_geometry — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-document.certify_geometry.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/document.certify_geometry.md)

[Current command](../commands/document.certify_geometry.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.54.1**

```json
"Turn \"Certify geometry\" on or off for the design (Document Settings). On, the design's\nblends, corner patches and offset sheets are built with their bounds proved; off (the default\nfor new designs) they are built by sampling their exact definitions, several times faster,\nand the blend faces so built are proved when something asks for the proof (an export). The\ndesign is evaluated again under the new setting. One undo step; the same setting again\nchanges nothing."
```

**0.56.0**

```json
"Turn \"Certify geometry\" on or off for the design (Document Settings). On, the design's\nblends, corner patches and offset sheets are built with their bounds proved; off (the default\nfor new designs) they are built by sampling their exact definitions, several times faster,\nand the blend faces so built are written to exports as built and proved only when a check\nasks for the proof (`diagnostics.validation` with `prove`); with the setting on, an exact\nexport (STEP) also proves any unchecked face first. The design is evaluated again under the\nnew setting. One undo step; the same setting again\nchanges nothing."
```

Native metadata comparison only; runtime compatibility is not verified.
