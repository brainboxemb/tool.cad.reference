{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "motion.play — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-motion.play.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/motion.play.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /description ` | ` "Play a motion study: set its joints to the study's values at one step (contact sets stop them\nwhere parts would pass through each other), and report where the parts went. One undo step." ` | `` "Play a motion study: set its joints to the study's values at one step (contact sets stop them\nwhere parts would pass through each other), and report where the parts went. One undo step,\nor with `preview` none: the step is only shown." `` |
| ` /properties/preview ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/preview `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "default": null,
  "description": "True: only show the step, as a joint drag shows its frames: the design, its history and\nits file stay as they are, so the step adds no undo step and is not autosaved, and\n`positions` is empty. For playing a study live, step after step. A play without `preview`\napplies its step and ends the preview. Studies that key configurations or parameters\ncan't be previewed. Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/positions/description ` | `` "Where the occurrences are now: every one, or with `quiet` only those that moved." `` | `` "Where the occurrences are now: every one, or with `quiet` only those that moved; with\n`preview` none." `` |

Native metadata comparison only; runtime compatibility is not verified.
