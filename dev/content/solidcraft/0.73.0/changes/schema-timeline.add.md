{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "timeline.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-timeline.add.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.add.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/format ` | See value pair 1 | See value pair 1 |
| ` /properties/format_pending ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /properties/format `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The design format the feature is written in, as a design file's `format` names it\n(`solidcraft/N`). The format steps between it and this build's run on the feature, as they\nrun on a design of that format as it opens, so a feature recorded by an older build keeps\nthe result it had there (#34235). A replayed script gives each step that names none its\n`about.format`. A format newer than this build's has no steps to run here, and the feature\nis read as this build reads its own. Default: this build's format.",
  "type": [
    "string",
    "null"
  ]
}
```

#### Value pair 2: ` /properties/format_pending `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The pending format changes the feature already has, as a design file's `format_pending`\nlists them (a replayed script's `about.format_pending`); only with `format`. Default: none.",
  "items": {
    "type": "string"
  },
  "maxItems": 1000,
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
