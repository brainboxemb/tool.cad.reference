{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sheet.flange — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-sheet.flange.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sheet.flange.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"base: sketch + profiles? (omitted: nested outlines keep holes; rule?, flip?) | contour: sketch + curves (open chain of lines and tangent arcs) + distance; radius? (default: rule); orientation?: center|side1|side2 (where the contour lies across the sheet thickness; default side1); symmetric?: bool (the distance each way across the sketch plane; total width is twice the distance); rule?, flip?, reverse? | edge: edges: [[x,y,z] on top/bottom edges, or {point: [x,y,z], angle?, height?, segments?} for an edge with its own angle and height, or split into 1…64 segments [{from, to, angle?, height?, flip?}] that tile the stretch the sheet still has there (from, to are fractions 0…1 of it, first from 0, last to 1; consecutive segments that match make one bend)] + height (along the flange, to its far edge), angle? (default 90 deg), radius? (default: rule), height_from?: outer|inner|tangent (where the height is measured from: the outer virtual sharp (default), the inner virtual sharp, or past 90 deg the line square to the flange touching the bend's outside (tangent; up to 90 deg the outer sharp)), position?: inside|outside|middle|material_outside|tangent (where the bend starts: the outer virtual sharp on the edge (default), the bend starting at the edge (bend_outside is the same), half way, the inner virtual sharp on the edge, or the bend's outer face tangent to the edge's face (below 90 deg the bend's end on that face)), offset? (how far each bend moves out past its position, the panel growing by that strip; negative moves it in; default 0), start_setback?, end_setback? (how far each flange, its bend with it, stops short of its edge's start and end, the start met first walking along the edge with the sheet on the left; only at an end no other edge of the feature meets, a corner between two of its edges closing as without them; the rule's bend relief is cut beside each end it stops short of, or where the sheet runs on less than its width past the end, the sheet is cut back to the bend's tangent line; default 0), start_extension?, end_extension? (how far each flange's flat runs on past its bend's start and end, at the same ends, the bend staying as long as the edge; default 0), flip?, body?, corner_relief_shape?: notch|round|rectangular|tear and corner_relief? (size across): the relief at the corners these flanges make (default: the rule's); bend_relief_shape?: rectangular|obround|tear (the relief beside a bend's end where the sheet runs on past it; default: the rule's); then?: [{angle?, height, flip?}] further bends (at most 16), each a flange on the far edge of the one before, flip: true turns that bend the other way (edge only); type?: base|edge|contour (default from the inputs); name?, body_name? (the new body). Thickness, K-factor and bend radius come from the rule (sheet.manage_rules); passing them here is refused, and so is the corner or bend relief on a base or contour flange"
```

**0.61.0**

```json
"base: sketch + profiles? (omitted: nested outlines keep holes; rule?, flip?) | contour: sketch + curves (open chain of lines and tangent arcs) + distance; radius? (default: rule); orientation?: center|side1|side2 (where the contour lies across the sheet thickness; default side1); symmetric?: bool (the distance each way across the sketch plane; total width is twice the distance); rule?, flip?, reverse? | edge: edges: [[x,y,z] on top/bottom edges, or {point: [x,y,z], angle?, height?, segments?} for an edge with its own angle and height, or split into 1…64 segments [{from, to, angle?, height?, flip?}] that tile the stretch the sheet still has there (from, to are fractions 0…1 of it, first from 0, last to 1; consecutive segments that match make one bend)] + height (along the flange, to its far edge), angle? (default 90 deg), radius? (default: rule), height_from?: outer|inner|tangent (where the height is measured from: the outer virtual sharp (default), the inner virtual sharp, or past 90 deg the line square to the flange touching the bend's outside (tangent; up to 90 deg the outer sharp)), position?: inside|outside|middle|material_outside|tangent (where the bend starts: the outer virtual sharp on the edge (default), the bend starting at the edge (bend_outside is the same), half way, the inner virtual sharp on the edge, or the bend's outer face tangent to the edge's face (below 90 deg the bend's end on that face)), offset? (how far each bend moves out past its position, the panel growing by that strip; negative moves it in; default 0), start_setback?, end_setback? (how far each flange, its bend with it, stops short of its edge's start and end, the start met first walking along the edge with the sheet on the left; only at an end no other edge of the feature meets, a corner between two of its edges closing as without them; the rule's bend relief is cut beside each end it stops short of, or where the sheet runs on less than its width past the end, the sheet is cut back to the bend's tangent line; default 0), start_extension?, end_extension? (how far each flange's flat runs on past its bend's start and end, at the same ends, the bend staying as long as the edge; default 0), flip?, body?, corner_relief_shape?: notch|round|rectangular|tear and corner_relief? (size across): the relief at the corners these flanges make (default: the rule's); bend_relief_shape?: rectangular|obround|tear (the relief beside a bend's end where the sheet runs on past it; default: the rule's); then?: [{angle?, height, flip?}] further bends (at most 16), each a flange on the far edge of the one before, flip: true turns that bend the other way (edge only); profile?: sketch (one closed profile on the flange's plane, bottom line on the edge: the flange's outline past the bend, its holes cut-outs, its stretch of the edge and its height; one plain edge) or profile_sketch?: true (draw that sketch first, a rectangle edge-long and `height` high on the flange's face, four joined lines with no constraints or dimensions; edit it to reshape the flange) (edge only); type?: base|edge|contour (default from the inputs); name?, body_name? (the new body). Thickness, K-factor and bend radius come from the rule (sheet.manage_rules); passing them here is refused, and so is the corner or bend relief on a base or contour flange"
```

Native metadata comparison only; runtime compatibility is not verified.
