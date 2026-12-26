{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "timeline.group — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-timeline.group.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.group.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/parent/description ` | `` "The folder to put the new one in, by id. Default: the top level. `null` is read as absent." `` | `` "The folder to put the new one in, by id; `null` is the top level. Default: the innermost\nfolder that already holds all of `features` and `groups`, or the top level when none does." `` |

#### Value pair 1: ` /description `

**0.61.0**

```json
"Make a new timeline folder holding features, joints and other folders, inside another folder\nor at the top level. The features and joints leave any other folder they were in. Each folder\nmust hold one unbroken run of features, so the features given must be next to each other in\nthe history. One undo step."
```

**0.73.0**

```json
"Make a new timeline folder holding features, joints and other folders, inside another folder\nor at the top level. Features that are all in one folder get theirs inside that folder. The\nfeatures and joints leave any other folder they were in. Each folder must hold one unbroken\nrun of features, so the features given must be next to each other in the history. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
