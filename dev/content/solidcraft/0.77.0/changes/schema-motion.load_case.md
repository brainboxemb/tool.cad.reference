{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "motion.load_case — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/schema-motion.load_case.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/motion.load_case.md)

## Input: modified

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` /$defs/SimulateParams/properties/require_closure ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/SimulateParams/properties/require_closure `

**0.76.0**

Not present.

**0.77.0**

```json
{
  "description": "Reject joint separation at any accepted step, including between output samples. Defaults to true\nfor drives starting at the assembly pose. Set true for load plots,\neven when the first key repositions a joint.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
