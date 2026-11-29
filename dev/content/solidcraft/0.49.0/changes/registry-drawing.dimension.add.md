{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "drawing.dimension.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/registry-drawing.dimension.add.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/drawing.dimension.add.md)

[Current command](../commands/drawing.dimension.add.md)

## Registry fields

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.48.1**

```json
"view: a saved view's id; kind: {linear: {a, b: corners, direction?: aligned (default), horizontal, vertical or {along: [x, y]}, reading?: projected (default) or true}}, {length: {edge, direction?, reading?}}, {angle: {a, b: straight edges, reading?, other_side?}}, {radial: {edge: a circle or an arc the view sees face on, diameter?: by default for a whole circle or half a turn or more}}, {cylinder: {face: a face of a whole cylinder the view doesn't see end-on, read as Ø between its silhouettes}}, {sphere: {face: a face of a sphere, read as SØ when the body's faces on it are the whole sphere, else as SR on the arc of its outline in the view that is on them}}, {cone: {face: a face of a cone whose two silhouettes in the view are on it, read as its included angle, foreshortened unless the view's plane holds its axis}}, {silhouettes: {a, b: {face, side: near or far, the silhouette nearer the other cylinder or farther}, direction?: as a linear one's, aligned being square to them}: two of one cylinder make its cylinder dimension}, {faces: {a, b: flat, parallel faces the view sees edge-on, direction?: as a linear one's, aligned being square to them}} or {chain: {points: [3 to 64 corners, in order along one line], direction?: as a linear one's, aligned being first to last}}; an edge is a point on it [x, y, z] in the design's frame, {point} or {body, index}, and a corner a point, {point}, {edges: [2 to 16 edges]} or {centre: an edge that is a circle or an arc}, and a face a point on it, {point} or {body, index}, each with path?: the occurrences its body is placed through, from the top; offset_mm?: the dimension line's distance on paper (default 10;              a linear, length or chain one's on the side away from what it measures); text?: centred (default) or {at: [x, y]} from the view's centre; text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: [x, y], a point its line, arc or leader passes through, in paper mm from the sheet's lower-left corner, as edit's drag (instead of offset_mm and text); decimals?: 0..6 (default 2); override_text?: its text, in which {value} is its measured number as it reads alone (Ø12.00), so `2× {value} THRU` follows the model, and {{ and }} are a brace each (not a chain's); dry_run?: true to answer what it would add, adding nothing (no id is taken, no undo step) → what drawing.dimension.inspect answers for it. Saved by the edges' names, never the points picked; one the view can't measure, or on a part it doesn't draw, is refused. This is the way to dimension a view, never a free line or text note; drawing.dimension.from_model brings the model's own dimensions in. One undo step; no model is evaluated."
```

**0.49.0**

```json
"view: a saved view's id; kind: {linear: {a, b: corners, direction?: aligned (default), horizontal, vertical or {along: [x, y]}, reading?: projected (default) or true}}, {length: {edge, direction?, reading?}}, {angle: {a, b: straight edges, reading?, other_side?}}, {radial: {edge: a circle or an arc the view sees face on, diameter?: by default for a whole circle or half a turn or more}}, {cylinder: {face: a face of a whole cylinder the view doesn't see end-on, read as Ø between its silhouettes}}, {sphere: {face: a face of a sphere, read as SØ when the body's faces on it are the whole sphere, else as SR on the arc of its outline in the view that is on them}}, {cone: {face: a face of a cone whose two silhouettes in the view are on it, read as its included angle, foreshortened unless the view's plane holds its axis}}, {silhouettes: {a, b: {face, side: near or far, the silhouette nearer the other cylinder or farther}, direction?: as a linear one's, aligned being square to them}: two of one cylinder make its cylinder dimension}, {faces: {a, b: flat, parallel faces the view sees edge-on, direction?: as a linear one's, aligned being square to them}} or {chain: {points: [3 to 64 corners, in order along one line], direction?: as a linear one's, aligned being first to last}} or {baseline: {origin: a corner, targets: [2 to 64 corners, in any order], direction?: as a linear one's, aligned being from the origin to the last target, the others running toward the target farthest from it}: a dimension from the origin to each target, stacked 7 mm apart on paper, the nearest first; a target before the origin along the line, or in line with it, can't be measured} or {ordinate: as a baseline's, with 1 to 64 targets: each target's distance at the end of a leader from it, the origin's as 0, numbers that would overlap moved apart; a target before the origin can't be measured}; an edge is a point on it [x, y, z] in the design's frame, {point} or {body, index}, and a corner a point, {point}, {edges: [2 to 16 edges]} or {centre: an edge that is a circle or an arc}, and a face a point on it, {point} or {body, index}, each with path?: the occurrences its body is placed through, from the top; offset_mm?: the dimension line's distance on paper (default 10; \n             a linear, length, chain or set one's on the side away from what it measures); \n             text?: centred (default) or {at: [x, y]} from the view's centre; text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: \n             [x, y], a point its line, arc or leader passes through, in paper mm from the sheet's lower-left corner, as edit's drag \n             (instead of offset_mm and text; not a set's yet); decimals?: 0..6 (default 2); override_text?: its text, in which \n             {value} is its measured number as it reads alone (Ø12.00), so `2× {value} THRU` follows the model, and {{ and }} are a brace each (not a \n             chain's or a set's); dry_run?: true to answer what it would add, adding nothing (no id is taken, no undo step) → what \n             drawing.dimension.inspect answers for it. Saved by the edges' names, never the points picked; one the view can't measure, or on a part it doesn't draw, is refused. This is the way to dimension a view, never a free line or text note; drawing.dimension.from_model brings the model's own dimensions in. One undo step; no model is evaluated."
```

Native metadata comparison only; runtime compatibility is not verified.
