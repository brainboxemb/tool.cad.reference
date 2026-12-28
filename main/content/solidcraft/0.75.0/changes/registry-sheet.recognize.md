{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "sheet.recognize — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-sheet.recognize.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/sheet.recognize.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"body (sheet metal already: a shell, a plate, an imported part, of one even thickness); face?: [x,y,z] on a face, or its name from model.faces, whose side is the sheet's surface (default: the body's largest face's side); skip?: [faces left out]; bends?: [[x,y,z] on sharp edges]; rule? | new_rule?: name (a new rule of the body's own thickness and the radius most of its modelled bends have, the rest the active rule's). (#6748) The body becomes the rule's sheet with no picks: a cylinder modelled between two planes is a bend, other cylinders and cones are rolls, every other sharp edge is cut open with the rule's gap but the `bends`; a body of walls of two thicknesses is refused, naming them (Convert takes its surfaces). sheet.measure_body reads what Recognize reads; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

**0.75.0**

```json
"body (sheet metal already: a shell, a plate, an imported part, of one even thickness); face?: [x,y,z] on a face, or its name from model.faces, whose side is the sheet's surface (default: the body's largest face's side); skip?: [faces left out]; bends?: [[x,y,z] on sharp edges]; rule? | new_rule?: name (a new rule of the body's own thickness and the radius most of its modelled bends have, the rest the active rule's); keep_radii?: bool (true: each bend modelled with its radius keeps it, for a part bent at several radii; default false: every bend takes the rule's). (#6748) The body becomes the rule's sheet with no picks: a cylinder modelled between two planes is a bend, other cylinders and cones are rolls, every other sharp edge is cut open with the rule's gap but the `bends`; a body of walls of two thicknesses is refused, naming them (Convert takes its surfaces). sheet.measure_body reads what Recognize reads; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

Native metadata comparison only; runtime compatibility is not verified.
