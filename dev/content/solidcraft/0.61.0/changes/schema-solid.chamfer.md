{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "solid.chamfer — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-solid.chamfer.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.chamfer.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/distance/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/distance/description `

**0.57.0**

```json
"How far the bevel cuts back from the edge: along both faces, or along the first face when\n`distance2` or `angle` is given."
```

**0.61.0**

```json
"How far the bevel cuts back from the edge: along both faces, or along the first face when\n`distance2` or `angle` is given. On the rim of a hole or a shaft that a modelled thread\ncrosses (no `distance2` or `angle`), the bevel cuts the whole rim, and the distance runs\nfrom the circle of the thread's crests (the hole or the shaft as the thread left it)."
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/component/description ` | `` "The component an extrude made with `operation: new_component`. Left out otherwise." `` | `` "The component a feature made with `operation: new_component`. Left out otherwise." `` |
| ` /properties/note/description ` | ` "An informational message when a hole's start moved to the first face." ` | ` "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302)." ` |

Native metadata comparison only; runtime compatibility is not verified.
