{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "assembly.constraint.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-assembly.constraint.edit.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/assembly.constraint.edit.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/warnings/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /description `

**0.77.0**

```json
"What `joint.edit` returns: the edited joint, the joints that disagree with the solved\nplacement, and those the solve could not apply. Unless `quiet`, also each occurrence's degrees\nof freedom and the occurrences fixed in place."
```

**0.79.0**

```json
"What `joint.edit` returns: the edited joint, the joints that disagree with the solved\nplacement, and those the solve could not apply. Unless `quiet`, also each occurrence's degrees\nof freedom and the occurrences fixed in place. Its `warnings` also name each value that a\ndrawing view's position or a kept motion trace had and the joint's new type has not."
```

#### Value pair 2: ` /properties/warnings/description `

**0.77.0**

```json
"Both sides moved to other faces with `flip` left out while the joint has `flip: true`: that\nflip was set for the old faces and may turn b over on the new ones. Left out when there is\nnone."
```

**0.79.0**

```json
"Both sides moved to other faces with `flip` left out while the joint has `flip: true`: that\nflip was set for the old faces and may turn b over on the new ones. Also each motion study\nkey that a changed type moved to another value of the joint, or dropped. Left out when there\nis none."
```

Native metadata comparison only; runtime compatibility is not verified.
