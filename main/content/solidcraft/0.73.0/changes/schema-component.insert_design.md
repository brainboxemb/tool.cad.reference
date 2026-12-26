{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "component.insert_design — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-component.insert_design.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.insert_design.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/angle/description ` | `` "The turn about `axis`: radians (a number) or an angle expression such as \"90 deg\". Default: 0.\nNot with `matrix` or `to_matrix`." `` | `` "The turn about `axis`: radians (a number; the reply adds `angle_note` saying so) or an\nangle expression such as \"90 deg\". Default: 0. Not with `matrix` or `to_matrix`." `` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/angle_note ` | **Not present** | `` {"description": "When `angle` was a plain number: that it was read as radians, the turn in degrees, and\nhow to give degrees instead.", "type": ["string", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
