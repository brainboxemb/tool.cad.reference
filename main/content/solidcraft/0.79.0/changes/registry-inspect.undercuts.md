{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.undercuts — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-inspect.undercuts.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.undercuts.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "inspect.undercuts",
  "label": "Find Undercuts",
  "panel": "",
  "params": "body?: name (default: the only visible solid body); pull?: [x,y,z] (default [0,0,1]; the part is pulled both ways along it); max_steps?: whole number above 0 → body, pull, areas_mm2: {side_a, side_b, straight, undercut, possible_undercut, sealed, unchecked, approximate}, undercuts: [{face (as in model.faces), area_mm2, face_area_mm2, at: [x,y,z] (picks the face), blocked_by: [faces], approximate, error_estimate_mm2}], possible_undercuts: [the same], sealed: [faces], unchecked: [{face, area_mm2 (null: not known), reason: curved_face | unreadable | not_covered | behind_unchecked | work_limit}], free_tolerance_mm, steps, limit_reached, complete, clear. Reports what no parting surface can release. A part can be free here and still lock in a mold split at a flat plane. Free means free down to `free_tolerance_mm`; it is not a proof. Beside a sharp inner corner or a round face a wider strip of a wall can be missed. A face counts as running along the pull only within 0.000001 radians, so with a pull slightly off, one side of an upright wall can be an undercut: give `pull` with all its digits. The part is free of undercuts only when `clear` is true. Look at every place in `possible_undercuts`: it may be a real undercut or the method's own error. `approximate` areas come with `error_estimate_mm2`, an estimate and not a bound. It is null when it could not be worked out. `max_steps` ends a long check early and lists the rest under `unchecked`. Use it from a script, where nobody can press Stop. The faces' own areas and boxes are read first and are not counted, so a body of many thousand faces can take some seconds whatever the limit. A cone, ball, ring or free-form face is listed under `unchecked`, and so is what it may block. In the browser, and when the check runs on the window's own thread, a long check ends early and lists the rest there too. When `limit_reached` is true `unchecked` may still be empty, because the limit can also end the work on the errors: read `complete`. A curved face in a hollow without a way out is listed under `sealed`.",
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
