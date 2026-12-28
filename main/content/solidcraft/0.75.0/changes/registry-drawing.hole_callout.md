{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.hole_callout — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-drawing.hole_callout.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.hole_callout.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"feature: the Hole feature's id; point?: its sketch point id (one of the holes it drills at sketch points; none for a hole placed by position); units?: a length unit (mm, in, yd, …; default the open drawing's fixed unit, else the design's); decimals?: 0…6 (default 2; inches show at least 3); language?: the content language, a BCP 47 tag (default the open drawing's, else en); count?: before (default, `2× ⌀6 THRU`) or after (`⌀6 THRU (x2)`), where the count of holes alike goes → hole: {feature, point?}; status: resolved | suppressed (the feature is) | failed (it did not evaluate; a later feature removed the hole, moved it some way other than solid.move, or changed its diameter or depth; or it is in sheet metal, not supported yet) | lost (the feature or the point is gone; never moved to another hole); reason? (failed, lost); callout? {count (holes the feature drills and the copies of them, made by later patterns and mirrors, that read alike), unlike? (copies that read otherwise, not counted), diameter (the drilled one), thread? (its standard designation: M8x1, a coarse one without its pitch, M8), thread_class? (the feature's, such as 6H or 2B), hand? (right | left, with thread; the text writes the thread as ISO 965-1 and ASME B1.1 designate it: M22x1-6H-LH, 1/4-20 UNC-2B-LH), thread_depth? (from the face the hole starts on, past any counterbore or countersink), extent (this hole's): {type: through} | {type: blind, depth (from the face the hole starts on)}, form: {type: simple} | {type: drilled, tip_angle} | {type: counterbore, diameter, depth} | {type: countersink, diameter, angle}, start, start_face, direction (in the model as it is now, after a solid.move of the body, in the hole's own component)} in mm and radians; lines?, text? (the lines joined by newlines). Works with a drawing open or with none. Holes of other features are not supported yet"
```

**0.75.0**

```json
"feature: the Hole feature's id; point?: its sketch point id (one of the holes it drills at sketch points; none for a hole placed by position); units?: a length unit (mm, in, yd, …; default the open drawing's fixed unit, else the design's); decimals?: 0…6 (default 2; inches show at least 3); language?: the content language, a BCP 47 tag (default the open drawing's, else en), which a through hole's word follows; numbers take the open drawing's decimal mark (its profile's, as its dimensions'), else a point; count?: before (default, `2× ⌀6 THRU`) or after (`⌀6 THRU (x2)`), where the count of holes alike goes → hole: {feature, point?}; status: resolved | suppressed (the feature is) | failed (it did not evaluate; a later feature removed the hole, moved it some way other than solid.move, or changed its diameter or depth; or it is in sheet metal, not supported yet) | lost (the feature or the point is gone; never moved to another hole); reason? (failed, lost); callout? {count (holes the feature drills and the copies of them, made by later patterns and mirrors, that read alike), unlike? (copies that read otherwise, not counted), diameter (the drilled one), thread? (its standard designation: M8x1, a coarse one without its pitch, M8), thread_class? (the feature's, such as 6H or 2B), hand? (right | left, with thread; the text writes the thread as ISO 965-1 and ASME B1.1 designate it: M22x1-6H-LH, 1/4-20 UNC-2B-LH), thread_depth? (from the face the hole starts on, past any counterbore or countersink), extent (this hole's): {type: through} | {type: blind, depth (from the face the hole starts on)}, form: {type: simple} | {type: drilled, tip_angle} | {type: counterbore, diameter, depth} | {type: countersink, diameter, angle}, start, start_face, direction (in the model as it is now, after a solid.move of the body, in the hole's own component)} in mm and radians; lines?, text? (the lines joined by newlines). Works with a drawing open or with none. Holes of other features are not supported yet"
```

Native metadata comparison only; runtime compatibility is not verified.
