{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "component.metadata.set — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-component.metadata.set.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/component.metadata.set.md)

[Current command](../commands/component.metadata.set.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.54.1**

```json
"component: id or name (not the root: use document.metadata.set, which takes material and finish too); part_number?, description?, revision?: text (empty or null removes); finish?: text, the part's finish, free (\"powder coat, RAL 9005, matt\", \"zinc plate, clear\", \"#4 brushed\"; empty or null removes it); bom_type?: normal|phantom|reference|purchased|inseparable (empty or null: normal); material?: text, a static material: what its bill of materials rows say it is made of, in place of its bodies' materials (it doesn't change the mass; empty or null clears it); bom_quantity?: an expression, what one placement means in a bill of materials: a number of pieces (\"4\") or a length (\"2.5 m\", \"2 * span + 50 mm\"), evaluated with the design's parameters, above 0 (empty or null removes it: one piece); virtual?: true|false (a component with no geometry, such as grease or a label: it can't be the active component or hold bodies, sketches or components); values?: {key: value} (SolidCraft's keys, as document.metadata's properties lists them (material and finish too), bom_type, bom_quantity, virtual, or a reverse-DNS key holding an object); properties?: {name: text, …} (free properties; empty or null removes); name_split?: {separator, left_property, right_property} derives missing drawing properties from the current name, split at the first literal separator (null removes the rule). All or nothing, one undo step → component, metadata, properties, name_split?, changed: [keys]"
```

**0.56.0**

```json
"component: id or name (not the root: use document.metadata.set, which takes material and finish too); part_number?, description?, revision?: text (empty or null removes); part_number_expression?: a text expression the part number follows as parameters change, as a sketch text's words (\"'STRIP-' + number(k, 0)\", or a text parameter's name; empty or null removes it and keeps the part number; a part_number given as text ends it); finish?: text, the part's finish, free (\"powder coat, RAL 9005, matt\", \"zinc plate, clear\", \"#4 brushed\"; empty or null removes it); bom_type?: normal|phantom|reference|purchased|inseparable (empty or null: normal); material?: text, a static material: what its bill of materials rows say it is made of, in place of its bodies' materials (it doesn't change the mass; empty or null clears it); bom_quantity?: an expression, what one placement means in a bill of materials: a number of pieces (\"4\") or a length (\"2.5 m\", \"2 * span + 50 mm\"), evaluated with the design's parameters, above 0 (empty or null removes it: one piece); virtual?: true|false (a component with no geometry, such as grease or a label: it can't be the active component or hold bodies, sketches or components); values?: {key: value} (SolidCraft's keys, as document.metadata's properties lists them (material and finish too), bom_type, bom_quantity, virtual, or a reverse-DNS key holding an object); properties?: {name: text, …} (free properties; empty or null removes); name_split?: {separator, left_property, right_property} derives missing drawing properties from the current name, split at the first literal separator (null removes the rule). All or nothing, one undo step → component, metadata, properties, name_split?, changed: [keys]"
```

Native metadata comparison only; runtime compatibility is not verified.
