{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "surface.trim — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-surface.trim.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.trim.md)

## Registry fields

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.75.0**

```json
"body: surface name; plane: XY|XZ|YZ|plane name|{origin, normal} or tool: {body} (the whole bounded cutting sheet) | {body, point} (a face, its surface extended) or curves: {sketch, curves?: [curve ids] (chains of curves meeting end to end; default every curve), direction?: normal|face_normal|[x,y,z] (swept onto the surface along the sketch's normal, the default, or this direction; face_normal: projected along the surface's own normal, each point of a curve to its nearest point of the surface, and `keep` picks regions)}; keep: [x,y,z] (a point on the side to keep) or [[x,y,z], ...] (points on the regions to keep: the pieces that hang together once cut). Mutual trim: with: another surface (either or both may have several faces; leave out plane, tool and curves), or a list of surfaces [names] (every surface, `body` included, trimmed by each of the others as two are), keep_with: [x,y,z] or [[x,y,z], ...] (what to keep of it, as `keep` says of `body`; with a list in `with`, one such entry per surface, in order; where the other has faces on several surfaces, each point keeps the connected piece nearest it, and a point on the cut is refused); each is cut where the other meets it: by the other's surface (extended) when the other is one face or all its faces lie on one surface (coplanar stitched patches), else by the other's whole bounded sheet as it is, which must cut it through (a sheet that meets it only inside is refused); extend?: bool (default false; only with `with`: the side of a surface that stops short of the other, nearest the other, is continued naturally up to the other's surface, or up to its sheet as it is where its faces lie on several surfaces, which is refused where part of the extension would pass beside that sheet); stitch?: bool (default false; only with `with`: the kept pieces sewn into `body`, `with` then gone; refused where they share no edge, or where several surfaces don't all join into one); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

**0.76.0**

```json
"body: surface name; plane: XY|XZ|YZ|plane name|{origin, normal} or tool: {body} (the whole bounded cutting sheet) | {body, point} (a face, its surface extended) or curves: {sketch, curves?: [curve ids] (chains of curves meeting end to end; default every curve), direction?: normal|face_normal|[x,y,z] (swept onto the surface along the sketch's normal, the default, or this direction; face_normal: projected along the surface's own normal, each point of a curve to its nearest point of the surface, and `keep` picks regions)}; keep: [x,y,z] (a point on the side to keep) or [[x,y,z], ...] (points on the regions to keep: the pieces that hang together once cut). Mutual trim: with: another surface (either or both may have several faces; leave out plane, tool and curves), or a list of surfaces [names] (every surface, `body` included, trimmed by each of the others as two are), keep_with: [x,y,z] or [[x,y,z], ...] (what to keep of it, as `keep` says of `body`; with a list in `with`, one such entry per surface, in order; where the other has faces on several surfaces, each point keeps the connected piece nearest it, and a point on the cut is refused); each is cut where the other meets it: by the other's surface (extended) when the other is one face or all its faces lie on one surface (coplanar stitched patches), else by the other's whole bounded sheet as it is, which must cut it through (a sheet that meets it only inside is refused); extend?: bool (default false; only with `with`: the side of a surface that stops short of the other, nearest the other, is continued naturally up to the other's surface, or up to its sheet as it is where its faces lie on several surfaces, which is refused where part of the extension would pass beside that sheet); stitch?: bool (default false; only with `with`: the kept pieces sewn into `body`, `with` then gone, as a Stitch of the kept pieces makes it: where a piece ends on the middle or a seam of another, whose edge there already joins two faces, the faces are not all joined and the warning says so; refused where they meet along no edge, or where several surfaces don't all join into one); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

Native metadata comparison only; runtime compatibility is not verified.
