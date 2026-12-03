{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "inspect.clearance — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-inspect.clearance.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/inspect.clearance.md)

[Current command](../commands/inspect.clearance.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/PairList ` | **Not present** | ` {"description": "Pairs of bodies: a list of [body_a, body_b].", "items": {"items": {"type": "string"}, "maxItems": 2, "minItems": 2, "type": "array"}, "maxItems": 100000, "type": "array"} ` |
| ` /properties/ignore_thread_engagement ` | See value pair 2 | See value pair 2 |
| ` /properties/pairs ` | See value pair 3 | See value pair 3 |

#### Value pair 2: ` /properties/ignore_thread_engagement `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "default": null,
  "description": "True leaves out of `overlaps` and `near` a threaded part in a tapped hole of its own\nthread (same designation, same axis, threads overlapping along it): the screw of the\nlibrary and its tapped hole share the thread's volume by design. They stay listed in\n`thread_engagements`. `nearest` is not filtered. Default false: they are reported as any\nother pair.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 3: ` /properties/pairs `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/PairList"
    },
    {
      "type": "null"
    }
  ],
  "description": "Exactly these pairs of bodies, each `[body_a, body_b]`, instead of every `bodies` ×\n`against` pair: not together with `bodies` or `against`. A body paired with itself is\nrefused; a pair listed twice, or in both orders, is checked once."
}
```

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/ThreadEngagement ` | See value pair 1 | See value pair 1 |
| ` /properties/elapsed_ms ` | **Not present** | `` {"description": "How long it took (ms): the same as `ms`.", "format": "double", "type": "number"} `` |
| ` /properties/pairs_tested ` | **Not present** | `` {"description": "The pairs tested: measured now or taken from an earlier call, as `pairs_checked`.", "format": "uint", "minimum": 0, "type": "integer"} `` |
| ` /properties/thread_engagements ` | See value pair 4 | See value pair 4 |
| ` /required ` | ` ["overlaps", "near", "nearest", "unchecked", "unchecked_count", "bodies", "pairs_checked", "pairs_reused", "pairs_pruned", "truncated", "ms"] ` | ` ["overlaps", "near", "nearest", "unchecked", "unchecked_count", "bodies", "pairs_checked", "pairs_reused", "pairs_pruned", "pairs_tested", "truncated", "ms", "elapsed_ms"] ` |

#### Value pair 1: ` /$defs/ThreadEngagement `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "A threaded part in a tapped hole of its own thread: the same designation, on the same axis.\nShared by `inspect.clearance` and `inspect.interference`.",
  "properties": {
    "a": {
      "description": "The body with the external thread (the screw).",
      "type": "string"
    },
    "b": {
      "description": "The body with the internal thread (the tapped hole).",
      "type": "string"
    },
    "designation": {
      "description": "The thread's designation, as the screw records it (`M6`).",
      "type": "string"
    },
    "engagement_length_mm": {
      "description": "How far the two threads overlap along their common axis (mm).",
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "a",
    "b",
    "designation",
    "engagement_length_mm"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /properties/thread_engagements `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "The pairs of `overlaps` and `near` that are a threaded part in a tapped hole of its own\nthread. Absent when there are none; left out of those two lists with\n`ignore_thread_engagement`.",
  "items": {
    "$ref": "#/$defs/ThreadEngagement"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
