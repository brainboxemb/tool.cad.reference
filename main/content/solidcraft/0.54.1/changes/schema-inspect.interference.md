{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "inspect.interference — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-inspect.interference.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/inspect.interference.md)

[Current command](../commands/inspect.interference.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/ignore_thread_engagement ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/ignore_thread_engagement `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "default": null,
  "description": "True leaves out of `interferences` a threaded part in a tapped hole of its own thread\n(same designation, same axis, threads overlapping along it): the screw of the library and\nits tapped hole share the thread's volume by design. They stay listed in\n`thread_engagements`. Default false: they are reported as any other pair.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/ThreadEngagement ` | See value pair 1 | See value pair 1 |
| ` /properties/thread_engagements ` | See value pair 2 | See value pair 2 |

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

#### Value pair 2: ` /properties/thread_engagements `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "The pairs of `interferences` that are a threaded part in a tapped hole of its own thread.\nAbsent when there are none; left out of `interferences` and `count` with\n`ignore_thread_engagement`.",
  "items": {
    "$ref": "#/$defs/ThreadEngagement"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
