{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "construct.axis.through_cylinder — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-construct.axis.through_cylinder.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Previous command](../../0.57.0/commands/construct.axis.through_cylinder.md)

[Current command](../commands/construct.axis.through_cylinder.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/component/description ` | `` "The component an extrude made with `operation: new_component`. Left out otherwise." `` | `` "The component a feature made with `operation: new_component`. Left out otherwise." `` |
| ` /properties/note/description ` | ` "An informational message when a hole's start moved to the first face." ` | ` "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302)." ` |

Native metadata comparison only; runtime compatibility is not verified.
