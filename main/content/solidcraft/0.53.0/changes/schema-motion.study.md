{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "motion.study — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-motion.study.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/motion.study.md)

[Current command](../commands/motion.study.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/keys/description ` | See value pair 1 | See value pair 1 |
| ` /properties/keys/items/properties/expressions ` | **Not present** | `` {"description": "Optional expressions parallel to `points` (`null` for a plain number), matching `motion.list` so listed keys round-trip unchanged.", "items": {"type": ["string", "null"]}, "maxItems": 10000, "minItems": 1, "type": "array"} `` |

#### Value pair 1: ` /properties/keys/description `

**0.52.0**

```json
"The study's keys, replacing any it has (at most 1000). Each drives one value of one joint: `joint` by id or name, `index` the value (0 for a revolute's angle; default 0), and `points` as [step, value] pairs (1 to 10 000), a value being degrees for an angle and mm for a distance, or an expression."
```

**0.53.0**

```json
"The study's keys, replacing any it has (at most 1000). Each drives one value of one joint: `joint` by id or name, `index` the value (0 for a revolute's angle; default 0), `points` as [step, value] pairs (1 to 10 000), a value being degrees for an angle and mm for a distance, or an expression (parameter expressions are stored and re-evaluated on parameter and configuration changes), and optional parallel `expressions` (`null` for plain numbers) so `motion.list` keys round-trip unchanged."
```

Native metadata comparison only; runtime compatibility is not verified.
