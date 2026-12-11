{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "solid.press_pull — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-solid.press_pull.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.press_pull.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/FilletResult/properties/component/description ` | `` "The component an extrude made with `operation: new_component`. Left out otherwise." `` | `` "The component a feature made with `operation: new_component`. Left out otherwise." `` |
| ` /$defs/FilletResult/properties/note/description ` | ` "An informational message when a hole's start moved to the first face." ` | ` "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302)." ` |

Native metadata comparison only; runtime compatibility is not verified.
