{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "form.prototype.cage_check — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/registry-form.prototype.cage_check.html"
}

**Added** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

[Current command](../commands/form.prototype.cage_check.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "form.prototype.cage_check",
  "label": "Check Form Cage",
  "panel": "",
  "params": "No parameters. Changes nothing. Where the active Form's cage is irregular, which is where its surface tends to ripple, for the whole Form (both sides of a mirror): star_points (point IDs where, in the cage the subdivision runs on, other than four edges meet, or more than three on an open rim, with valence and rim; one inside a dissolved region is listed though no face names it), n_gons (faces with other than four sides; a refined Form, or one with a dissolved edge, has none), t_points (points on the side of a refined Form's face where an edge of a finer neighbour ends), free_edges ([a,b], edges of one face) and open_rims (how many rims they make). The IDs are the ones the selection and the other Form commands take.",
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
