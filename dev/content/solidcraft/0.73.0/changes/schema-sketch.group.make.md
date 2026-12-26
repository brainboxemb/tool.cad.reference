{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.group.make — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.group.make.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.group.make.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/curves/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/curves/description `

**0.61.0**

```json
"The curves of the group, by id; a member spline brings its guide lines. Refused: curves\nalready in a group, projected curves, text, offset outputs and pattern geometry."
```

**0.73.0**

```json
"The curves of the group, by id; a member spline brings its guide lines, and any curve of a\ntext brings the whole text. Refused: curves already in a group, projected curves, text on\na path without its path, offset outputs and pattern geometry."
```

Native metadata comparison only; runtime compatibility is not verified.
