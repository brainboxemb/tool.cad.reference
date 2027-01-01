{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.dimension.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.dimension.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.dimension.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.dimension.add.json)

## Input JSON Schema

What \`drawing.dimension.add\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | [` KindParam `](#input-json-schema-type-kindparam) | Yes |  |  |
| ` view ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes | An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms. |  |
| ` alternate_unit ` | [` SecondUnitChoice `](#input-json-schema-type-secondunitchoice) \| ` null ` | No | Its second unit (#22084): \`drawing\` (the default), \`none\`, or \`\{unit, decimals, place\}\`. |  |
| ` decimals ` | ` integer ` | No | 0 to 6. | minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" ` |
| ` dry_run ` | ` boolean ` | No | True to answer what it would add, adding nothing: no id is taken and no undo step made. Default: false. |  |
| ` first_end ` | [` EndStyle `](#input-json-schema-type-endstyle) | No | How its dimension lines end at the first thing it measures from, over its sheet's: by default as its sheet's do. A diameter's first end is the rim nearest its text. |  |
| ` fraction_denominator ` | ` integer ` | No | For \`fractional\_inch\`: 2, 4, 8, 16, 32 or 64, the fraction its length is rounded to (16 when not given, or the drawing's when the drawing is fractional too). | minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" ` |
| ` length_format ` | ` string ` | No | How it writes its length, \`decimal\` (with its own \`decimals\`) or \`fractional\_inch\` (where the drawing's unit is the inch); the drawing's when not given. |  |
| ` line_through_mm ` | [` Point2 `](#input-json-schema-type-point2) | No | A point its dimension line, arc or leader passes through, as \`text\_to\_mm\` and as edit's drag takes it: it sets \`offset\_mm\`, or a radial one's \`text\`. The same placement limits apply. |  |
| ` offset_mm ` | ` number ` | No | The dimension line's distance on paper from what it measures, in millimetres; the sign says on which side. New \`faces\` dimensions (including \`overall\` measured between faces) clear the farther end on that side. The saved offset is measured from the ends' midpoint. | format: ` "double" ` |
| ` override_text ` | ` string ` | No | Shown instead of the number, which is still worked out. |  |
| ` role ` | [` RoleParam `](#input-json-schema-type-roleparam) | No | \`normal\` (the default), \`auxiliary\`, a reference dimension shown in parentheses, or \`exact\`, a basic dimension shown in a box; not a chain's or a set's, and never with a tolerance. |  |
| ` second_end ` | [` EndStyle `](#input-json-schema-type-endstyle) | No | How its dimension lines end at the other end, over its sheet's. A radius has none. |  |
| ` text ` | ` not specified ` | No | \`centred\` on the dimension line (the default), or \`\{at: \[x, y\]\}\` on paper from the view's centre. |  |
| ` text_height ` | ` number ` | No | The height its text is set at, in millimetres, 1 to 50; the drawing's when not given. | format: ` "double" ` |
| ` text_to_mm ` | [` Point2 `](#input-json-schema-type-point2) | No | Where its text's centre goes, in paper mm from the sheet's lower-left corner, as edit's drag takes it: it sets \`offset\_mm\` and \`text\`, so the Dimension tool places a new one where the pointer is. For \`cylinder\`, \`faces\` and \`silhouettes\` dimensions, a drag can refuse a line between the measured ends. |  |
| ` tolerance ` | [` ToleranceParam `](#input-json-schema-type-toleranceparam) | No | Tolerance or ISO 286 fit code: \`\{plus, minus\}\` deviations, \`\{upper, lower\}\` limits (in the drawing's units, or degrees for an angle), or \`\{fit: "H7"\}\`. |  |


### Structure: ` alternate_unit `

- ` anyOf 1 ` — [` SecondUnitChoice `](#input-json-schema-type-secondunitchoice)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleLineParam

` object ` \| ` object ` \| ` object `

One line of an angle between centre lines, as \`drawing.dimension.add\` takes it.

- ` oneOf 1 ` — ` object `: A centre line, by its id.
    - ` line ` — [` DrawingCentreLineId `](#input-json-schema-type-drawingcentrelineid) (required in this object)
- ` oneOf 2 ` — ` object `: A straight model edge, as the line it lies on.
    - ` edge ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) (required in this object)
- ` oneOf 3 ` — ` object `: A pitch circle's radius through one of its holes: \`hole\` is the hole's number among the circle's, from 0, as \`drawing.center\_circle.inspect\` lists them.
    - ` radius ` — ` object ` (required in this object)
        - ` circle ` — [` DrawingCentreCircleId `](#input-json-schema-type-drawingcentrecircleid) (required in this object)
        - ` hole ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `

#### Input JSON Schema type BendParam

` integer ` \| ` array ` of (` number `)

A bend line by its number in the bend table, or by a point on it.

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `; format: ` "uint" `
- ` anyOf 2 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: format: ` "double" `

#### Input JSON Schema type CentreEndParam

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

One end of a dimension between centres, as \`drawing.dimension.add\` takes it.

- ` oneOf 1 ` — ` object `: A centre mark's centre, by the mark's id.
    - ` mark ` — [` DrawingCentreMarkId `](#input-json-schema-type-drawingcentremarkid) (required in this object)
- ` oneOf 2 ` — ` object `: One of a centre line's own ends: \`a\` or \`b\`, as \`drawing.center\_line.edit\` names them.
    - ` line_end ` — ` object ` (required in this object)
        - ` end ` — ` string ` (required in this object)
        - ` line ` — [` DrawingCentreLineId `](#input-json-schema-type-drawingcentrelineid) (required in this object)
- ` oneOf 3 ` — ` object `: A centre line, by its id: measured square to it.
    - ` line ` — [` DrawingCentreLineId `](#input-json-schema-type-drawingcentrelineid) (required in this object)
- ` oneOf 4 ` — ` object `: A pitch circle's centre, by the circle's id.
    - ` circle ` — [` DrawingCentreCircleId `](#input-json-schema-type-drawingcentrecircleid) (required in this object)
- ` oneOf 5 ` — ` object `: A model point, as a linear dimension's corner.
    - ` point ` — [` DrawingDimensionCorner `](#input-json-schema-type-drawingdimensioncorner) (required in this object)
- ` oneOf 6 ` — ` object `: A straight model edge, measured square to the line it lies on.
    - ` edge ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) (required in this object)

#### Input JSON Schema type DrawingCentreCircleId

` string `

Centre circle id, in lowercase Crockford base32; pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type DrawingCentreLineId

` string `

Centre line id, in lowercase Crockford base32; pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type DrawingCentreMarkId

` string `

Centre mark id, in lowercase Crockford base32; pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type DrawingDimensionAngleLine

` array ` of (` number `) \| ` object `

A line of an angle: an edge (a point on it \[x, y, z\], or \{point\} or \{body, index\}, with path?; also as \{edge: an edge\}), straight or round and seen edge-on; or \{axis: a cylinder or cone face, with path?\}, the face's axis, on a view that doesn't look along it.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingDimensionCorner

` array ` of (` number `) \| ` object `

A corner: a point \[x, y, z\] in the design's frame, or \{point\} (on a dimension measured horizontally, vertically or along a direction, a point where no corner is can be the outermost point of a circle, an arc or another curved edge that way, or the other way, saved as that edge), \{edges: \[2 to 16 edges that meet there, or one edge: its end that no other edge reaches, as a dome's tip on its axis\]\}, \{centre: an edge that is a circle or an arc\} for its centre (a hole's), \{midpoint: a straight edge\} for its middle, \{extreme: an edge that is a circle, an arc or another curve, side: "low" or "high"\} for its point least far or farthest along a dimension's direction (horizontally, vertically or along a direction; only drawing.dimension.add and a set's new targets, and not on a section view), or \{intersection: \{a, b\}\} for the virtual sharp where two lines meet (each line \{edge: an edge\} or \{axis: a cylinder or cone face\}, with its own path?), with path? as an edge's.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingDimensionEdge

` array ` of (` number `) \| ` object `

An edge: a point on it \[x, y, z\] in the design's frame, or \{point\} or \{body, index\} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingDimensionFace

` array ` of (` number `) \| ` object `

A face: a point on it \[x, y, z\] in the design's frame, or \{point\} or \{body, index\} (its index among the body's faces as the model lists them), with path? as an edge's.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingDimensionSetPoint

` array ` of (` number `) \| ` object `

A chain's point or a set's origin or target: a corner as a linear dimension takes one, or a centre annotation of the view by its id: \{mark\} for a centre mark's centre, \{line\_end: \{line, end: \`a\` or \`b\`\}\} for a centre line's own end, or \{circle\} for a pitch circle's centre.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingViewId

` string `

An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.


#### Input JSON Schema type EndStyle

` string `

How dimension lines and leaders end: a filled, closed or open arrowhead, an oblique stroke, a dot, an open circle or none. enum: ` ["filled_arrow", "closed_arrow", "open_arrow", "oblique", "dot", "open_circle", "none"] `


#### Input JSON Schema type FitToleranceParam

` object `

An ISO 286 fit code, e.g. \`"H7"\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fit ` | ` string ` | Yes |  |  |


#### Input JSON Schema type FlatPlaceParam

` object ` \| ` object ` \| ` object ` \| ` object `

A place on a flat pattern view's flat, by a point in the flat's own millimetres (as \`sheet.flat\_pattern\` reports them, before the view's turn): the nearest of its kind.

- ` oneOf 1 ` — ` object `: A straight edge of the outline or of a cut-out that isn't round: a point on it.
    - ` edge ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
- ` oneOf 2 ` — ` object `: A bend line: its number in the bend table, or a point on it.
    - ` bend ` — [` BendParam `](#input-json-schema-type-bendparam) (required in this object)
- ` oneOf 3 ` — ` object `: Where two straight edges meet.
    - ` corner ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
- ` oneOf 4 ` — ` object `: A round cut-out: its centre.
    - ` hole ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `

#### Input JSON Schema type KindParam

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

What a dimension measures, as \`drawing.dimension.add\` takes it: the saved record's kinds, with picks for its names.

- ` oneOf 1 ` — ` object `: The distance between two corners.
    - ` linear ` — ` object ` (required in this object)
        - ` a ` — [` DrawingDimensionCorner `](#input-json-schema-type-drawingdimensioncorner) (required in this object)
        - ` b ` — [` DrawingDimensionCorner `](#input-json-schema-type-drawingdimensioncorner) (required in this object)
        - ` direction ` — ` not specified `: \`aligned\` (the default), \`horizontal\`, \`vertical\` or \`\{along: \[x, y\]\}\` on the view.
        - ` reading ` — ` string `: \`projected\` (the default) or \`true\` (measured aligned).
- ` oneOf 2 ` — ` object `: A straight edge's length, or the length of the line a round edge the view sees edge-on draws.
    - ` length ` — ` object ` (required in this object)
        - ` direction ` — ` any `
        - ` edge ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) (required in this object)
        - ` reading ` — ` string `
- ` oneOf 3 ` — ` object `: The angle between two lines: straight edges, round edges the view sees edge-on, or the axes of cylinder or cone faces.
    - ` angle ` — ` object ` (required in this object)
        - ` a ` — [` DrawingDimensionAngleLine `](#input-json-schema-type-drawingdimensionangleline) (required in this object)
        - ` b ` — [` DrawingDimensionAngleLine `](#input-json-schema-type-drawingdimensionangleline) (required in this object)
        - ` other_side ` — ` boolean `: π minus the smaller angle. default: ` false `
        - ` reading ` — ` string `
- ` oneOf 4 ` — ` object `: A circle's or an arc's radius, on a view that sees it face on.
    - ` radial ` — ` object ` (required in this object)
        - ` diameter ` — ` boolean `: Its diameter instead. By default, for a whole circle or an arc of half a turn or more.
        - ` edge ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) (required in this object)
        - ` linear ` — ` not specified `: A diameter shown as a linear dimension running this way (\`horizontal\`, \`vertical\` or \`\{"along": \[x, y\]\}\`), its extension lines from the circle's two sides. Left out: a leader.
- ` oneOf 5 ` — ` object `: A pitch circle's diameter (a PCD), by the circle's id: a centre circle on the same view. It follows the holes the circle goes through, and is lost while the circle is deleted. Its text starts as the drawing's text for new ones (\`drawing.center\_style.set\`'s \`pitch\_text\`, by default \`\{value\} PCD\`) unless \`override\_text\` gives one.
    - ` pitch ` — ` object ` (required in this object)
        - ` circle ` — [` DrawingCentreCircleId `](#input-json-schema-type-drawingcentrecircleid) (required in this object)
        - ` diameter ` — ` boolean `: Its radius instead, with false.
- ` oneOf 6 ` — ` object `: The distance between two ends, where either may be a centre mark, a centre line or its end, or a pitch circle's centre, of the same view, by id. It follows the model through them, and is lost while one is deleted. To a line (a centre line or a straight edge) it is square to the line, so only \`aligned\` and \`projected\`; two lines must be parallel.
    - ` centres ` — ` object ` (required in this object)
        - ` a ` — [` CentreEndParam `](#input-json-schema-type-centreendparam) (required in this object)
        - ` b ` — [` CentreEndParam `](#input-json-schema-type-centreendparam) (required in this object)
        - ` direction ` — ` not specified `: As a linear dimension's; \`aligned\` (the default) is from \`a\` to \`b\`, or square to a line.
        - ` reading ` — ` string `: As a linear dimension's.
- ` oneOf 7 ` — ` object `: The angle between two lines, where either may be a centre line or a pitch circle's radius through one of its holes, of the same view, by id: as \`angle\` between lines; between two radii of one pitch circle, the angle at its centre from one hole to the other.
    - ` centre_angle ` — ` object ` (required in this object)
        - ` a ` — [` AngleLineParam `](#input-json-schema-type-anglelineparam) (required in this object)
        - ` b ` — [` AngleLineParam `](#input-json-schema-type-anglelineparam) (required in this object)
        - ` other_side ` — ` boolean `: π minus the smaller angle between two lines; not for two radii. default: ` false `
        - ` reading ` — ` string `
- ` oneOf 8 ` — ` object `: A whole cylinder's diameter between its two silhouettes, on a view that doesn't look along its axis.
    - ` cylinder ` — ` object ` (required in this object)
        - ` face ` — [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) (required in this object): A face on the cylinder.
- ` oneOf 9 ` — ` object `: A sphere's size, on any view: S⌀ when the body's faces on it are the whole sphere, else SR on the arc of its outline in the view that is on them.
    - ` sphere ` — ` object ` (required in this object)
        - ` face ` — [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) (required in this object): A face on the sphere.
- ` oneOf 10 ` — ` object `: A cone's included angle between its two silhouettes, on a view that doesn't look along its axis; foreshortened unless the view's plane holds the axis.
    - ` cone ` — ` object ` (required in this object)
        - ` face ` — [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) (required in this object): A face on the cone.
- ` oneOf 11 ` — ` object `: The radius of a torus's tube, the round of a round part's edge, on a view square to its axis: R on the arc of its outline in the view that is on the torus.
    - ` torus ` — ` object ` (required in this object)
        - ` face ` — [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) (required in this object): A face on the torus.
- ` oneOf 12 ` — ` object `: The distance between a silhouette of one cylinder and a silhouette of another, as the view shows them; two of one cylinder make its \`cylinder\` dimension.
    - ` silhouettes ` — ` object ` (required in this object)
        - ` a ` — [` SilhouetteParam `](#input-json-schema-type-silhouetteparam) (required in this object)
        - ` b ` — [` SilhouetteParam `](#input-json-schema-type-silhouetteparam) (required in this object)
        - ` direction ` — ` not specified `: As a linear dimension's; \`aligned\` (the default) is square to the silhouettes.
- ` oneOf 13 ` — ` object `: The distance between two flat, parallel faces seen edge-on, or to the tangent of an outside cylinder or sphere.
    - ` faces ` — ` object ` (required in this object)
        - ` a ` — [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) (required in this object)
        - ` b ` — [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) (required in this object)
        - ` direction ` — ` not specified `: As a linear dimension's; \`aligned\` (the default) is square to the faces.
- ` oneOf 14 ` — ` object `: A body's full width or height in the view, saved as a \`faces\` dimension between the flat faces or cylinder or sphere tangents that bound it. If one whole cylinder or circle bounds both sides, its diameter gives the overall size.
    - ` overall ` — ` object ` (required in this object)
        - ` body ` — ` string ` (required in this object): The body's name.
        - ` direction ` — [` OverallAxis `](#input-json-schema-type-overallaxis): \`horizontal\` (its width, the default) or \`vertical\` (its height).
        - ` path ` — ` array ` of (` integer `): The ids of the occurrences its body is placed through, from the top.
            - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `
- ` oneOf 15 ` — ` object `: The distances from each point to the next, in order along one line as the view shows them.
    - ` chain ` — ` object ` (required in this object)
        - ` direction ` — ` not specified `: As a linear dimension's; \`aligned\` (the default) is from the first point to the last.
        - ` points ` — ` array ` of ([` DrawingDimensionSetPoint `](#input-json-schema-type-drawingdimensionsetpoint)) (required in this object): 3 to 64 corners or centre annotations.
            - ` Array item ` — [` DrawingDimensionSetPoint `](#input-json-schema-type-drawingdimensionsetpoint)
- ` oneOf 16 ` — ` object `: The distances from one origin to each target, in any order, along one line as the view shows them: a dimension each, stacked.
    - ` baseline ` — ` object ` (required in this object)
        - ` direction ` — ` not specified `: As a linear dimension's; \`aligned\` (the default) is from the origin to the last target.
        - ` origin ` — [` DrawingDimensionSetPoint `](#input-json-schema-type-drawingdimensionsetpoint) (required in this object): A corner, a hole's centre or a centre annotation to measure from.
        - ` targets ` — ` array ` of ([` DrawingDimensionSetPoint `](#input-json-schema-type-drawingdimensionsetpoint)) (required in this object): 2 to 64 corners or centre annotations.
            - ` Array item ` — [` DrawingDimensionSetPoint `](#input-json-schema-type-drawingdimensionsetpoint)
- ` oneOf 17 ` — ` object `: A baseline set's distances, each shown at the end of a leader from its target, the origin's as 0.
    - ` ordinate ` — ` object ` (required in this object)
        - ` direction ` — ` not specified `: As a linear dimension's; \`aligned\` (the default) is from the origin to the last target.
        - ` origin ` — [` DrawingDimensionSetPoint `](#input-json-schema-type-drawingdimensionsetpoint) (required in this object): A corner, a hole's centre or a centre annotation to measure from.
        - ` targets ` — ` array ` of ([` DrawingDimensionSetPoint `](#input-json-schema-type-drawingdimensionsetpoint)) (required in this object): 1 to 64 corners or centre annotations.
            - ` Array item ` — [` DrawingDimensionSetPoint `](#input-json-schema-type-drawingdimensionsetpoint)
- ` oneOf 18 ` — ` object `: On a flat pattern view: the distance between two places of its body's flat, a corner or a hole's centre to another, a point to a line square to it, or across two parallel lines.
    - ` flat_distance ` — ` object ` (required in this object)
        - ` a ` — [` FlatPlaceParam `](#input-json-schema-type-flatplaceparam) (required in this object)
        - ` b ` — [` FlatPlaceParam `](#input-json-schema-type-flatplaceparam) (required in this object)
        - ` direction ` — ` not specified `: As a linear dimension's; \`aligned\` (the default) is square to lines.
- ` oneOf 19 ` — ` object `: On a flat pattern view: the length of a straight edge or a bend line of its body's flat.
    - ` flat_length ` — ` object ` (required in this object)
        - ` direction ` — ` not specified `: As a linear dimension's.
        - ` line ` — [` FlatPlaceParam `](#input-json-schema-type-flatplaceparam) (required in this object): An edge or a bend.
- ` oneOf 20 ` — ` object `: On a flat pattern view: a round cut-out's diameter, or its radius.
    - ` flat_radial ` — ` object ` (required in this object)
        - ` diameter ` — ` boolean `: Its diameter (the default), or with \`false\` its radius.
        - ` hole ` — [` FlatPlaceParam `](#input-json-schema-type-flatplaceparam) (required in this object): A hole.

#### Input JSON Schema type LimitsToleranceParam

` object `

Absolute upper and lower limits, in the drawing's units (degrees for an angle).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` lower ` | ` number ` | Yes |  | format: ` "double" ` |
| ` upper ` | ` number ` | Yes |  | format: ` "double" ` |


#### Input JSON Schema type OverallAxis

` string `

Which of a view's two directions an overall dimension measures. enum: ` ["horizontal", "vertical"] `


#### Input JSON Schema type PlusMinusToleranceParam

` object `

Symmetric or asymmetric deviations from the nominal, in the drawing's units (degrees for an angle).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` minus ` | ` number ` | Yes | Lower deviation below nominal (\`-minus\`, e.g. \`0.1\` for \`±0.1\`). | format: ` "double" ` |
| ` plus ` | ` number ` | Yes | Upper deviation above nominal (\`+plus\`). | format: ` "double" ` |


#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type RoleParam

` string `

A dimension's role. enum: ` ["normal", "auxiliary", "exact"] `


#### Input JSON Schema type SecondUnitChoice

` string ` \| ` object `



- ` oneOf 1 ` — ` string `: enum: ` ["drawing", "none"] `
- ` oneOf 2 ` — ` object `
    - ` decimals ` — ` integer ` (required in this object): minimum: ` 0 `; maximum: ` 8 `
    - ` place ` — ` string ` (required in this object): after the first value, in brackets, or on a line under it; enum: ` ["brackets", "below"] `
    - ` unit ` — ` string ` (required in this object): a length unit, such as in or mm

#### Input JSON Schema type SilhouetteParam

` object `

One of a cylinder's silhouettes to measure from: a face on the cylinder, and which silhouette.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` face ` | [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) | Yes |  |  |
| ` side ` | ` string ` | Yes | \`near\` (the one nearer the other cylinder on the view) or \`far\`. |  |


#### Input JSON Schema type ToleranceParam

[` PlusMinusToleranceParam `](#input-json-schema-type-plusminustoleranceparam) \| [` LimitsToleranceParam `](#input-json-schema-type-limitstoleranceparam) \| [` FitToleranceParam `](#input-json-schema-type-fittoleranceparam)

Tolerance or fit code on a single drawing dimension: \`\{plus, minus\}\` deviations, \`\{upper, lower\}\` limits, or \`\{fit: "H7"\}\`.

- ` anyOf 1 ` — [` PlusMinusToleranceParam `](#input-json-schema-type-plusminustoleranceparam)
- ` anyOf 2 ` — [` LimitsToleranceParam `](#input-json-schema-type-limitstoleranceparam)
- ` anyOf 3 ` — [` FitToleranceParam `](#input-json-schema-type-fittoleranceparam)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AngleLineParam": {
      "description": "One line of an angle between centre lines, as `drawing.dimension.add` takes it.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "A centre line, by its id.",
          "properties": {
            "line": {
              "$ref": "#/$defs/DrawingCentreLineId"
            }
          },
          "required": [
            "line"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A straight model edge, as the line it lies on.",
          "properties": {
            "edge": {
              "$ref": "#/$defs/DrawingDimensionEdge"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A pitch circle's radius through one of its holes: `hole` is the hole's number among the\ncircle's, from 0, as `drawing.center_circle.inspect` lists them.",
          "properties": {
            "radius": {
              "additionalProperties": false,
              "properties": {
                "circle": {
                  "$ref": "#/$defs/DrawingCentreCircleId"
                },
                "hole": {
                  "format": "uint",
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "required": [
                "circle",
                "hole"
              ],
              "type": "object"
            }
          },
          "required": [
            "radius"
          ],
          "type": "object"
        }
      ]
    },
    "BendParam": {
      "anyOf": [
        {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ],
      "description": "A bend line by its number in the bend table, or by a point on it."
    },
    "CentreEndParam": {
      "description": "One end of a dimension between centres, as `drawing.dimension.add` takes it.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "A centre mark's centre, by the mark's id.",
          "properties": {
            "mark": {
              "$ref": "#/$defs/DrawingCentreMarkId"
            }
          },
          "required": [
            "mark"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "One of a centre line's own ends: `a` or `b`, as `drawing.center_line.edit` names them.",
          "properties": {
            "line_end": {
              "additionalProperties": false,
              "properties": {
                "end": {
                  "type": "string"
                },
                "line": {
                  "$ref": "#/$defs/DrawingCentreLineId"
                }
              },
              "required": [
                "line",
                "end"
              ],
              "type": "object"
            }
          },
          "required": [
            "line_end"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A centre line, by its id: measured square to it.",
          "properties": {
            "line": {
              "$ref": "#/$defs/DrawingCentreLineId"
            }
          },
          "required": [
            "line"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A pitch circle's centre, by the circle's id.",
          "properties": {
            "circle": {
              "$ref": "#/$defs/DrawingCentreCircleId"
            }
          },
          "required": [
            "circle"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A model point, as a linear dimension's corner.",
          "properties": {
            "point": {
              "$ref": "#/$defs/DrawingDimensionCorner"
            }
          },
          "required": [
            "point"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A straight model edge, measured square to the line it lies on.",
          "properties": {
            "edge": {
              "$ref": "#/$defs/DrawingDimensionEdge"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        }
      ]
    },
    "DrawingCentreCircleId": {
      "description": "Centre circle id, in lowercase Crockford base32",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
    "DrawingCentreLineId": {
      "description": "Centre line id, in lowercase Crockford base32",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
    "DrawingCentreMarkId": {
      "description": "Centre mark id, in lowercase Crockford base32",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
    "DrawingDimensionAngleLine": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "type": "object"
        }
      ],
      "description": "A line of an angle: an edge (a point on it [x, y, z], or {point} or {body, index}, with path?; also as {edge: an edge}), straight or round and seen edge-on; or {axis: a cylinder or cone face, with path?}, the face's axis, on a view that doesn't look along it."
    },
    "DrawingDimensionCorner": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "type": "object"
        }
      ],
      "description": "A corner: a point [x, y, z] in the design's frame, or {point} (on a dimension measured horizontally, vertically or along a direction, a point where no corner is can be the outermost point of a circle, an arc or another curved edge that way, or the other way, saved as that edge), {edges: [2 to 16 edges that meet there, or one edge: its end that no other edge reaches, as a dome's tip on its axis]}, {centre: an edge that is a circle or an arc} for its centre (a hole's), {midpoint: a straight edge} for its middle, {extreme: an edge that is a circle, an arc or another curve, side: \"low\" or \"high\"} for its point least far or farthest along a dimension's direction (horizontally, vertically or along a direction; only drawing.dimension.add and a set's new targets, and not on a section view), or {intersection: {a, b}} for the virtual sharp where two lines meet (each line {edge: an edge} or {axis: a cylinder or cone face}, with its own path?), with path? as an edge's."
    },
    "DrawingDimensionEdge": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "type": "object"
        }
      ],
      "description": "An edge: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top."
    },
    "DrawingDimensionFace": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "type": "object"
        }
      ],
      "description": "A face: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's faces as the model lists them), with path? as an edge's."
    },
    "DrawingDimensionSetPoint": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "type": "object"
        }
      ],
      "description": "A chain's point or a set's origin or target: a corner as a linear dimension takes one, or a centre annotation of the view by its id: {mark} for a centre mark's centre, {line_end: {line, end: `a` or `b`}} for a centre line's own end, or {circle} for a pitch circle's centre."
    },
    "DrawingViewId": {
      "description": "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.",
      "type": "string"
    },
    "EndStyle": {
      "description": "How dimension lines and leaders end: a filled, closed or open arrowhead, an oblique stroke, a dot, an open circle or none.",
      "enum": [
        "filled_arrow",
        "closed_arrow",
        "open_arrow",
        "oblique",
        "dot",
        "open_circle",
        "none"
      ],
      "type": "string"
    },
    "FitToleranceParam": {
      "additionalProperties": false,
      "description": "An ISO 286 fit code, e.g. `\"H7\"`.",
      "properties": {
        "fit": {
          "type": "string"
        }
      },
      "required": [
        "fit"
      ],
      "type": "object"
    },
    "FlatPlaceParam": {
      "description": "A place on a flat pattern view's flat, by a point in the flat's own millimetres (as\n`sheet.flat_pattern` reports them, before the view's turn): the nearest of its kind.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "A straight edge of the outline or of a cut-out that isn't round: a point on it.",
          "properties": {
            "edge": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A bend line: its number in the bend table, or a point on it.",
          "properties": {
            "bend": {
              "$ref": "#/$defs/BendParam"
            }
          },
          "required": [
            "bend"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Where two straight edges meet.",
          "properties": {
            "corner": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            }
          },
          "required": [
            "corner"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A round cut-out: its centre.",
          "properties": {
            "hole": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            }
          },
          "required": [
            "hole"
          ],
          "type": "object"
        }
      ]
    },
    "KindParam": {
      "description": "What a dimension measures, as `drawing.dimension.add` takes it: the saved record's kinds, with\npicks for its names.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "The distance between two corners.",
          "properties": {
            "linear": {
              "additionalProperties": false,
              "properties": {
                "a": {
                  "$ref": "#/$defs/DrawingDimensionCorner"
                },
                "b": {
                  "$ref": "#/$defs/DrawingDimensionCorner"
                },
                "direction": {
                  "description": "`aligned` (the default), `horizontal`, `vertical` or `{along: [x, y]}` on the view."
                },
                "reading": {
                  "description": "`projected` (the default) or `true` (measured aligned).",
                  "type": "string"
                }
              },
              "required": [
                "a",
                "b"
              ],
              "type": "object"
            }
          },
          "required": [
            "linear"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A straight edge's length, or the length of the line a round edge the view sees edge-on draws.",
          "properties": {
            "length": {
              "additionalProperties": false,
              "properties": {
                "direction": true,
                "edge": {
                  "$ref": "#/$defs/DrawingDimensionEdge"
                },
                "reading": {
                  "type": "string"
                }
              },
              "required": [
                "edge"
              ],
              "type": "object"
            }
          },
          "required": [
            "length"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The angle between two lines: straight edges, round edges the view sees edge-on, or the axes\nof cylinder or cone faces.",
          "properties": {
            "angle": {
              "additionalProperties": false,
              "properties": {
                "a": {
                  "$ref": "#/$defs/DrawingDimensionAngleLine"
                },
                "b": {
                  "$ref": "#/$defs/DrawingDimensionAngleLine"
                },
                "other_side": {
                  "default": false,
                  "description": "π minus the smaller angle.",
                  "type": "boolean"
                },
                "reading": {
                  "type": "string"
                }
              },
              "required": [
                "a",
                "b"
              ],
              "type": "object"
            }
          },
          "required": [
            "angle"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A circle's or an arc's radius, on a view that sees it face on.",
          "properties": {
            "radial": {
              "additionalProperties": false,
              "properties": {
                "diameter": {
                  "description": "Its diameter instead. By default, for a whole circle or an arc of half a turn or more.",
                  "type": "boolean"
                },
                "edge": {
                  "$ref": "#/$defs/DrawingDimensionEdge"
                },
                "linear": {
                  "description": "A diameter shown as a linear dimension running this way (`horizontal`, `vertical` or\n`{\"along\": [x, y]}`), its extension lines from the circle's two sides. Left out: a leader."
                }
              },
              "required": [
                "edge"
              ],
              "type": "object"
            }
          },
          "required": [
            "radial"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A pitch circle's diameter (a PCD), by the circle's id: a centre circle on the same view. It\nfollows the holes the circle goes through, and is lost while the circle is deleted. Its text\nstarts as the drawing's text for new ones (`drawing.center_style.set`'s `pitch_text`, by\ndefault `{value} PCD`) unless `override_text` gives one.",
          "properties": {
            "pitch": {
              "additionalProperties": false,
              "properties": {
                "circle": {
                  "$ref": "#/$defs/DrawingCentreCircleId"
                },
                "diameter": {
                  "description": "Its radius instead, with false.",
                  "type": "boolean"
                }
              },
              "required": [
                "circle"
              ],
              "type": "object"
            }
          },
          "required": [
            "pitch"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The distance between two ends, where either may be a centre mark, a centre line or its end,\nor a pitch circle's centre, of the same view, by id. It follows the model through them, and\nis lost while one is deleted. To a line (a centre line or a straight edge) it is square to\nthe line, so only `aligned` and `projected`; two lines must be parallel.",
          "properties": {
            "centres": {
              "additionalProperties": false,
              "properties": {
                "a": {
                  "$ref": "#/$defs/CentreEndParam"
                },
                "b": {
                  "$ref": "#/$defs/CentreEndParam"
                },
                "direction": {
                  "description": "As a linear dimension's; `aligned` (the default) is from `a` to `b`, or square to a line."
                },
                "reading": {
                  "description": "As a linear dimension's.",
                  "type": "string"
                }
              },
              "required": [
                "a",
                "b"
              ],
              "type": "object"
            }
          },
          "required": [
            "centres"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The angle between two lines, where either may be a centre line or a pitch circle's radius\nthrough one of its holes, of the same view, by id: as `angle` between lines; between two\nradii of one pitch circle, the angle at its centre from one hole to the other.",
          "properties": {
            "centre_angle": {
              "additionalProperties": false,
              "properties": {
                "a": {
                  "$ref": "#/$defs/AngleLineParam"
                },
                "b": {
                  "$ref": "#/$defs/AngleLineParam"
                },
                "other_side": {
                  "default": false,
                  "description": "π minus the smaller angle between two lines; not for two radii.",
                  "type": "boolean"
                },
                "reading": {
                  "type": "string"
                }
              },
              "required": [
                "a",
                "b"
              ],
              "type": "object"
            }
          },
          "required": [
            "centre_angle"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A whole cylinder's diameter between its two silhouettes, on a view that doesn't look along\nits axis.",
          "properties": {
            "cylinder": {
              "additionalProperties": false,
              "properties": {
                "face": {
                  "$ref": "#/$defs/DrawingDimensionFace",
                  "description": "A face on the cylinder."
                }
              },
              "required": [
                "face"
              ],
              "type": "object"
            }
          },
          "required": [
            "cylinder"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A sphere's size, on any view: S⌀ when the body's faces on it are the whole sphere, else SR\non the arc of its outline in the view that is on them.",
          "properties": {
            "sphere": {
              "additionalProperties": false,
              "properties": {
                "face": {
                  "$ref": "#/$defs/DrawingDimensionFace",
                  "description": "A face on the sphere."
                }
              },
              "required": [
                "face"
              ],
              "type": "object"
            }
          },
          "required": [
            "sphere"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A cone's included angle between its two silhouettes, on a view that doesn't look along its\naxis; foreshortened unless the view's plane holds the axis.",
          "properties": {
            "cone": {
              "additionalProperties": false,
              "properties": {
                "face": {
                  "$ref": "#/$defs/DrawingDimensionFace",
                  "description": "A face on the cone."
                }
              },
              "required": [
                "face"
              ],
              "type": "object"
            }
          },
          "required": [
            "cone"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The radius of a torus's tube, the round of a round part's edge, on a view square to its\naxis: R on the arc of its outline in the view that is on the torus.",
          "properties": {
            "torus": {
              "additionalProperties": false,
              "properties": {
                "face": {
                  "$ref": "#/$defs/DrawingDimensionFace",
                  "description": "A face on the torus."
                }
              },
              "required": [
                "face"
              ],
              "type": "object"
            }
          },
          "required": [
            "torus"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The distance between a silhouette of one cylinder and a silhouette of another, as the view\nshows them; two of one cylinder make its `cylinder` dimension.",
          "properties": {
            "silhouettes": {
              "additionalProperties": false,
              "properties": {
                "a": {
                  "$ref": "#/$defs/SilhouetteParam"
                },
                "b": {
                  "$ref": "#/$defs/SilhouetteParam"
                },
                "direction": {
                  "description": "As a linear dimension's; `aligned` (the default) is square to the silhouettes."
                }
              },
              "required": [
                "a",
                "b"
              ],
              "type": "object"
            }
          },
          "required": [
            "silhouettes"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The distance between two flat, parallel faces seen edge-on, or to the tangent of an outside\ncylinder or sphere.",
          "properties": {
            "faces": {
              "additionalProperties": false,
              "properties": {
                "a": {
                  "$ref": "#/$defs/DrawingDimensionFace"
                },
                "b": {
                  "$ref": "#/$defs/DrawingDimensionFace"
                },
                "direction": {
                  "description": "As a linear dimension's; `aligned` (the default) is square to the faces."
                }
              },
              "required": [
                "a",
                "b"
              ],
              "type": "object"
            }
          },
          "required": [
            "faces"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A body's full width or height in the view, saved as a `faces` dimension between the flat\nfaces or cylinder or sphere tangents that bound it. If one whole cylinder or circle bounds\nboth sides, its diameter gives the overall size.",
          "properties": {
            "overall": {
              "additionalProperties": false,
              "properties": {
                "body": {
                  "description": "The body's name.",
                  "type": "string"
                },
                "direction": {
                  "$ref": "#/$defs/OverallAxis",
                  "description": "`horizontal` (its width, the default) or `vertical` (its height)."
                },
                "path": {
                  "description": "The ids of the occurrences its body is placed through, from the top.",
                  "items": {
                    "format": "uint64",
                    "minimum": 0,
                    "type": "integer"
                  },
                  "type": "array"
                }
              },
              "required": [
                "body"
              ],
              "type": "object"
            }
          },
          "required": [
            "overall"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The distances from each point to the next, in order along one line as the view shows them.",
          "properties": {
            "chain": {
              "additionalProperties": false,
              "properties": {
                "direction": {
                  "description": "As a linear dimension's; `aligned` (the default) is from the first point to the last."
                },
                "points": {
                  "description": "3 to 64 corners or centre annotations.",
                  "items": {
                    "$ref": "#/$defs/DrawingDimensionSetPoint"
                  },
                  "type": "array"
                }
              },
              "required": [
                "points"
              ],
              "type": "object"
            }
          },
          "required": [
            "chain"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The distances from one origin to each target, in any order, along one line as the view shows\nthem: a dimension each, stacked.",
          "properties": {
            "baseline": {
              "additionalProperties": false,
              "properties": {
                "direction": {
                  "description": "As a linear dimension's; `aligned` (the default) is from the origin to the last target."
                },
                "origin": {
                  "$ref": "#/$defs/DrawingDimensionSetPoint",
                  "description": "A corner, a hole's centre or a centre annotation to measure from."
                },
                "targets": {
                  "description": "2 to 64 corners or centre annotations.",
                  "items": {
                    "$ref": "#/$defs/DrawingDimensionSetPoint"
                  },
                  "type": "array"
                }
              },
              "required": [
                "origin",
                "targets"
              ],
              "type": "object"
            }
          },
          "required": [
            "baseline"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A baseline set's distances, each shown at the end of a leader from its target, the origin's\nas 0.",
          "properties": {
            "ordinate": {
              "additionalProperties": false,
              "properties": {
                "direction": {
                  "description": "As a linear dimension's; `aligned` (the default) is from the origin to the last target."
                },
                "origin": {
                  "$ref": "#/$defs/DrawingDimensionSetPoint",
                  "description": "A corner, a hole's centre or a centre annotation to measure from."
                },
                "targets": {
                  "description": "1 to 64 corners or centre annotations.",
                  "items": {
                    "$ref": "#/$defs/DrawingDimensionSetPoint"
                  },
                  "type": "array"
                }
              },
              "required": [
                "origin",
                "targets"
              ],
              "type": "object"
            }
          },
          "required": [
            "ordinate"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "On a flat pattern view: the distance between two places of its body's flat, a corner or a\nhole's centre to another, a point to a line square to it, or across two parallel lines.",
          "properties": {
            "flat_distance": {
              "additionalProperties": false,
              "properties": {
                "a": {
                  "$ref": "#/$defs/FlatPlaceParam"
                },
                "b": {
                  "$ref": "#/$defs/FlatPlaceParam"
                },
                "direction": {
                  "description": "As a linear dimension's; `aligned` (the default) is square to lines."
                }
              },
              "required": [
                "a",
                "b"
              ],
              "type": "object"
            }
          },
          "required": [
            "flat_distance"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "On a flat pattern view: the length of a straight edge or a bend line of its body's flat.",
          "properties": {
            "flat_length": {
              "additionalProperties": false,
              "properties": {
                "direction": {
                  "description": "As a linear dimension's."
                },
                "line": {
                  "$ref": "#/$defs/FlatPlaceParam",
                  "description": "An edge or a bend."
                }
              },
              "required": [
                "line"
              ],
              "type": "object"
            }
          },
          "required": [
            "flat_length"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "On a flat pattern view: a round cut-out's diameter, or its radius.",
          "properties": {
            "flat_radial": {
              "additionalProperties": false,
              "properties": {
                "diameter": {
                  "description": "Its diameter (the default), or with `false` its radius.",
                  "type": "boolean"
                },
                "hole": {
                  "$ref": "#/$defs/FlatPlaceParam",
                  "description": "A hole."
                }
              },
              "required": [
                "hole"
              ],
              "type": "object"
            }
          },
          "required": [
            "flat_radial"
          ],
          "type": "object"
        }
      ]
    },
    "LimitsToleranceParam": {
      "additionalProperties": false,
      "description": "Absolute upper and lower limits, in the drawing's units (degrees for an angle).",
      "properties": {
        "lower": {
          "format": "double",
          "type": "number"
        },
        "upper": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "upper",
        "lower"
      ],
      "type": "object"
    },
    "OverallAxis": {
      "description": "Which of a view's two directions an overall dimension measures.",
      "enum": [
        "horizontal",
        "vertical"
      ],
      "type": "string"
    },
    "PlusMinusToleranceParam": {
      "additionalProperties": false,
      "description": "Symmetric or asymmetric deviations from the nominal, in the drawing's units (degrees for an angle).",
      "properties": {
        "minus": {
          "description": "Lower deviation below nominal (`-minus`, e.g. `0.1` for `±0.1`).",
          "format": "double",
          "type": "number"
        },
        "plus": {
          "description": "Upper deviation above nominal (`+plus`).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "plus",
        "minus"
      ],
      "type": "object"
    },
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
    },
    "RoleParam": {
      "description": "A dimension's role.",
      "enum": [
        "normal",
        "auxiliary",
        "exact"
      ],
      "type": "string"
    },
    "SecondUnitChoice": {
      "oneOf": [
        {
          "enum": [
            "drawing",
            "none"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "decimals": {
              "maximum": 8,
              "minimum": 0,
              "type": "integer"
            },
            "place": {
              "description": "after the first value, in brackets, or on a line under it",
              "enum": [
                "brackets",
                "below"
              ],
              "type": "string"
            },
            "unit": {
              "description": "a length unit, such as in or mm",
              "type": "string"
            }
          },
          "required": [
            "unit",
            "decimals",
            "place"
          ],
          "type": "object"
        }
      ]
    },
    "SilhouetteParam": {
      "additionalProperties": false,
      "description": "One of a cylinder's silhouettes to measure from: a face on the cylinder, and which silhouette.",
      "properties": {
        "face": {
          "$ref": "#/$defs/DrawingDimensionFace"
        },
        "side": {
          "description": "`near` (the one nearer the other cylinder on the view) or `far`.",
          "type": "string"
        }
      },
      "required": [
        "face",
        "side"
      ],
      "type": "object"
    },
    "ToleranceParam": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlusMinusToleranceParam"
        },
        {
          "$ref": "#/$defs/LimitsToleranceParam"
        },
        {
          "$ref": "#/$defs/FitToleranceParam"
        }
      ],
      "description": "Tolerance or fit code on a single drawing dimension: `{plus, minus}` deviations,\n`{upper, lower}` limits, or `{fit: \"H7\"}`."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.dimension.add` takes.",
  "properties": {
    "alternate_unit": {
      "anyOf": [
        {
          "$ref": "#/$defs/SecondUnitChoice"
        },
        {
          "type": "null"
        }
      ],
      "description": "Its second unit (#22084): `drawing` (the default), `none`, or `{unit, decimals, place}`."
    },
    "decimals": {
      "description": "0 to 6.",
      "format": "uint8",
      "maximum": 255,
      "minimum": 0,
      "type": "integer"
    },
    "dry_run": {
      "description": "True to answer what it would add, adding nothing: no id is taken and no undo step made.\nDefault: false.",
      "type": "boolean"
    },
    "first_end": {
      "$ref": "#/$defs/EndStyle",
      "description": "How its dimension lines end at the first thing it measures from, over its sheet's: by default\nas its sheet's do. A diameter's first end is the rim nearest its text."
    },
    "fraction_denominator": {
      "description": "For `fractional_inch`: 2, 4, 8, 16, 32 or 64, the fraction its length is rounded to (16 when\nnot given, or the drawing's when the drawing is fractional too).",
      "format": "uint8",
      "maximum": 255,
      "minimum": 0,
      "type": "integer"
    },
    "kind": {
      "$ref": "#/$defs/KindParam"
    },
    "length_format": {
      "description": "How it writes its length, `decimal` (with its own `decimals`) or `fractional_inch` (where the\ndrawing's unit is the inch); the drawing's when not given.",
      "type": "string"
    },
    "line_through_mm": {
      "$ref": "#/$defs/Point2",
      "description": "A point its dimension line, arc or leader passes through, as `text_to_mm` and as edit's drag\ntakes it: it sets `offset_mm`, or a radial one's `text`. The same placement limits apply."
    },
    "offset_mm": {
      "description": "The dimension line's distance on paper from what it measures, in millimetres; the sign says\non which side. New `faces` dimensions (including `overall` measured between faces)\nclear the farther end on that side. The saved offset is measured from the ends' midpoint.",
      "format": "double",
      "type": "number"
    },
    "override_text": {
      "description": "Shown instead of the number, which is still worked out.",
      "type": "string"
    },
    "role": {
      "$ref": "#/$defs/RoleParam",
      "description": "`normal` (the default), `auxiliary`, a reference dimension shown in parentheses, or `exact`, a\nbasic dimension shown in a box; not a chain's or a set's, and never with a tolerance."
    },
    "second_end": {
      "$ref": "#/$defs/EndStyle",
      "description": "How its dimension lines end at the other end, over its sheet's. A radius has none."
    },
    "text": {
      "description": "`centred` on the dimension line (the default), or `{at: [x, y]}` on paper from the view's\ncentre."
    },
    "text_height": {
      "description": "The height its text is set at, in millimetres, 1 to 50; the drawing's when not given.",
      "format": "double",
      "type": "number"
    },
    "text_to_mm": {
      "$ref": "#/$defs/Point2",
      "description": "Where its text's centre goes, in paper mm from the sheet's lower-left corner, as edit's drag\ntakes it: it sets `offset_mm` and `text`, so the Dimension tool places a new one where the\npointer is. For `cylinder`, `faces` and `silhouettes` dimensions, a drag can refuse a line\nbetween the measured ends."
    },
    "tolerance": {
      "$ref": "#/$defs/ToleranceParam",
      "description": "Tolerance or ISO 286 fit code: `{plus, minus}` deviations, `{upper, lower}` limits (in the\ndrawing's units, or degrees for an angle), or `{fit: \"H7\"}`."
    },
    "view": {
      "$ref": "#/$defs/DrawingViewId",
      "description": "An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms."
    }
  },
  "required": [
    "view",
    "kind"
  ],
  "title": "AddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A dimension as the model has it now.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dimension ` | ` string ` | Yes |  |  |
| ` exact ` | ` boolean ` | Yes | Every name it measures was found by exact history. |  |
| ` first_end ` | [` EndStyle `](#output-json-schema-type-endstyle) | Yes | How its dimension lines end at the first thing it measures from: its own end style there, else its sheet's. |  |
| ` record ` | ` not specified ` | Yes | The record, as the drawing saves it. |  |
| ` second_end ` | [` EndStyle `](#output-json-schema-type-endstyle) | Yes | How its dimension lines end at the other end: its own end style there, else its sheet's. |  |
| ` status ` | ` string ` | Yes | \`ok\`, \`overridden\`, \`ambiguous\`, \`suppressed\`, \`failed\`, \`lost\` or \`unmeasurable\`. |  |
| ` view ` | ` string ` | Yes |  |  |
| ` candidates ` | ` array ` of ([` CandidateResult `](#output-json-schema-type-candidateresult)) | No | What its name finds when ambiguous, or the leads when lost: never taken but by a repair. |  |
| ` dry_run ` | ` boolean ` | No | \`true\` for a dry run of \`drawing.dimension.add\`, which added nothing; left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` followed ` | [` FollowedResult `](#output-json-schema-type-followedresult) \| ` null ` | No | The tolerance and role of the sketch dimension it was brought in from (\`record.tolerance\_from\`), when that one has any and this still reads its value: shown unless the record has its own. |  |
| ` foreshortened ` | ` boolean \| null ` | No | Whether a measured line leaves the view's plane, so the view shows it shorter. |  |
| ` last_good ` | ` number \| null ` | No | When it has no value now: the last one it read, kept when the design is saved, as \`value\` gives it. | format: ` "double" ` |
| ` layout ` | [` DimensionLayoutResult `](#output-json-schema-type-dimensionlayoutresult) \| ` null ` | No | Where it sits on its view's sheet now, the model read as it is now; none when it isn't drawn. |  |
| ` layout_why ` | ` string \| null ` | No | Why it has no layout, or no box for its text, when \`status\` doesn't already say it. |  |
| ` measured_text ` | ` string \| null ` | No | Its measured number as it reads with no text of its own, whenever it is measured: what a dimension whose text hides it would show again. |  |
| ` members ` | ` array ` of ([` MemberResult `](#output-json-schema-type-memberresult)) | No | A chain's members, from its first point to its last, or a set's, one for each target in its order. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` text ` | ` string \| null ` | No | What it shows: its text with \`\{value\}\` filled in, else the number in the drawing's units; none for a chain or a set, which show their members'. |  |
| ` value ` | ` number \| null ` | No | What it reads: model millimetres, or degrees for an angle; a chain's overall, how far a set's farthest target is. | format: ` "double" ` |
| ` warnings ` | ` array ` of (` string `) | No | What to know about it: a view edited since to leave out what it points at. |  |
| ` why ` | ` string \| null ` | No | Why it failed, is lost or is unmeasurable. |  |


### Structure: ` candidates `

- ` Array item ` — [` CandidateResult `](#output-json-schema-type-candidateresult)

### Structure: ` followed `

- ` anyOf 1 ` — [` FollowedResult `](#output-json-schema-type-followedresult)
- ` anyOf 2 ` — ` null `

### Structure: ` layout `

- ` anyOf 1 ` — [` DimensionLayoutResult `](#output-json-schema-type-dimensionlayoutresult)
- ` anyOf 2 ` — ` null `

### Structure: ` members `

- ` Array item ` — [` MemberResult `](#output-json-schema-type-memberresult)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ArrowResult

` object `

An arrowhead of a dimension on its sheet.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` points ` | ` array ` of (` number `) | Yes | The unit direction it points in. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` tip ` | ` array ` of (` number `) | Yes | Its tip: paper millimetres from the sheet's lower-left corner. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` end ` | [` LineEnd `](#output-json-schema-type-lineend) \| ` null ` | No | The end of its dimension line it is at, whose style is the dimension's \`first\_end\` or \`second\_end\`; none for a note's. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CandidateResult

` object ` \| ` object ` \| ` object `

One of the things an ambiguous reference's name finds, or a lead a lost one lists: as it stands, a repair's pick.

- ` oneOf 1 ` — ` object `: An edge, as \`\{body, index\}\` names it.
    - ` edge ` — ` object ` (required in this object)
        - ` body ` — ` string ` (required in this object)
        - ` index ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 2 ` — ` object `: A point where the named edges meet, in the design's frame.
    - ` corner ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 3 ` — ` object `: A face, as \`\{body, index\}\` names it.
    - ` face ` — ` object ` (required in this object)
        - ` body ` — ` string ` (required in this object)
        - ` index ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.

#### Output JSON Schema type DimensionLayoutResult

` object `

Where a dimension's parts sit on its view's sheet, in paper millimetres from the sheet's lower-left corner (the frame of \`drawing.scene\`): its lines as laid out, before an arrowhead stops one at its base. The ink, a descender included, is in \`drawing.scene\`'s \`objects\[\].bounds\_mm\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` arrows ` | ` array ` of ([` ArrowResult `](#output-json-schema-type-arrowresult)) | Yes |  |  |
| ` dimension_lines ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | Lines and arcs from arrow tip to arrow tip, with any run-on to a text outside. |  |
| ` extension_lines ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | Each from near what it measures to past the dimension line; a chain's shared one once. |  |
| ` text_boxes ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | Each set text's box, as the arrows fit by (its cap height and measured width): start and end on the line's side, then end and start on the far side, so it reads from its first corner to its second. A chain has one for each member, from its first point. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type EndStyle

` string `

How dimension lines and leaders end: a filled, closed or open arrowhead, an oblique stroke, a dot, an open circle or none. enum: ` ["filled_arrow", "closed_arrow", "open_arrow", "oblique", "dot", "open_circle", "none"] `


#### Output JSON Schema type FollowedResult

` object `

What the sketch dimension a dimension follows says beside its value.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` role ` | [` RoleParam `](#output-json-schema-type-roleparam) | Yes | \`normal\`, \`auxiliary\` or \`exact\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` tolerance ` | ` not specified ` | No | The tolerance beside the value this reads: deviations and limits in mm, or radians for an angle. |  |


#### Output JSON Schema type LineEnd

` string `

Which end of a dimension line an arrow is at, by what the dimension measures and not by where it is drawn: the first is at the first thing it names (a baseline set's origin, the link's earlier point in a chain), and on a radius or a diameter at the rim nearest its text. enum: ` ["first", "second"] `


#### Output JSON Schema type MemberResult

` object `

One of a chain's or a set's members as the model has it now.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` text ` | ` string ` | Yes |  |  |
| ` value ` | ` number ` | Yes | Model millimetres: an ordinate set's negative for a target before its origin. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RoleParam

` string `

A dimension's role. enum: ` ["normal", "auxiliary", "exact"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ArrowResult": {
      "description": "An arrowhead of a dimension on its sheet.",
      "properties": {
        "end": {
          "anyOf": [
            {
              "$ref": "#/$defs/LineEnd"
            },
            {
              "type": "null"
            }
          ],
          "description": "The end of its dimension line it is at, whose style is the dimension's `first_end` or\n`second_end`; none for a note's."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "points": {
          "description": "The unit direction it points in.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "tip": {
          "description": "Its tip: paper millimetres from the sheet's lower-left corner.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "tip",
        "points"
      ],
      "type": "object"
    },
    "CandidateResult": {
      "description": "One of the things an ambiguous reference's name finds, or a lead a lost one lists: as it stands,\na repair's pick.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "An edge, as `{body, index}` names it.",
          "properties": {
            "edge": {
              "properties": {
                "body": {
                  "type": "string"
                },
                "index": {
                  "format": "uint",
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "required": [
                "body",
                "index"
              ],
              "type": "object"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A point where the named edges meet, in the design's frame.",
          "properties": {
            "corner": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "corner"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A face, as `{body, index}` names it.",
          "properties": {
            "face": {
              "properties": {
                "body": {
                  "type": "string"
                },
                "index": {
                  "format": "uint",
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "required": [
                "body",
                "index"
              ],
              "type": "object"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        }
      ]
    },
    "DimensionLayoutResult": {
      "description": "Where a dimension's parts sit on its view's sheet, in paper millimetres from the sheet's lower-left\ncorner (the frame of `drawing.scene`): its lines as laid out, before an arrowhead stops one at its\nbase. The ink, a descender included, is in `drawing.scene`'s `objects[].bounds_mm`.",
      "properties": {
        "arrows": {
          "items": {
            "$ref": "#/$defs/ArrowResult"
          },
          "type": "array"
        },
        "dimension_lines": {
          "description": "Lines and arcs from arrow tip to arrow tip, with any run-on to a text outside.",
          "items": {
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "type": "array"
          },
          "type": "array"
        },
        "extension_lines": {
          "description": "Each from near what it measures to past the dimension line; a chain's shared one once.",
          "items": {
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "type": "array"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "text_boxes": {
          "description": "Each set text's box, as the arrows fit by (its cap height and measured width): start and end on\nthe line's side, then end and start on the far side, so it reads from its first corner to its\nsecond. A chain has one for each member, from its first point.",
          "items": {
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "maxItems": 4,
            "minItems": 4,
            "type": "array"
          },
          "type": "array"
        }
      },
      "required": [
        "extension_lines",
        "dimension_lines",
        "arrows",
        "text_boxes"
      ],
      "type": "object"
    },
    "EndStyle": {
      "description": "How dimension lines and leaders end: a filled, closed or open arrowhead, an oblique stroke, a dot, an open circle or none.",
      "enum": [
        "filled_arrow",
        "closed_arrow",
        "open_arrow",
        "oblique",
        "dot",
        "open_circle",
        "none"
      ],
      "type": "string"
    },
    "FollowedResult": {
      "description": "What the sketch dimension a dimension follows says beside its value.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "role": {
          "$ref": "#/$defs/RoleParam",
          "description": "`normal`, `auxiliary` or `exact`."
        },
        "tolerance": {
          "description": "The tolerance beside the value this reads: deviations and limits in mm, or radians for an angle."
        }
      },
      "required": [
        "role"
      ],
      "type": "object"
    },
    "LineEnd": {
      "description": "Which end of a dimension line an arrow is at, by what the dimension measures and not by where it\nis drawn: the first is at the first thing it names (a baseline set's origin, the link's earlier\npoint in a chain), and on a radius or a diameter at the rim nearest its text.",
      "enum": [
        "first",
        "second"
      ],
      "type": "string"
    },
    "MemberResult": {
      "description": "One of a chain's or a set's members as the model has it now.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "text": {
          "type": "string"
        },
        "value": {
          "description": "Model millimetres: an ordinate set's negative for a target before its origin.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "value",
        "text"
      ],
      "type": "object"
    },
    "RoleParam": {
      "description": "A dimension's role.",
      "enum": [
        "normal",
        "auxiliary",
        "exact"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "A dimension as the model has it now.",
  "properties": {
    "candidates": {
      "description": "What its name finds when ambiguous, or the leads when lost: never taken but by a repair.",
      "items": {
        "$ref": "#/$defs/CandidateResult"
      },
      "type": "array"
    },
    "dimension": {
      "type": "string"
    },
    "dry_run": {
      "description": "`true` for a dry run of `drawing.dimension.add`, which added nothing; left out otherwise.",
      "type": "boolean"
    },
    "exact": {
      "description": "Every name it measures was found by exact history.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "first_end": {
      "$ref": "#/$defs/EndStyle",
      "description": "How its dimension lines end at the first thing it measures from: its own end style there,\nelse its sheet's."
    },
    "followed": {
      "anyOf": [
        {
          "$ref": "#/$defs/FollowedResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "The tolerance and role of the sketch dimension it was brought in from (`record.tolerance_from`),\nwhen that one has any and this still reads its value: shown unless the record has its own."
    },
    "foreshortened": {
      "description": "Whether a measured line leaves the view's plane, so the view shows it shorter.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "last_good": {
      "description": "When it has no value now: the last one it read, kept when the design is saved, as `value` gives it.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "layout": {
      "anyOf": [
        {
          "$ref": "#/$defs/DimensionLayoutResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where it sits on its view's sheet now, the model read as it is now; none when it isn't drawn."
    },
    "layout_why": {
      "description": "Why it has no layout, or no box for its text, when `status` doesn't already say it.",
      "type": [
        "string",
        "null"
      ]
    },
    "measured_text": {
      "description": "Its measured number as it reads with no text of its own, whenever it is measured: what a\ndimension whose text hides it would show again.",
      "type": [
        "string",
        "null"
      ]
    },
    "members": {
      "description": "A chain's members, from its first point to its last, or a set's, one for each target in its order.",
      "items": {
        "$ref": "#/$defs/MemberResult"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "record": {
      "description": "The record, as the drawing saves it."
    },
    "second_end": {
      "$ref": "#/$defs/EndStyle",
      "description": "How its dimension lines end at the other end: its own end style there, else its sheet's."
    },
    "status": {
      "description": "`ok`, `overridden`, `ambiguous`, `suppressed`, `failed`, `lost` or `unmeasurable`.",
      "type": "string"
    },
    "text": {
      "description": "What it shows: its text with `{value}` filled in, else the number in the drawing's units;\nnone for a chain or a set, which show their members'.",
      "type": [
        "string",
        "null"
      ]
    },
    "value": {
      "description": "What it reads: model millimetres, or degrees for an angle; a chain's overall, how far a set's farthest target is.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "view": {
      "type": "string"
    },
    "warnings": {
      "description": "What to know about it: a view edited since to leave out what it points at.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "why": {
      "description": "Why it failed, is lost or is unmeasurable.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "dimension",
    "view",
    "record",
    "first_end",
    "second_end",
    "status",
    "exact"
  ],
  "title": "DimensionResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); kind: {linear: {a, b: corners, direction?: aligned (default), horizontal, vertical or {along: [x, y]}, reading?: projected (default) or true}}, {length: {edge, direction?, reading?}}, {angle: {a, b: lines, each an edge (straight, or round and seen edge-on; also as {edge: an edge}) or {axis: a cylinder or cone face} for its axis; reading?, other_side?}}, {radial: {edge: a circle or an arc the view sees face on, diameter?: by default for a whole circle or half a turn or more, linear?: a diameter shown as a linear dimension, horizontal, vertical or {along: [x, y]}}}, {pitch: {circle: a pitch circle's id on the same view, diameter?: true (default, its PCD) or false: it follows the holes, is lost while the circle is deleted, and its text starts as the drawing's pitch_text}}, {centres: {a, b: each {mark: a centre mark's id}, {line_end: {line: a centre line's id, end: a or b}}, {line: a centre line's id}, {circle: a pitch circle's id} (its centre), {point: a corner} or {edge: a straight edge}, the centre ones on the same view; direction?, reading?: as a linear one's: between points as a linear one, square to a line (aligned and projected only), between two parallel lines; it follows the model through them and is lost while one is deleted}}, {centre_angle: {a, b: each {line: a centre line's id}, {edge: a straight edge} or {radius: {circle: a pitch circle's id, hole: its hole's number from 0}}, reading?, other_side?: as an angle's: between lines as an angle, between two radii of one pitch circle the angle at its centre from one hole to the other (no other_side)}}, {cylinder: {face: a face of a whole cylinder the view doesn't see end-on, read as ⌀ between its silhouettes}}, {sphere: {face: a face of a sphere, read as S⌀ when the body's faces on it are the whole sphere, else as SR on the arc of its outline in the view that is on them}}, {cone: {face: a face of a cone whose two silhouettes in the view are on it, read as its included angle, foreshortened unless the view's plane holds its axis}}, {torus: {face: a face of a torus, the round of a round part's edge, on a view square to its axis: read as R, the tube's radius, on the arc of its outline that is on it}}, {silhouettes: {a, b: {face, side: near or far, the silhouette nearer the other cylinder or farther}, direction?: as a linear one's, aligned being square to them}: two of one cylinder make its cylinder dimension}, {faces: {a, b: flat, parallel faces the view sees edge-on, or an outside cylinder or sphere, read at its tangent square to the direction, direction?: as a linear one's, aligned being square to a flat one (two curved faces take a direction)}}, {overall: {body: a body's name, path?, direction?: horizontal (its width, default) or vertical (its height): its size in the view with rounded corners included, between the two flat faces that bound it, or to the tangent of a cylinder or sphere where it bounds the body, saved as a faces dimension. A body bounded on both sides by one whole cylinder or circle takes its diameter (a cylinder or radial diameter dimension). Where a corner, or the outermost point of a curved edge, is the body's extreme on each side instead, as a mitred or slanted end's is, it is measured between those points (a linear dimension).}} or {chain: {points: [3 to 64 corners, in order along one line], direction?: as a linear one's, aligned being first to last}} or {baseline: {origin: a corner, targets: [2 to 64 corners, in any order], direction?: as a linear one's, aligned being from the origin to the last target, the others running toward the target farthest from it}: a dimension from the origin to each target, stacked 7 mm apart on paper, the nearest first; a target before the origin along the line, or in line with it, can't be measured} or {ordinate: as a baseline's, with 1 to 64 targets: each target's distance at the end of a leader from it, the origin's as 0, numbers that would overlap moved apart; a horizontal line runs right and a vertical one up, an aligned line or one along a direction runs from the origin toward the last target, and a target before the origin reads negative}; a chain's point or a set's origin or target may also be a centre annotation of the view, {mark}, {line_end: {line, end: a or b}} or {circle}, by its id, as a centres end; on a flat pattern view, which draws no model edges, its body's flat (#19754): {flat_distance: {a, b: places, direction?: as a linear one's, aligned being square to a line}: a corner or a hole's centre to another, a point to a line square to it, or across two parallel lines (an edge and a bend line, two opposite edges)}, {flat_length: {line: an edge or a bend, direction?}} or {flat_radial: {hole, diameter?: true (default) or false for its radius}}, a place being {edge: [x, y]}, {bend: [x, y] or its number in the bend table}, {corner: [x, y]} or {hole: [x, y]} in the flat's own mm (sheet.flat_pattern's, before the view's turn; drawing.scene.line's flat names one), the nearest of its kind: saved by where it lies and which way it faces, found again as the nearest of its kind facing that way within 5 sheet thicknesses of where it was (an edge or a corner that is the only one facing its way however far it moved), lost when there is none, ambiguous when two are as near or none of several is in reach; an edge is a point on it [x, y, z] in the design's frame, {point} or {body, index}, and a corner a point, {point} (measured horizontally, vertically or along a direction, a point where no corner is can be a circle's, an arc's or another curved edge's outermost point that way or the other, saved as that edge), {edges: [2 to 16 edges, or one: its end that no other edge reaches, as a dome's tip on its axis]}, {centre: an edge that is a circle or an arc}, {midpoint: a straight edge, its middle}, {slot_centre: either round end of a slot, the middle between the two}, {extreme: a circle, an arc or another curved edge, side: low or high} (that edge's outermost point against or along the dimension's direction, whatever else is at that point; measured horizontally, vertically or along a direction, and not on a section view) or {intersection: {a, b}} (the virtual sharp where two lines meet, each {edge} or {axis: a cylinder or cone face}, with its own path?), and a face a point on it, {point} or {body, index}, each with path?: the occurrences its body is placed through, from the top; offset_mm?: the dimension line's distance on paper, signed, on the view's own axes: a linear, length, chain or set one's line is above or left of what it measures when positive, below or right when negative, and a turned view turns those sides with it (default the drawing's dimension spacing, 10 unless drawing.dimension_spacing.set changes it; new face dimensions (including overall dimensions measured between faces) clear the farther face end on that side; past its circle's rim for a diameter shown as a linear dimension; a linear, length, chain or set one's on the side away from what it measures; a single linear, radial or overall dimension, chain or baseline uses the other side if only that side fits in the drawing space; a chain or baseline can also move closer if both sides cross the border; an ordinate set uses the other side, or moves closer, where its own would lie over another view or off the paper); text?: centred (default) or {at: [x, y]} from the view's centre; text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: [x, y], a point its line, arc or leader passes through, in paper mm from the sheet's lower-left corner, as edit's drag (instead of offset_mm and text; not a set's yet); decimals?: 0..6 (default 2; a length that would read 0 there shows its first digit); text_height?: the height its text is set at, in millimetres, 1 to 50 (default: the drawing's); length_format?: decimal (with its own decimals) or fractional_inch, where the drawing's unit is the inch (default: the drawing's), with fraction_denominator?: 2, 4, 8, 16, 32 or 64; alternate_unit?: its second unit (#22084): drawing (the default: the drawing's), none, or {unit, decimals, place} as drawing.set takes it; override_text?: its text, in which {value} is its measured number as it reads alone (⌀12.00), so `2× {value} THRU` follows the model, and {{ and }} are a brace each (not a chain's or a set's); first_end?, second_end?: how its lines end at the first thing it measures from and at the other end, each over its sheet's, filled_arrow, closed_arrow, open_arrow, oblique, dot, open_circle or none (a chain's or a set's at every member; a radius has a first end only, a diameter's first is the rim nearest its text, and an ordinate set has neither); tolerance?: {plus, minus}, {upper, lower} (in the drawing's units, degrees for an angle) or {fit: "H7"} shown in ISO 129-1 layout (not a chain's or a set's); role?: normal (default), auxiliary (a reference dimension, in parentheses) or exact (a basic dimension, boxed), never with a tolerance (not a chain's or a set's); dry_run?: true to answer what it would add, adding nothing (no id is taken, no undo step) → what drawing.dimension.inspect answers for it. Saved by the edges' names, never the points picked; one the view can't measure, or on a part it doesn't draw, is refused. For cylinder, faces and silhouettes dimensions, a drag can refuse a line between the measured ends. If so, place it past an end. This is the way to dimension a view, never a free line or text note; drawing.dimension.from_model brings the model's own dimensions in. One undo step; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "dimension",
  "id": "drawing.dimension.add",
  "label": "Add Drawing Dimension",
  "panel": "",
  "params": "view: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); kind: {linear: {a, b: corners, direction?: aligned (default), horizontal, vertical or {along: [x, y]}, reading?: projected (default) or true}}, {length: {edge, direction?, reading?}}, {angle: {a, b: lines, each an edge (straight, or round and seen edge-on; also as {edge: an edge}) or {axis: a cylinder or cone face} for its axis; reading?, other_side?}}, {radial: {edge: a circle or an arc the view sees face on, diameter?: by default for a whole circle or half a turn or more, linear?: a diameter shown as a linear dimension, horizontal, vertical or {along: [x, y]}}}, {pitch: {circle: a pitch circle's id on the same view, diameter?: true (default, its PCD) or false: it follows the holes, is lost while the circle is deleted, and its text starts as the drawing's pitch_text}}, {centres: {a, b: each {mark: a centre mark's id}, {line_end: {line: a centre line's id, end: a or b}}, {line: a centre line's id}, {circle: a pitch circle's id} (its centre), {point: a corner} or {edge: a straight edge}, the centre ones on the same view; direction?, reading?: as a linear one's: between points as a linear one, square to a line (aligned and projected only), between two parallel lines; it follows the model through them and is lost while one is deleted}}, {centre_angle: {a, b: each {line: a centre line's id}, {edge: a straight edge} or {radius: {circle: a pitch circle's id, hole: its hole's number from 0}}, reading?, other_side?: as an angle's: between lines as an angle, between two radii of one pitch circle the angle at its centre from one hole to the other (no other_side)}}, {cylinder: {face: a face of a whole cylinder the view doesn't see end-on, read as ⌀ between its silhouettes}}, {sphere: {face: a face of a sphere, read as S⌀ when the body's faces on it are the whole sphere, else as SR on the arc of its outline in the view that is on them}}, {cone: {face: a face of a cone whose two silhouettes in the view are on it, read as its included angle, foreshortened unless the view's plane holds its axis}}, {torus: {face: a face of a torus, the round of a round part's edge, on a view square to its axis: read as R, the tube's radius, on the arc of its outline that is on it}}, {silhouettes: {a, b: {face, side: near or far, the silhouette nearer the other cylinder or farther}, direction?: as a linear one's, aligned being square to them}: two of one cylinder make its cylinder dimension}, {faces: {a, b: flat, parallel faces the view sees edge-on, or an outside cylinder or sphere, read at its tangent square to the direction, direction?: as a linear one's, aligned being square to a flat one (two curved faces take a direction)}}, {overall: {body: a body's name, path?, direction?: horizontal (its width, default) or vertical (its height): its size in the view with rounded corners included, between the two flat faces that bound it, or to the tangent of a cylinder or sphere where it bounds the body, saved as a faces dimension. A body bounded on both sides by one whole cylinder or circle takes its diameter (a cylinder or radial diameter dimension). Where a corner, or the outermost point of a curved edge, is the body's extreme on each side instead, as a mitred or slanted end's is, it is measured between those points (a linear dimension).}} or {chain: {points: [3 to 64 corners, in order along one line], direction?: as a linear one's, aligned being first to last}} or {baseline: {origin: a corner, targets: [2 to 64 corners, in any order], direction?: as a linear one's, aligned being from the origin to the last target, the others running toward the target farthest from it}: a dimension from the origin to each target, stacked 7 mm apart on paper, the nearest first; a target before the origin along the line, or in line with it, can't be measured} or {ordinate: as a baseline's, with 1 to 64 targets: each target's distance at the end of a leader from it, the origin's as 0, numbers that would overlap moved apart; a horizontal line runs right and a vertical one up, an aligned line or one along a direction runs from the origin toward the last target, and a target before the origin reads negative}; a chain's point or a set's origin or target may also be a centre annotation of the view, {mark}, {line_end: {line, end: a or b}} or {circle}, by its id, as a centres end; on a flat pattern view, which draws no model edges, its body's flat (#19754): {flat_distance: {a, b: places, direction?: as a linear one's, aligned being square to a line}: a corner or a hole's centre to another, a point to a line square to it, or across two parallel lines (an edge and a bend line, two opposite edges)}, {flat_length: {line: an edge or a bend, direction?}} or {flat_radial: {hole, diameter?: true (default) or false for its radius}}, a place being {edge: [x, y]}, {bend: [x, y] or its number in the bend table}, {corner: [x, y]} or {hole: [x, y]} in the flat's own mm (sheet.flat_pattern's, before the view's turn; drawing.scene.line's flat names one), the nearest of its kind: saved by where it lies and which way it faces, found again as the nearest of its kind facing that way within 5 sheet thicknesses of where it was (an edge or a corner that is the only one facing its way however far it moved), lost when there is none, ambiguous when two are as near or none of several is in reach; an edge is a point on it [x, y, z] in the design's frame, {point} or {body, index}, and a corner a point, {point} (measured horizontally, vertically or along a direction, a point where no corner is can be a circle's, an arc's or another curved edge's outermost point that way or the other, saved as that edge), {edges: [2 to 16 edges, or one: its end that no other edge reaches, as a dome's tip on its axis]}, {centre: an edge that is a circle or an arc}, {midpoint: a straight edge, its middle}, {slot_centre: either round end of a slot, the middle between the two}, {extreme: a circle, an arc or another curved edge, side: low or high} (that edge's outermost point against or along the dimension's direction, whatever else is at that point; measured horizontally, vertically or along a direction, and not on a section view) or {intersection: {a, b}} (the virtual sharp where two lines meet, each {edge} or {axis: a cylinder or cone face}, with its own path?), and a face a point on it, {point} or {body, index}, each with path?: the occurrences its body is placed through, from the top; offset_mm?: the dimension line's distance on paper, signed, on the view's own axes: a linear, length, chain or set one's line is above or left of what it measures when positive, below or right when negative, and a turned view turns those sides with it (default the drawing's dimension spacing, 10 unless drawing.dimension_spacing.set changes it; new face dimensions (including overall dimensions measured between faces) clear the farther face end on that side; past its circle's rim for a diameter shown as a linear dimension; a linear, length, chain or set one's on the side away from what it measures; a single linear, radial or overall dimension, chain or baseline uses the other side if only that side fits in the drawing space; a chain or baseline can also move closer if both sides cross the border; an ordinate set uses the other side, or moves closer, where its own would lie over another view or off the paper); text?: centred (default) or {at: [x, y]} from the view's centre; text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: [x, y], a point its line, arc or leader passes through, in paper mm from the sheet's lower-left corner, as edit's drag (instead of offset_mm and text; not a set's yet); decimals?: 0..6 (default 2; a length that would read 0 there shows its first digit); text_height?: the height its text is set at, in millimetres, 1 to 50 (default: the drawing's); length_format?: decimal (with its own decimals) or fractional_inch, where the drawing's unit is the inch (default: the drawing's), with fraction_denominator?: 2, 4, 8, 16, 32 or 64; alternate_unit?: its second unit (#22084): drawing (the default: the drawing's), none, or {unit, decimals, place} as drawing.set takes it; override_text?: its text, in which {value} is its measured number as it reads alone (⌀12.00), so `2× {value} THRU` follows the model, and {{ and }} are a brace each (not a chain's or a set's); first_end?, second_end?: how its lines end at the first thing it measures from and at the other end, each over its sheet's, filled_arrow, closed_arrow, open_arrow, oblique, dot, open_circle or none (a chain's or a set's at every member; a radius has a first end only, a diameter's first is the rim nearest its text, and an ordinate set has neither); tolerance?: {plus, minus}, {upper, lower} (in the drawing's units, degrees for an angle) or {fit: \"H7\"} shown in ISO 129-1 layout (not a chain's or a set's); role?: normal (default), auxiliary (a reference dimension, in parentheses) or exact (a basic dimension, boxed), never with a tolerance (not a chain's or a set's); dry_run?: true to answer what it would add, adding nothing (no id is taken, no undo step) → what drawing.dimension.inspect answers for it. Saved by the edges' names, never the points picked; one the view can't measure, or on a part it doesn't draw, is refused. For cylinder, faces and silhouettes dimensions, a drag can refuse a line between the measured ends. If so, place it past an end. This is the way to dimension a view, never a free line or text note; drawing.dimension.from_model brings the model's own dimensions in. One undo step; no model is evaluated.",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | metadata changed | input: modified |
| 0.74.0 | metadata changed | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified, output: modified |
| 0.57.0 | metadata changed | input: modified |
| 0.56.0 | unchanged | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | metadata changed | input: modified, output: modified |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
