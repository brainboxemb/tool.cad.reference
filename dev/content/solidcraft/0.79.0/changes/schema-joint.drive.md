{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "joint.drive — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-joint.drive.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.drive.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/reason/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/reason/description `

**0.77.0**

```json
"Why the joint can move nothing: it is suppressed, its origins are lost, its chain joins\nnothing grounded, the position marker it is held from is rolled back, or, when nothing\nmoved, the first held value's reason."
```

**0.79.0**

```json
"Why the joint can move nothing: it is suppressed, its origins are lost, an import's rigid\ngroup holds both its parts (`component.unlock` releases them), its chain joins nothing\ngrounded, the position marker it is held from is rolled back, or, when nothing moved, the\nfirst held value's reason."
```

Native metadata comparison only; runtime compatibility is not verified.
