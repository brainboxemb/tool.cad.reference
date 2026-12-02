{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "explode.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-explode.create.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/explode.create.md)

[Current command](../commands/explode.create.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/scale/description ` | `` "For the automatic view: how far each occurrence is pushed away from the assembly's\ncentre, as a multiple of its offset from it (a number from -100 to 100). Default: 1.\nNot read, and so not checked, when `moves` is given." `` | `` "For the automatic view: how far each occupied sibling group moves away from their\nmean centre, as a multiple of its offset (a number from -100 to 100). Default: 1.\nNot read, and so not checked, when `moves` is given." `` |

#### Value pair 1: ` /description `

**0.52.0**

```json
"Make an exploded view: occurrences moved apart, shown with `explode.show`. The design keeps\nits placements. One undo step. With `moves`, each occurrence moves as given; without, every\ntop-level occurrence is pushed away from the assembly's centre by `scale` times its offset."
```

**0.53.0**

```json
"Make an exploded view: occurrences moved apart, shown with `explode.show`. The design keeps\nits placements. One undo step. With `moves`, each occurrence moves as given; otherwise,\noccupied groups immediately below the common enclosing occurrence move away from their\nmean centre by `scale` times their offset."
```

Native metadata comparison only; runtime compatibility is not verified.
