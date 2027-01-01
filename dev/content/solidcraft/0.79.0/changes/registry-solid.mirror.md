{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "solid.mirror — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-solid.mirror.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.mirror.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"features: [names] | bodies: [names] (combine?: join with the original; placements?: [[occurrence ids]] one per body to pick exact placements); plane: XY|XZ|YZ|construction plane name or id|{face, body?, index?, path?, fixed?}|{origin, normal}|{origin, x_dir, y_dir} (follows a picked face, a construction plane or length expressions in an explicit origin) | components: [component or occurrence names] places whole components again as their mirror image (as?: instance|opposite_hand; symmetry?: auto|X|Y|Z; follow?: bool; see component.mirror); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

**0.79.0**

```json
"features: [names or ids] | bodies: [names] (combine?: join with the original; placements?: [[occurrence ids]] one per body to pick exact placements); plane: XY|XZ|YZ|construction plane name or id|{face, body?, index?, path?, fixed?}|{origin, normal}|{origin, x_dir, y_dir} (follows a picked face, a construction plane or length expressions in an explicit origin) | components: [component or occurrence names] places whole components again as their mirror image (as?: instance|opposite_hand; symmetry?: auto|X|Y|Z; follow?: bool; see component.mirror); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

Native metadata comparison only; runtime compatibility is not verified.
