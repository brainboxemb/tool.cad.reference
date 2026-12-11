{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.break — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.break.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.break.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/points/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/points/description `

**0.57.0**

```json
"Positions to break at, 1 to 1000, in mm, projected onto the curve; duplicates are\nmerged. When this key is there, `at` is not used."
```

**0.61.0**

```json
"Positions to break at, 1 to 1000, in mm, projected onto the curve; duplicates are\nmerged. A position on a point already held on the curve, such as a Divide Curve point,\nends both pieces on that point; on a line or arc this includes a point held at another\nline's middle, such as a center rectangle's centre. When this key is there, `at` is not\nused."
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/follows ` | **Not present** | ` {"description": "The projected curve the pieces follow when the model changes (it stays, hidden, in its link).", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
