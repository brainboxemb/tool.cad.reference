{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.from_net — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.from_net.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.from_net.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_fair",
  "id": "surface.from_net",
  "label": "Surface from Net",
  "panel": "",
  "params": "net: model.control_net's reply as it prints, or {control_points: [[[x,y,z], …], …] (control_points[i][j] the point of u index i and v index j, mm; at most 65536 in all and 16384 along u or v), degree: {u, v} (1…16), knots?: {u: […], v: […]} (count + degree + 1 each; left out: clamped uniform), distinct_knots?: {u: [{value, multiplicity}], v: […]}, weights?: [[w, …], …] (laid out as the points: a rational surface), frame?: world (default) | component}; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab). Makes a sheet body of one face on that surface over its whole parameter box: a polynomial net's points and knots, as stored in the active component's frame, are the face's bit for bit, a rational one's stored as x·w (one rounding each); unclamped knots are clamped first by knot insertion, no refit (clamped_input). The sheet faces ∂S/∂u × ∂S/∂v. A crease (an interior knot repeated degree times) is allowed and reported. The net is data, not expressions: it does not follow parameters. Refused with a code: too_many_points, count, degree, knot_count, knots, empty_domain, point (not finite or past 1e9 mm), weight, ragged, knots_too_close, split_knot, knots_disagree (knots and distinct_knots, count or surface not agreeing with the net), net (a field no net has, or of the wrong type), degenerate, internal_pole, invalid_sheet (the body check, which also refuses a net that doubles back on itself). → the feature's result, plus body, face_name, surface, degree {u,v}, count {u,v}, knots {u,v}, clamped_input {u,v}, closed {u,v}, poles [u_min|u_max|v_min|v_max], creases [{direction, value, multiplicity}], kink_findings, faces, edges, vertices, area_mm2, frame",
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
