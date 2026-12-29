{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "surface.stitch — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-surface.stitch.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.stitch.md)

## Registry fields

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.75.0**

```json
"bodies: [names] (surfaces sewn into the first; a solid when they close; solids that overlap by more than a hair are refused: join those with solid.combine); tolerance?: expr (default: tight); allow_open?: bool (default false; suppress the open-boundary warning for an intentionally open sheet); stays_surface?: bool (default false: a result whose shells close is a solid; true keeps it a closed surface body until a Stitch without it); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

**0.76.0**

```json
"bodies: [names] (surfaces sewn into the first; a solid when they close; solids that overlap by more than a hair are refused: join those with solid.combine); tolerance?: expr (default: tight); allow_open?: bool (default false; suppress the open-boundary warning for an intentionally open sheet); stays_surface?: bool (default false: a result whose shells close is a solid; true keeps it a closed surface body until a Stitch without it); faces_one_way?: bool (default true: two sheets that run on into each other across a seam a third ends on are joined there, so they face the same way whatever the order; false: sewn in the order they come, as features saved before it keep); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

Native metadata comparison only; runtime compatibility is not verified.
