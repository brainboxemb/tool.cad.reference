{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "inspect.check_body — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-inspect.check_body.html"
}

**Added** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.check_body.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "inspect.check_body",
  "label": "Check Body",
  "panel": "",
  "params": "bodies?: [names] (default: every body of the design, hidden ones too); tiny_mm?: an edge shorter than this is a short_edge, default 0.05 → verdict: sound (nothing found) | usable (notes only) | errors | null (no error found, but not everything was checked), complete (every check ran on every body), bodies: [{body, closed (every edge has faces on both sides), errors, notes, findings: [{kind: invalid (the kernel's check refuses the body) | crossing (an edge runs through the inside of a face; the first one found) | open_edge (a face on one side only: an error on a body that should be closed, a note on a surface body) | crowded_edge (used more than twice) | short_edge, severity: error | note, edge?, face?, length_mm? (exact), at?: [x,y,z], why}] (errors first, at most 200), findings_total? (when the list is cut)}], not_checked?: [{body, why}] (a mesh body, or a check that could not run). Exact geometry only (reads only: nothing is repaired or changed)",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
