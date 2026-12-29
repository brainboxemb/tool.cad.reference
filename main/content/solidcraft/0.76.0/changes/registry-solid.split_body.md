{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "solid.split_body — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-solid.split_body.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.split_body.md)

## Registry fields

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.75.0**

```json
"body: name; keep_name_at?: [x,y,z] world point on or inside the piece that should keep the original body's name; trim_planes?: [planes] (one or more, timeline.redefine also accepts {saved_plane: zero-based index} to reuse a plane of the edited split), trim_piece?: {sides: [bool], at?: [x,y,z]} (keep the piece on the chosen side of each plane, true for positive; at distinguishes disconnected pieces in the body's frame; omit trim_piece to split into all pieces) — or plane: XY|XZ|YZ|plane name|{origin, normal} — or tool: {body, point} (a face of a body, its surface extended), tool_plane?: bool (default false; true uses only that face's infinite plane and follows the face), tool_sheet?: extended|faces|body (body: the whole tool body as it is, a surface body or a solid; a solid leaves the part inside it and the rest), tool_bodies?: [names], tool_body_features?: [id|name] (upstream features whose live bodies cut whole) — or sketch: id, line?: curve id, curves?: [curve ids] (sketch curves joined end to end into one chain, swept along the sketch's normal through the body, open ends continued along their tangents past it; one straight line splits as its plane), extend?: bool (default true; false cuts with the curves as drawn, refused where they do not cut through), whole_curves?: bool (default true: each run of spans of one spline or ellipse cuts as one face; false: a face per span, as splits saved before it keep); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

**0.76.0**

```json
"body: name; keep_name_at?: [x,y,z] world point on or inside the piece that should keep the original body's name (default: the largest piece, or the part inside a solid that cuts whole); trim_planes?: [planes] (one or more, timeline.redefine also accepts {saved_plane: zero-based index} to reuse a plane of the edited split), trim_piece?: {sides: [bool], at?: [x,y,z]} (keep the piece on the chosen side of each plane, true for positive; at distinguishes disconnected pieces in the body's frame; omit trim_piece to split into all pieces) — or plane: XY|XZ|YZ|plane name|{origin, normal} — or tool: {body, point} (a face of a body, its surface extended), tool_plane?: bool (default false; true uses only that face's infinite plane and follows the face), tool_sheet?: extended|faces|body (body: the whole tool body as it is, a surface body or a solid; a solid leaves the part inside it and the rest), tool_bodies?: [names], tool_body_features?: [id|name] (upstream features whose live bodies cut whole) — or sketch: id, line?: curve id, curves?: [curve ids] (sketch curves joined end to end into one chain, swept along the sketch's normal through the body, open ends continued along their tangents past it; one straight line splits as its plane), extend?: bool (default true; false cuts with the curves as drawn, refused where they do not cut through), whole_curves?: bool (default true: each run of spans of one spline or ellipse cuts as one face; false: a face per span, as splits saved before it keep); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

Native metadata comparison only; runtime compatibility is not verified.
