{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "explode.create — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-explode.create.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/explode.create.md)

[Current command](../commands/explode.create.md)

## Registry fields

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` params ` | ` "name?; scale? (automatic: each occurrence pushed away from the assembly's centre by scale × its offset, default 1); moves?: [{occurrence, translate: [x,y,z]}] (instead of automatic)" ` | ` "name?; scale? (automatic: occupied sibling groups pushed away from their mean centre by scale × their offset, default 1); moves?: [{occurrence, translate: [x,y,z]}] (instead of automatic)" ` |

Native metadata comparison only; runtime compatibility is not verified.
