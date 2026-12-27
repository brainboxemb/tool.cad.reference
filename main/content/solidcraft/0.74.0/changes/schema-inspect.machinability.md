{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "inspect.machinability — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-inspect.machinability.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.machinability.md)

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /properties/warnings/description ` | `` "Cautions about what the check could not see: one line when `unjudged_faces` is not empty." `` | `` "Cautions about what the check could not see. With no body named, one line names the shown\nmesh and surface bodies it left out (the first ten, then a count). One line when\n`unjudged_faces` is not empty." `` |

Native metadata comparison only; runtime compatibility is not verified.
