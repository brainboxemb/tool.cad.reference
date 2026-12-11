{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "joint.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-joint.create.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.create.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/capture ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/capture `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "default": null,
  "description": "When the joint moves a part, capture the new position at once: a Capture Position marker\nat the timeline's insertion point records the move, and the timeline before it keeps the\nparts where they stood, so features made earlier are not moved off them (#26617).\nDefault: false; the Joint tool sends true unless its Capture position option is cleared.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/marker ` | **Not present** | `` {"description": "The Capture Position marker that recorded the move the joint made, which the joint holds\nfrom. Left out when the joint moved nothing or `capture` was false.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
