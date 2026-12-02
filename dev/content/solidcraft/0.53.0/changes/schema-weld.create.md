{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "weld.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-weld.create.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/weld.create.md)

[Current command](../commands/weld.create.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/WeldPickParams/properties/body/description ` | ` "Model body name for an edge or face. A body/index pair alone means a face in groove/area groups, otherwise an edge." ` | ` "Model body name for an edge or face. A body/index pair alone means a face in groove/area/backing groups, otherwise an edge." ` |
| ` /properties/picks/description ` | ` "Pick groups: line, groove, point, hole, ring or area. Default: empty." ` | ` "Pick groups: line, groove, point, hole, ring, area or backing (the face of a butt weld's\nbacking strip, with a backing root). Default: empty." ` |
| ` /properties/root/description ` | ` "Butt root: as_welded (default), melt_through or backing_run." ` | ` "Butt root: as_welded (default), melt_through, backing_run, backing_permanent (backing strip\nleft in place, ISO 2553 M) or backing_removable (taken off after welding, MR)." ` |

Native metadata comparison only; runtime compatibility is not verified.
