{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "parameters.change — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-parameters.change.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/parameters.change.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"name, expression (number or text), value?: another name for expression (read when expression is not given as a number or text), unit?: a unit expressions know (mm, in, deg, kg, mm³, m²…; every one is listed in docs/book/src/guide/parameters.md), \"\" or text (new parameters default to their value's kind's unit, a length the design's units; a text parameter's expression is its text, quotes round it optional, or a words expression it is built from, which it follows: 'STRIP-' + number(k, 0); sketch texts' words are built from it), comment?, favorite?: bool, new_name?: rename (references follow; an expression `new = value` renames to `new` and sets value, or sets `new` when the expression is just `new`); or delete: name; or changes: {name: expression, …} (existing parameters, checked together and rebuilt once, all or nothing) → changed?: {name: value} (with changes), recomputed: features rebuilt, restored: features whose earlier result for the same inputs was reused (e.g. a value set back), warnings?: [{feature, warning}] (the features whose warning the change gave, changed or ended: the warning now, null when it ended), switched?: [{feature, name, suppressed}] (the configuration rules that switch a feature's suppression and read a parameter whose value changed run in their order, as on activation; driven parameters and restrictions wait for a configuration edit or activation), mate_warnings?: [one line for each assembly joint that held before and no longer does after the value changed: its name, the occurrences it joins and how far off it is, in the design's length unit; the change is kept; left out when every joint holds], lost_with_copies?: [{sketch, constraint, type}] (the sketch constraints and dimensions that were on copies a sketch pattern no longer makes: they went with the copies)"
```

**0.79.0**

```json
"name, expression (number or text, including a signed diameter taper ratio such as -1:10 for a two-line sketch angle), value?: another name for expression (read when expression is not given as a number or text), unit?: a unit expressions know (mm, in, deg, kg, mm³, m²…; every one is listed in docs/book/src/guide/parameters.md), \"\" or text (new parameters default to their value's kind's unit, a length the design's units; a sketch dimension keeps the one given, as a user parameter does; for a feature's size it goes with a plain number, and is refused where it would change another expression; a text parameter's expression is its text, quotes round it optional, or a words expression it is built from, which it follows: 'STRIP-' + number(k, 0); sketch texts' words are built from it), comment?, favorite?: bool, new_name?: rename (references follow; an expression `new = value` renames to `new` and sets value, or sets `new` when the expression is just `new`); or delete: name; or changes: {name: expression, …} (existing parameters, checked together and rebuilt once, all or nothing) → changed?: {name: value} (with changes), recomputed: features rebuilt, restored: features whose earlier result for the same inputs was reused (e.g. a value set back), warnings?: [{feature, warning}] (the features whose warning the change gave, changed or ended: the warning now, null when it ended), switched?: [{feature, name, suppressed}] (the configuration rules that switch a feature's suppression and read a parameter whose value changed run in their order, as on activation; driven parameters and restrictions wait for a configuration edit or activation), mate_warnings?: [one line for each assembly joint that held before and no longer does after the value changed: its name, the occurrences it joins and how far off it is, in the design's length unit; the change is kept; left out when every joint holds], lost_with_copies?: [{sketch, constraint, type}] (the sketch constraints and dimensions that were on copies a sketch pattern no longer makes: they went with the copies)"
```

Native metadata comparison only; runtime compatibility is not verified.
