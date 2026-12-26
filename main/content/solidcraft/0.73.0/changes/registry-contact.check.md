{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "contact.check — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-contact.check.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/contact.check.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Contact", "in_menu": false, "label": "Contact", "tab": "Assemble"}, {"group": "Check", "in_menu": false, "label": "Contact", "tab": "Inspect"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"→ pairs in contact sets that pass through each other now"
```

**0.73.0**

```json
"→ collisions: [{a, b, depth_mm}], one for each pair of bodies whose boundary penetrates the other body beyond the contact tolerance, in two occurrences of one unsuppressed contact set (under Enable All Contact, in any two occurrences). Coincident boundaries have zero penetration. A pair the depth search gives no bound for (a body with an offset or other procedural face, or the command's depth work ran out) is decided by the volume the bodies share: any shared volume, coincident copies included, is a collision. Each set lists its own pairs. a and b name the occurrences. depth_mm is the measured depth or its lower bound if the pair could not be measured completely (0 for a pair decided by shared volume). unchecked?: [{occurrence, body, code, reason}], bodies checked only partly or skipped. The code is mesh (a mesh body), placement (invalid placement), overlap (incomplete overlap measurement) or not_in_component (a body in no component under Enable All Contact; occurrence is empty). reason explains the code in English. While contact is off, collisions is empty and unchecked is absent."
```

Native metadata comparison only; runtime compatibility is not verified.
