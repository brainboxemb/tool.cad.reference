{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "joint.sweep — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-joint.sweep.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.sweep.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/turning_in_place/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/turning_in_place/description `

**0.77.0**

```json
"Pairs of `touching_at_start` with bodies that only turned about their own axis of\nrevolution, such as a shaft in its bearing: those bodies were not measured, as such a turn\ncannot take them further into each other."
```

**0.79.0**

```json
"Pairs of `touching_at_start` with bodies that only turned about their own axis of\nrevolution, such as a shaft in its bearing, or a ball about its centre: those bodies were\nnot measured, as such a turn cannot take them further into each other."
```

Native metadata comparison only; runtime compatibility is not verified.
