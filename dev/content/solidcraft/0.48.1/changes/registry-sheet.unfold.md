{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sheet.unfold — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-sheet.unfold.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sheet.unfold.md)

[Current command](../commands/sheet.unfold.md)

## Registry fields

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` params ` | ` "body? (default: the last sheet body) — all bends" ` | ` "body? (default: the last sheet body) — all bends; fixed?: [x,y,z] on the flat panel that stays where it is (default: the largest flat panel, or the one an earlier unfold of the sheet fixed)" ` |

Native metadata comparison only; runtime compatibility is not verified.
