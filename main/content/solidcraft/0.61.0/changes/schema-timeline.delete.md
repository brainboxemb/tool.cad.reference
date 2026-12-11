{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "timeline.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-timeline.delete.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.delete.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.57.0**

```json
"Delete features, and the timeline folders given with their features, joints and nested\nfolders, as one undo step. A sketch takes the features built on\nit with it, and a feature that owns a component takes the component's contents; later\nfeatures that fail without a deleted one stay and are named in `failing`. Give at least one of\n`feature`, `features` and `groups`."
```

**0.61.0**

```json
"Delete features, and the timeline folders given with their features, joints and nested\nfolders, as one undo step. A sketch takes the features built on\nit with it. An inserted file's Import, or a linked design's, that is still in the component\nit made takes that component with it: its features, placements and joints. Moved into another\ncomponent, it goes alone. Later\nfeatures that fail without a deleted one stay and are named in `failing`. Give at least one of\n`feature`, `features` and `groups`."
```

Native metadata comparison only; runtime compatibility is not verified.
