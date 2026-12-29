{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "sketch.group.make — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-sketch.group.make.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.group.make.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /properties/curves/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/curves/description `

**0.75.0**

```json
"The curves of the group, by id; a member spline brings its guide lines, and any curve of a\ntext brings the whole text. Refused: curves already in a group, projected curves, text on\na path without its path, offset outputs and pattern geometry."
```

**0.76.0**

```json
"The curves of the group, by id; a member spline brings its guide lines, and any curve of a\ntext or sketch pattern brings the whole text or pattern. Refused: curves already in a\ngroup, projected curves, text on a path without its path and offset outputs."
```

Native metadata comparison only; runtime compatibility is not verified.
