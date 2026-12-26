{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.inset — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.inset.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.inset.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_trim",
  "id": "surface.inset",
  "label": "Inset Surface",
  "panel": "",
  "params": "body (a surface body: every face of it, inset from the sheet's outline; where the outline passes from one face to the next it must run straight on, as a line into its round); distance: expr (more than 0: how far in from the sheet's outline, measured along it); keep: [x,y,z] or [[x,y,z]] (a point on the part to keep, at least the distance in from the edges; several points where what is left comes apart). The sheet trimmed back from its outline by the distance, its surfaces unchanged: each edge's offset along its face, rounded about each corner where the outline turns in; a hole grows by the distance. Refused where nothing that far from the outline is left at a point, never a band kept instead; on a sheet of several faces also, for now, where a hole or a notch lies nearer than the distance to an edge two faces share, or an end face is shorter than it; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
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
