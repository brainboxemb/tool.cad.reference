{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "joint.solve — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-joint.solve.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/joint.solve.md)

[Current command](../commands/joint.solve.md)

## Registry fields

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` params ` | ` "re-place the occurrences from the joints → conflicts, errors, dof" ` | ` "re-place the occurrences from the joints; quiet?, dof_free_only? (dof lists only occurrences that can still move; omitted.dof counts the rest) → conflicts, errors, dof" ` |

Native metadata comparison only; runtime compatibility is not verified.
