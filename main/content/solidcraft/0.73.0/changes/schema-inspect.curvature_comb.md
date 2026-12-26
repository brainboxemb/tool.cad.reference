{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.curvature_comb — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.curvature_comb.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.curvature_comb.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/add/description ` | ` "Keep the combs shown and add these, every comb again at one scale. With nothing picked it\ndraws those shown again with this call's options." ` | `` "Keep the combs shown and add these, every comb again at one scale. With nothing picked it\ndraws those shown again with this call's options. Saved picks that cannot be drawn are\nreported in `missing`." `` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/CurvatureCombs/properties/missing ` | **Not present** | `` {"description": "With `add`, English messages naming each missing saved pick and why it could not be drawn.\nOmitted when empty.", "items": {"type": "string"}, "type": "array"} `` |

Native metadata comparison only; runtime compatibility is not verified.
