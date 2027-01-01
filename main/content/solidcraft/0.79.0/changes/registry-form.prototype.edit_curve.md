{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "form.prototype.edit_curve — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-form.prototype.edit_curve.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/form.prototype.edit_curve.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.prototype.edit_curve",
  "label": "Edit Form by Curve",
  "panel": "",
  "params": "edges: [[a,b]] Form edges that join end to end into one chain, open or closed; handles?: 2..16 on an open chain, 3..16 on a closed one, at most the chain's points (5 open, 6 closed, fewer on a shorter chain); positions?: [[x,y,z]] mm, one per handle in the chain's order (the handles that bring the curve nearest the chain as it is); points?: surface|control; on_curve?: bool (false). The curve is the smooth spline through the handles; handle j has the place along the curve that chain point stations[j] has along the chain. Every chain point keeps its offset from the curve: it moves by as much as the curve has moved at its own place along the chain since it was fitted, so the fitted curve moves nothing; with on_curve the points go onto the curve there, which evens the chain out. The reply's edit_curve gives vertices (the chain in order), closed, handles, stations, curve (a polyline to draw) and held (frozen points and the rim of a Form Surface, which the curve does not move; a frozen point keeps its control point, and the surface there still follows the points moved beside it). Symmetry partners follow. A chain that is its own image under the Form's symmetry has handles that are images of each other: positions that are not meet at their mean, one at a point on the plane or axis goes onto it, and the handles are told as used; a chain that holds partners of its points without being its own image is refused. The handles of a chain that is its own image under the Form's symmetry: an even count where no point stays in place, a multiple of the sectors on a ring around the axis; omitted, the nearest count that has such places. One undoable edit; a chain that would not move is left as it is.",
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
