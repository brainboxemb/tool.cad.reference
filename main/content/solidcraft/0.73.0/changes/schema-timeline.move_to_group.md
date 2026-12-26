{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "timeline.move_to_group — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-timeline.move_to_group.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.move_to_group.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.61.0**

```json
"Move features, joints and folders into a timeline folder, or to the top level. They leave the\nfolders they were in, and each folder must still hold one unbroken run of features. Give at\nleast one of `features`, `joints` and `groups`. One undo step."
```

**0.73.0**

```json
"Move features, joints and folders into a timeline folder, or to the top level. They leave the\nfolders they were in, and each folder must still hold one unbroken run of features. Features\nmoved to the top level from the middle of a folder go right after that folder; refused when a\nfeature that worked would fail there, or when an active one would end up behind the history\nmarker. Give at least one of `features`, `joints` and `groups`. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
