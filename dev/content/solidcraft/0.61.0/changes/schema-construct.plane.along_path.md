{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "construct.plane.along_path — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-construct.plane.along_path.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Previous command](../../0.57.0/commands/construct.plane.along_path.md)

[Current command](../commands/construct.plane.along_path.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/chain/description ` | `` "Whether an edge path brings the edges that continue it tangentially, so `t` runs along\nthe whole chain (the edges Fillet's Tangent chain takes). A sketch curve path ignores it.\nDefault: false." `` | `` "Whether the path brings what continues it tangentially, so `t` runs along the whole\nchain: an edge the edges Fillet's Tangent chain takes, a sketch curve the curves of its\nsketch (#26900). Default: false." `` |

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/component/description ` | `` "The component an extrude made with `operation: new_component`. Left out otherwise." `` | `` "The component a feature made with `operation: new_component`. Left out otherwise." `` |
| ` /properties/note/description ` | ` "An informational message when a hole's start moved to the first face." ` | ` "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302)." ` |

Native metadata comparison only; runtime compatibility is not verified.
