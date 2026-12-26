{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "joint.as_built — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-joint.as_built.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.as_built.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Joints", "in_menu": false, "label": "As-Built", "tab": "Assemble"}, {"group": "Joints", "in_menu": false, "label": "As-Built", "tab": "Assemble Mode"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"type, a: occurrence, b: occurrence (stay where they are); at?: joint origin (default: b's origin) — the joint's frame; one on a or b is kept on its face or hole there, so the joint follows it as the design changes; name?; limits?: [[min, max] | null…]; quiet?: bool"
```

**0.73.0**

```json
"type, a: occurrence, b: occurrence (stay where they are); at?: joint origin (default: b's origin) — the joint's frame; one on a or b is kept on its face or hole there, so the joint follows it as the design changes (a circle's: with the other part's hole or pin centred there on the same axis, if it has one); name?; limits?: [[min, max] | null…]; quiet?: bool"
```

Native metadata comparison only; runtime compatibility is not verified.
