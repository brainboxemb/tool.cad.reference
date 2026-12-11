{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "frame.profile.insert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-frame.profile.insert.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/frame.profile.insert.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/SketchSolve/properties/planar_dof/description ` | ` "For a sketch with drawn 3D curves: the planar sketch's own degrees of freedom." ` | ` "For a sketch with drawn 3D curves, or with infinite lines whose points slide along\nthem: the planar sketch's own degrees of freedom, each such point's slide counted (#28843)." ` |

Native metadata comparison only; runtime compatibility is not verified.
