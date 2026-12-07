{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "parameters.change — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/registry-parameters.change.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/parameters.change.md)

[Current command](../commands/parameters.change.md)

## Registry fields

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` state ` | **Not present** | ` {"checked": null, "pressed": false} ` |

#### Value pair 1: ` params `

**0.56.0**

```json
"name, expression (number or text), unit?: a unit expressions know (mm, in, deg, kg, mm³, m²…; every one is listed in docs/book/src/guide/parameters.md), \"\" or text (new parameters default to their value's kind's unit, a length the design's units; a text parameter's expression is its text, quotes round it optional: sketch texts' words are built from it), comment?, favorite?: bool, new_name?: rename (references follow; an expression `new = value` renames to `new` and sets value, or sets `new` when the expression is just `new`); or delete: name; or changes: {name: expression, …} (existing parameters, checked together and rebuilt once, all or nothing) → changed?: {name: value} (with changes), recomputed: features rebuilt, restored: features whose earlier result for the same inputs was reused (e.g. a value set back), switched?: [{feature, name, suppressed}] (the configuration rules that switch a feature's suppression and read a parameter whose value changed run in their order, as on activation; driven parameters and restrictions wait for a configuration edit or activation)"
```

**0.57.0**

```json
"name, expression (number or text), unit?: a unit expressions know (mm, in, deg, kg, mm³, m²…; every one is listed in docs/book/src/guide/parameters.md), \"\" or text (new parameters default to their value's kind's unit, a length the design's units; a text parameter's expression is its text, quotes round it optional, or a words expression it is built from, which it follows: 'STRIP-' + number(k, 0); sketch texts' words are built from it), comment?, favorite?: bool, new_name?: rename (references follow; an expression `new = value` renames to `new` and sets value, or sets `new` when the expression is just `new`); or delete: name; or changes: {name: expression, …} (existing parameters, checked together and rebuilt once, all or nothing) → changed?: {name: value} (with changes), recomputed: features rebuilt, restored: features whose earlier result for the same inputs was reused (e.g. a value set back), switched?: [{feature, name, suppressed}] (the configuration rules that switch a feature's suppression and read a parameter whose value changed run in their order, as on activation; driven parameters and restrictions wait for a configuration edit or activation)"
```

Native metadata comparison only; runtime compatibility is not verified.
