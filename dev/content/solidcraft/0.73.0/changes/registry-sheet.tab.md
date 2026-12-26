{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sheet.tab — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-sheet.tab.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sheet.tab.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Create", "in_menu": true, "label": "Tab", "tab": "Sheet Metal"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"sketch?: id|name (default: active or last sketch), drawn on a flat face of a sheet (either side) or in a plane level with one; profiles? (default: all): closed profiles touching or overlapping that face's outline; exact_regions?: bool (as solid.extrude); body? (default: the sheet whose face the profile meets). The profile's area joins that panel of the same body through the sheet's thickness (no new body): it unfolds with its panel, and later flanges, hems and folds can use its edges. Refused when the profile doesn't meet the face, adds nothing, reaches into a bend zone, would overlap another panel once folded or flat or would join more than one panel, or the sheet is unfolded"
```

**0.73.0**

```json
"sketch?: id|name (default: active or last sketch), drawn on a flat face of a sheet (either side) or in a plane level with one; profiles? (default: all): closed profiles touching or overlapping that face's outline; exact_regions?: bool (as solid.extrude); body? (default: the sheet whose face the profile meets). The profile's area joins that panel of the same body through the sheet's thickness (no new body): it unfolds with its panel, and later flanges, hems and folds can use its edges. Refused when the profile doesn't meet the face, adds nothing, reaches into a bend zone, would overlap another panel once folded or flat or would join more than one panel, or the sheet is unfolded; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

Native metadata comparison only; runtime compatibility is not verified.
