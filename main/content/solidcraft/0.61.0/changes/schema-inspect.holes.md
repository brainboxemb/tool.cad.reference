{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "inspect.holes — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-inspect.holes.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.holes.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/Hole/properties/countersink/description ` | ` "The countersink (or chamfer) at the entry." ` | ` "The countersink (or chamfer) at the entry, or at the floor of the counterbore there (a\ncountersink's head clearance)." ` |
| ` /$defs/HoleThread/properties/designation/description ` | `` "The designation as written (`M6`, `1/4-20 UNC`)." `` | `` "The designation as written (`M6`, `1/4-20 UNC`); one given as a text parameter or\nexpression, the size it comes to now." `` |
| ` /$defs/HoleThread/properties/hand/description ` | `` "`right`, `left` or `both`." `` | `` "`right`, `left` or `both`; `left` for a designation that ends in `LH`." `` |

Native metadata comparison only; runtime compatibility is not verified.
