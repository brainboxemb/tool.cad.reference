{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "joint.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-joint.edit.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/joint.edit.md)

[Current command](../commands/joint.edit.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.54.1**

```json
"joint; a?, b?: joint origins as joint.create takes them (a side left out keeps its place; the two must stay on different occurrences); translate_world?: [dx,dy,dz] mm in world coordinates, shifting b relative to a (plain rigid joint only; not with a, b, type or offsets), type?, flip?, offset_x?, offset_y? (plain joints only; a number, or an expression the joint then follows), offset?, angle? (a number, or an expression the joint then follows), suppressed?, name?; the joint re-solves, keeping its limits and expressions (a relation's values start again where its parts are); an edit that places it again (not a rename alone) meets a loop it closes as joint.create does, turning an angle a half turn where only that meets it"
```

**0.56.0**

```json
"joint; a?, b?: joint origins as joint.create takes them (a side left out keeps its place; the two must stay on different occurrences); translate_world?: [dx,dy,dz] mm in world coordinates, shifting b relative to a (plain rigid joint only; not with a, b, type or offsets), keep_in_place?: bool (default false; true derives flip, offset, offset_x/offset_y, angle and relation values from the current world poses so moving a/b or changing alignment/type keeps the parts in place; refuses if combined with offset/offset_x/offset_y/angle/flip/translate_world, expression-driven offsets/angle, or incompatible origins), type?, flip?, offset_x?, offset_y? (plain joints only; a number, or an expression the joint then follows), offset?, angle? (a number, or an expression the joint then follows), suppressed?, name?; the joint re-solves, keeping its limits and expressions (a relation's values start again where its parts are); an edit that places it again (not a rename alone) meets a loop it closes as joint.create does, turning an angle a half turn where only that meets it"
```

Native metadata comparison only; runtime compatibility is not verified.
