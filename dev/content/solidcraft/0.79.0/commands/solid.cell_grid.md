{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "solid.cell_grid",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/solid.cell_grid.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/solid.cell_grid.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/solid.cell_grid.json)

## Input JSON Schema

Fill the closed profiles of a sketch with cells of one shape and cut them out of the bodies (vents, speaker grilles, weight-saving pockets), or with \`mode: raised\` stand them on the sketch plane as material (knurling, grip pads, standoffs). A profile's outer loop is the field to fill; a loop inside it is a keep-out that no cell crosses. The cells are cut in one operation, up to 1000 (the command help names the limit); a sheet metal body is refused (use \`sheet.perforate\`). The faces cut have no stable names yet.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` web ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | The wall between neighbouring cells, at least 0.001 mm. |  |
| ` anchor ` | [` PointExpr3 `](#input-json-schema-type-pointexpr3) | No | A cell's centre sits at this point, projected onto the sketch's plane: two grids with the same anchor, angle, size and web line up across parts. Default: the sketch's origin. |  |
| ` angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | The grid's rotation about the anchor. Default: 0. |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` cell_angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | With \`shape: sketch\`, the cell's turn about its own origin, apart from \`angle\`, which turns the whole grid. Default: 0. |  |
| ` cell_origin ` | [` PointExpr2 `](#input-json-schema-type-pointexpr2) | No | With \`shape: sketch\`, the cell's origin in the cell sketch's own coordinates: the point that sits at each lattice point. Default: the profile's centroid. |  |
| ` cell_sketch ` | [` IdOrName `](#input-json-schema-type-idorname) | No | With \`shape: sketch\`, the sketch holding the cell, by id or name: exactly one closed profile without holes, of lines and arcs, drawn and constrained like any sketch. Required with \`shape: sketch\`, refused otherwise. |  |
| ` clip ` | [` CellClipParam `](#input-json-schema-type-cellclipparam) \| ` null ` | No | What happens to cells the field's edge crosses. Default: snap; \`whole\` with \`shape: sketch\`, which refuses \`snap\`. |  |
| ` corner_radius ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Rounds each corner of a \`voronoi\` cell with this radius. Default 0: sharp corners. |  |
| ` depth ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | How deep the cells are cut, or how high they stand when raised, along the sketch normal. Required unless \`through\_all\`. |  |
| ` direction ` | [` Direction `](#input-json-schema-type-direction) \| ` null ` | No | Which way to cut or raise. Default: positive (along the sketch normal). |  |
| ` dot_grid ` | [` DotGridParam `](#input-json-schema-type-dotgridparam) \| ` null ` | No | How the centres of \`circle\` and \`polygon\` cells are laid out. Default: hexagonal. |  |
| ` flip ` | ` boolean \| null ` | No | With \`shape: sketch\`, mirror every other cell (those with row plus column odd) in the vertical axis through its origin, for cells that interlock. Default: false. | default: ` null ` |
| ` irregularity ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | How far a \`voronoi\` cell's centre moves, from 0 (the hexagonal grid's centres) to 1 (as far as they can be). Default: 0.7. |  |
| ` keepout_clip ` | [` CellClipParam `](#input-json-schema-type-cellclipparam) \| ` null ` | No | What happens to cells a keep-out's edge crosses (a loop inside the field). Default: the same as \`clip\`, so one mode serves every loop. Not \`snap\` with \`shape: sketch\`. |  |
| ` margin ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The least clearance from a cell to every edge of the field and its keep-outs, with \`clip: whole\`. Default 0: a cell may touch an edge. |  |
| ` mode ` | [` CellGridModeParam `](#input-json-schema-type-cellgridmodeparam) \| ` null ` | No | What to do with the cells: cut them out, or raise them as material. Default: cut. |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` pitch_x ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | With \`shape: sketch\`, the distance between cell origins along a row, at least 0.001 mm. Required with \`shape: sketch\`. |  |
| ` pitch_y ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | With \`shape: sketch\`, the distance between rows, at least 0.001 mm. Required with \`shape: sketch\`. |  |
| ` profiles ` | [` Profiles `](#input-json-schema-type-profiles) | No | Which of the sketch's profiles hold the field and its keep-outs. Default: every drawn profile, a loop inside another being its keep-out. |  |
| ` seed ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | Which pseudo-random pattern a \`voronoi\` grid uses: a whole number, default 0. |  |
| ` shape ` | [` CellShapeParam `](#input-json-schema-type-cellshapeparam) \| ` null ` | No | The cells' shape. Default: hexagon. \`sketch\` repeats the profile of \`cell\_sketch\`. |  |
| ` sides ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | Sides of a \`polygon\` cell: a whole number from 3 to 64. Default: 8. |  |
| ` size ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | A cell's inscribed diameter, at least 0.001 mm. Required except with \`shape: sketch\`, where it is not used. |  |
| ` sketch ` | [` IdOrName `](#input-json-schema-type-idorname) | No | The sketch holding the field, by id or name. Default: the active sketch, else the last one. |  |
| ` snap_inset ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | With \`clip: snap\`, how many lattice lines further in each straight field edge moves after it snaps: a whole number, default 0. The edge cells become whole cells and the rim a whole number of grid rows thicker. Keep-outs are not moved. |  |
| ` stagger ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | With \`shape: sketch\`, how far each row shifts along the row against the one before, as a fraction of \`pitch\_x\`, from 0 to 1 (0.5: hexagonal and brick layouts). Default: 0. |  |
| ` target_features ` | [` FeatureRefList `](#input-json-schema-type-featurereflist) \| ` null ` | No | Upstream features whose live created bodies are cut or joined. |  |
| ` targets ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to cut, or to join the raised cells to. Default: the bodies of the active component (or \`participants\`). |  |
| ` through_all ` | ` boolean \| null ` | No | Cut through every body in the way, instead of \`depth\`. Refused with \`mode: raised\`. | default: ` null ` |


### Structure: ` angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` cell_angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` clip `

- ` anyOf 1 ` — [` CellClipParam `](#input-json-schema-type-cellclipparam)
- ` anyOf 2 ` — ` null `

### Structure: ` corner_radius `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` depth `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` direction `

- ` anyOf 1 ` — [` Direction `](#input-json-schema-type-direction)
- ` anyOf 2 ` — ` null `

### Structure: ` dot_grid `

- ` anyOf 1 ` — [` DotGridParam `](#input-json-schema-type-dotgridparam)
- ` anyOf 2 ` — ` null `

### Structure: ` irregularity `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` keepout_clip `

- ` anyOf 1 ` — [` CellClipParam `](#input-json-schema-type-cellclipparam)
- ` anyOf 2 ` — ` null `

### Structure: ` margin `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` mode `

- ` anyOf 1 ` — [` CellGridModeParam `](#input-json-schema-type-cellgridmodeparam)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` pitch_x `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` pitch_y `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` seed `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` shape `

- ` anyOf 1 ` — [` CellShapeParam `](#input-json-schema-type-cellshapeparam)
- ` anyOf 2 ` — ` null `

### Structure: ` sides `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` size `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` snap_inset `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` stagger `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` target_features `

- ` anyOf 1 ` — [` FeatureRefList `](#input-json-schema-type-featurereflist)
- ` anyOf 2 ` — ` null `

### Structure: ` targets `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type CellClipParam

` "whole" ` \| ` "snap" ` \| ` "free" `

What happens to a cell the field's edge crosses.

- ` oneOf 1 ` — ` "whole" `: Only cells entirely inside the field are cut.
- ` oneOf 2 ` — ` "snap" `: Cells next to an edge are cut along the grid's own lines, so the edge cells match the rest.
- ` oneOf 3 ` — ` "free" `: Cells next to an edge are trimmed to the edge as drawn.

#### Input JSON Schema type CellGridModeParam

` "cut" ` \| ` "raised" `

What the feature does with its cells.

- ` oneOf 1 ` — ` "cut" `: Cut the cells out of the bodies.
- ` oneOf 2 ` — ` "raised" `: Add the cells as material: they stand \`depth\` from the sketch plane in \`direction\`, joined to the bodies (a new body if there is none). Not with \`through\_all\`.

#### Input JSON Schema type CellShapeParam

` "hexagon" ` \| ` "square" ` \| ` "triangle" ` \| ` "circle" ` \| ` "polygon" ` \| ` "voronoi" ` \| ` "sketch" `

A cell's shape. Every shape has its inscribed diameter \`size\`.

- ` oneOf 1 ` — ` "hexagon" `: Regular hexagons, flat-top at angle 0.
- ` oneOf 2 ` — ` "square" `: Axis-aligned squares.
- ` oneOf 3 ` — ` "triangle" `: Equilateral triangles pointing up and down alternately.
- ` oneOf 4 ` — ` "circle" `: Circles, on a \`dot\_grid\`.
- ` oneOf 5 ` — ` "polygon" `: Regular polygons of \`sides\` sides, on a \`dot\_grid\`.
- ` oneOf 6 ` — ` "voronoi" `: Irregular convex cells: the Voronoi cells of the hexagonal grid's centres, each moved by a pseudo-random offset from \`seed\`.
- ` oneOf 7 ` — ` "sketch" `: Your own cell: the one closed profile of the sketch \`cell\_sketch\`, repeated on a lattice of \`pitch\_x\`, \`pitch\_y\` and \`stagger\`. \`size\`, \`sides\` and \`dot\_grid\` are not used, and \`clip\` defaults to \`whole\` (\`snap\` is refused).

#### Input JSON Schema type Direction

` string `

Which way to extrude: positive (the default), negative, or symmetric (the distance is the total thickness, split evenly around the start plane). one\_side is an alias of positive; reverse and flip of negative. Matching ignores case. enum: ` ["positive", "negative", "symmetric", "one_side", "reverse", "flip"] `


#### Input JSON Schema type DotGridParam

` "hexagonal" ` \| ` "square" `

How circle and polygon cells' centres are laid out.

- ` oneOf 1 ` — ` "hexagonal" `: Rows offset by half a pitch.
- ` oneOf 2 ` — ` "square" `: Rows and columns.

#### Input JSON Schema type FeatureRefList

` integer \| string ` \| ` array ` of (` integer \| string `)

Upstream feature(s), by id or name, whose live created bodies are dynamically selected.

- ` anyOf 1 ` — ` integer \| string `: A feature by id (a whole number) or by name. minimum: ` 0 `
- ` anyOf 2 ` — ` array ` of (` integer \| string `): minItems: ` 0 `; maxItems: ` 10000 `
    - ` Array item ` — ` integer \| string `: A feature by id (a whole number) or by name. minimum: ` 0 `

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type NumberExpr

` number ` \| ` string `

A number with no unit, or an expression such as "k / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type PointExpr2

` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| ` object `

A point of a sketch: \[x, y\] or \{"x", "y"\}, each a number in mm or a length expression.

- ` anyOf 1 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` object `
    - ` x ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` y ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)

#### Input JSON Schema type PointExpr3

` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| ` object `

A point: \[x, y, z\] or \{"x", "y", "z"\}, each a number in mm or a length expression.

- ` anyOf 1 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` object `
    - ` x ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` y ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` z ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)

#### Input JSON Schema type Profiles

` string ` \| ` integer ` \| ` array ` of (` integer `) \| ` array ` of (` object `) \| ` array ` of (` array ` of (` string `) \| ` object ` \| ` object `) \| ` array ` of (` integer ` \| ` object ` \| ` array ` of (` string `) \| ` object ` \| ` object `) \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

Which sketch profiles to use: "all" (every drawn profile, drawn holes filled, letters keeping their counters; any case), an index, or a list of indices, of \{"point": \[x, y\]\} inside a profile, or of curve selections (a list of curve ids, \{"curves": \[ids\]\} or \{"loops": \[...\]\}), or a list mixing those picks, read with the feature's sketch. Picks by index or point are stored by the curves around the profile. Left out, a solid feature takes every drawn profile, a loop inside another its hole, projected edges neither adding nor cutting; where the sketch has such a loop that is usually saved as \{"type": "drawn\_material\_filled"\}, worked out again on every rebuild (a sketch past the size the nesting is worked out within saves "all", and whole faces a projection outlines keep their face pick).

- ` anyOf 1 ` — ` string `: pattern: ` "^[Aa][Ll][Ll]$" `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
- ` anyOf 3 ` — ` array ` of (` integer `): minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
- ` anyOf 4 ` — ` array ` of (` object `): minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` object `
        - ` point ` — [` Point2 `](#input-json-schema-type-point2) (required in this object)
- ` anyOf 5 ` — ` array ` of (` array ` of (` string `) \| ` object ` \| ` object `): minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` array ` of (` string `) \| ` object ` \| ` object `
        - ` anyOf 1 ` — ` array ` of (` string `): minItems: ` 1 `
            - ` Array item ` — ` string `
        - ` anyOf 2 ` — ` object `
            - ` curves ` — ` string ` \| ` array ` of (` string `) (required in this object)
                - Further nesting: see exact JSON Schema.
        - ` anyOf 3 ` — ` object `
            - ` loops ` — ` array ` of (` object `) (required in this object): minItems: ` 1 `
                - Further nesting: see exact JSON Schema.
- ` anyOf 6 ` — ` array ` of (` integer ` \| ` object ` \| ` array ` of (` string `) \| ` object ` \| ` object `): minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` integer ` \| ` object ` \| ` array ` of (` string `) \| ` object ` \| ` object `
        - ` anyOf 1 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
        - ` anyOf 2 ` — ` object `
            - ` point ` — [` Point2 `](#input-json-schema-type-point2) (required in this object)
        - ` anyOf 3 ` — ` array ` of (` string `): minItems: ` 1 `
            - ` Array item ` — ` string `
        - ` anyOf 4 ` — ` object `
            - ` curves ` — ` string ` \| ` array ` of (` string `) (required in this object)
                - Further nesting: see exact JSON Schema.
        - ` anyOf 5 ` — ` object `
            - ` loops ` — ` array ` of (` object `) (required in this object): minItems: ` 1 `
                - Further nesting: see exact JSON Schema.
- ` anyOf 7 ` — ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `: Internal selections written by the app.
    - ` anyOf 1 ` — ` object `
        - ` type ` — ` enum ` (required in this object): enum: ` ["whole_boundaries"] `
    - ` anyOf 2 ` — ` object `
        - ` type ` — ` enum ` (required in this object): enum: ` ["drawn_material", "drawn_material_filled"] `
    - ` anyOf 3 ` — ` object `
        - ` links ` — ` array ` of (` string `) (required in this object): minItems: ` 1 `; maxItems: ` 128 `
            - ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `
        - ` type ` — ` enum ` (required in this object): enum: ` ["text_regions"] `
    - ` anyOf 4 ` — ` object `
        - ` links ` — ` array ` of (` string `) (required in this object): minItems: ` 1 `; maxItems: ` 128 `
            - ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `
        - ` type ` — ` enum ` (required in this object): enum: ` ["linked_faces"] `
    - ` anyOf 5 ` — ` object `
        - ` loops ` — ` array ` of (` array ` of (` object `)) (required in this object): At most 65,536 curve entries across all loops. minItems: ` 1 `; maxItems: ` 1024 `
            - ` Array item ` — ` array ` of (` object `): minItems: ` 1 `; maxItems: ` 512 `
                - Further nesting: see exact JSON Schema.
        - ` type ` — ` enum ` (required in this object): enum: ` ["sided_curves"] `
    - ` anyOf 6 ` — ` object `
        - ` offset_boundaries ` — ` array ` of (` string `) (required in this object): minItems: ` 1 `; maxItems: ` 128 `
            - ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `
    - ` anyOf 7 ` — ` object `
        - ` associations ` — ` array ` of (` string `) (required in this object): minItems: ` 1 `; maxItems: ` 128 `
            - ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `
        - ` type ` — ` enum ` (required in this object): enum: ` ["offset_boundaries"] `

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AngleExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
    },
    "CellClipParam": {
      "description": "What happens to a cell the field's edge crosses.",
      "oneOf": [
        {
          "const": "whole",
          "description": "Only cells entirely inside the field are cut.",
          "type": "string"
        },
        {
          "const": "snap",
          "description": "Cells next to an edge are cut along the grid's own lines, so the edge cells match the rest.",
          "type": "string"
        },
        {
          "const": "free",
          "description": "Cells next to an edge are trimmed to the edge as drawn.",
          "type": "string"
        }
      ]
    },
    "CellGridModeParam": {
      "description": "What the feature does with its cells.",
      "oneOf": [
        {
          "const": "cut",
          "description": "Cut the cells out of the bodies.",
          "type": "string"
        },
        {
          "const": "raised",
          "description": "Add the cells as material: they stand `depth` from the sketch plane in `direction`, joined\nto the bodies (a new body if there is none). Not with `through_all`.",
          "type": "string"
        }
      ]
    },
    "CellShapeParam": {
      "description": "A cell's shape. Every shape has its inscribed diameter `size`.",
      "oneOf": [
        {
          "const": "hexagon",
          "description": "Regular hexagons, flat-top at angle 0.",
          "type": "string"
        },
        {
          "const": "square",
          "description": "Axis-aligned squares.",
          "type": "string"
        },
        {
          "const": "triangle",
          "description": "Equilateral triangles pointing up and down alternately.",
          "type": "string"
        },
        {
          "const": "circle",
          "description": "Circles, on a `dot_grid`.",
          "type": "string"
        },
        {
          "const": "polygon",
          "description": "Regular polygons of `sides` sides, on a `dot_grid`.",
          "type": "string"
        },
        {
          "const": "voronoi",
          "description": "Irregular convex cells: the Voronoi cells of the hexagonal grid's centres, each moved by a\npseudo-random offset from `seed`.",
          "type": "string"
        },
        {
          "const": "sketch",
          "description": "Your own cell: the one closed profile of the sketch `cell_sketch`, repeated on a lattice\nof `pitch_x`, `pitch_y` and `stagger`. `size`, `sides` and `dot_grid` are not used, and\n`clip` defaults to `whole` (`snap` is refused).",
          "type": "string"
        }
      ]
    },
    "Direction": {
      "description": "Which way to extrude: positive (the default), negative, or symmetric (the distance is the total thickness, split evenly around the start plane). one_side is an alias of positive; reverse and flip of negative. Matching ignores case.",
      "enum": [
        "positive",
        "negative",
        "symmetric",
        "one_side",
        "reverse",
        "flip"
      ],
      "type": "string"
    },
    "DotGridParam": {
      "description": "How circle and polygon cells' centres are laid out.",
      "oneOf": [
        {
          "const": "hexagonal",
          "description": "Rows offset by half a pitch.",
          "type": "string"
        },
        {
          "const": "square",
          "description": "Rows and columns.",
          "type": "string"
        }
      ]
    },
    "FeatureRefList": {
      "anyOf": [
        {
          "description": "A feature by id (a whole number) or by name.",
          "minimum": 0,
          "type": [
            "integer",
            "string"
          ]
        },
        {
          "items": {
            "description": "A feature by id (a whole number) or by name.",
            "minimum": 0,
            "type": [
              "integer",
              "string"
            ]
          },
          "maxItems": 10000,
          "minItems": 0,
          "type": "array"
        }
      ],
      "description": "Upstream feature(s), by id or name, whose live created bodies are dynamically selected."
    },
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "LengthExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
    },
    "NumberExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A number with no unit, or an expression such as \"k / 2\"."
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
    "PointExpr2": {
      "anyOf": [
        {
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "$ref": "#/$defs/LengthExpr"
            },
            "y": {
              "$ref": "#/$defs/LengthExpr"
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A point of a sketch: [x, y] or {\"x\", \"y\"}, each a number in mm or a length expression."
    },
    "PointExpr3": {
      "anyOf": [
        {
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "$ref": "#/$defs/LengthExpr"
            },
            "y": {
              "$ref": "#/$defs/LengthExpr"
            },
            "z": {
              "$ref": "#/$defs/LengthExpr"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A point: [x, y, z] or {\"x\", \"y\", \"z\"}, each a number in mm or a length expression."
    },
    "Profiles": {
      "anyOf": [
        {
          "pattern": "^[Aa][Ll][Ll]$",
          "type": "string"
        },
        {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        {
          "items": {
            "maximum": 18446744073709551615,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 10000,
          "minItems": 1,
          "type": "array"
        },
        {
          "items": {
            "properties": {
              "point": {
                "$ref": "#/$defs/Point2"
              }
            },
            "required": [
              "point"
            ],
            "type": "object"
          },
          "maxItems": 10000,
          "minItems": 1,
          "type": "array"
        },
        {
          "items": {
            "anyOf": [
              {
                "items": {
                  "type": "string"
                },
                "minItems": 1,
                "type": "array"
              },
              {
                "properties": {
                  "curves": {
                    "anyOf": [
                      {
                        "type": "string"
                      },
                      {
                        "items": {
                          "type": "string"
                        },
                        "minItems": 1,
                        "type": "array"
                      }
                    ]
                  }
                },
                "required": [
                  "curves"
                ],
                "type": "object"
              },
              {
                "not": {
                  "required": [
                    "curves"
                  ]
                },
                "properties": {
                  "loops": {
                    "items": {
                      "properties": {
                        "curves": {
                          "anyOf": [
                            {
                              "type": "string"
                            },
                            {
                              "items": {
                                "type": "string"
                              },
                              "minItems": 1,
                              "type": "array"
                            }
                          ]
                        },
                        "outer": {
                          "type": "boolean"
                        }
                      },
                      "required": [
                        "curves"
                      ],
                      "type": "object"
                    },
                    "minItems": 1,
                    "type": "array"
                  }
                },
                "required": [
                  "loops"
                ],
                "type": "object"
              }
            ]
          },
          "maxItems": 10000,
          "minItems": 1,
          "not": {
            "items": {
              "required": [
                "point"
              ],
              "type": "object"
            }
          },
          "type": "array"
        },
        {
          "items": {
            "anyOf": [
              {
                "maximum": 18446744073709551615,
                "minimum": 0,
                "type": "integer"
              },
              {
                "not": {
                  "anyOf": [
                    {
                      "required": [
                        "curves"
                      ]
                    },
                    {
                      "required": [
                        "loops"
                      ]
                    }
                  ]
                },
                "properties": {
                  "point": {
                    "$ref": "#/$defs/Point2"
                  }
                },
                "required": [
                  "point"
                ],
                "type": "object"
              },
              {
                "items": {
                  "type": "string"
                },
                "minItems": 1,
                "type": "array"
              },
              {
                "properties": {
                  "curves": {
                    "anyOf": [
                      {
                        "type": "string"
                      },
                      {
                        "items": {
                          "type": "string"
                        },
                        "minItems": 1,
                        "type": "array"
                      }
                    ]
                  }
                },
                "required": [
                  "curves"
                ],
                "type": "object"
              },
              {
                "not": {
                  "required": [
                    "curves"
                  ]
                },
                "properties": {
                  "loops": {
                    "items": {
                      "properties": {
                        "curves": {
                          "anyOf": [
                            {
                              "type": "string"
                            },
                            {
                              "items": {
                                "type": "string"
                              },
                              "minItems": 1,
                              "type": "array"
                            }
                          ]
                        },
                        "outer": {
                          "type": "boolean"
                        }
                      },
                      "required": [
                        "curves"
                      ],
                      "type": "object"
                    },
                    "minItems": 1,
                    "type": "array"
                  }
                },
                "required": [
                  "loops"
                ],
                "type": "object"
              }
            ]
          },
          "maxItems": 10000,
          "minItems": 1,
          "not": {
            "items": {
              "required": [
                "point"
              ],
              "type": "object"
            }
          },
          "type": "array"
        },
        {
          "anyOf": [
            {
              "properties": {
                "type": {
                  "enum": [
                    "whole_boundaries"
                  ]
                }
              },
              "required": [
                "type"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "type": {
                  "enum": [
                    "drawn_material",
                    "drawn_material_filled"
                  ]
                }
              },
              "required": [
                "type"
              ],
              "type": "object"
            },
            {
              "properties": {
                "links": {
                  "items": {
                    "maxLength": 512,
                    "minLength": 1,
                    "type": "string"
                  },
                  "maxItems": 128,
                  "minItems": 1,
                  "type": "array",
                  "uniqueItems": true
                },
                "type": {
                  "enum": [
                    "text_regions"
                  ]
                }
              },
              "required": [
                "type",
                "links"
              ],
              "type": "object"
            },
            {
              "properties": {
                "links": {
                  "items": {
                    "maxLength": 512,
                    "minLength": 1,
                    "type": "string"
                  },
                  "maxItems": 128,
                  "minItems": 1,
                  "type": "array",
                  "uniqueItems": true
                },
                "type": {
                  "enum": [
                    "linked_faces"
                  ]
                }
              },
              "required": [
                "type",
                "links"
              ],
              "type": "object"
            },
            {
              "properties": {
                "loops": {
                  "description": "At most 65,536 curve entries across all loops.",
                  "items": {
                    "items": {
                      "additionalProperties": false,
                      "properties": {
                        "curve": {
                          "type": "string"
                        },
                        "side": {
                          "enum": [
                            "inside",
                            "outside",
                            "left",
                            "right",
                            "both"
                          ]
                        }
                      },
                      "required": [
                        "curve",
                        "side"
                      ],
                      "type": "object"
                    },
                    "maxItems": 512,
                    "minItems": 1,
                    "type": "array"
                  },
                  "maxItems": 1024,
                  "minItems": 1,
                  "type": "array"
                },
                "type": {
                  "enum": [
                    "sided_curves"
                  ]
                }
              },
              "required": [
                "type",
                "loops"
              ],
              "type": "object"
            },
            {
              "not": {
                "properties": {
                  "type": {
                    "enum": [
                      "whole_boundaries",
                      "drawn_material",
                      "drawn_material_filled"
                    ]
                  }
                },
                "required": [
                  "type"
                ]
              },
              "properties": {
                "offset_boundaries": {
                  "items": {
                    "maxLength": 512,
                    "minLength": 1,
                    "type": "string"
                  },
                  "maxItems": 128,
                  "minItems": 1,
                  "type": "array",
                  "uniqueItems": true
                }
              },
              "required": [
                "offset_boundaries"
              ],
              "type": "object"
            },
            {
              "not": {
                "required": [
                  "offset_boundaries"
                ]
              },
              "properties": {
                "associations": {
                  "items": {
                    "maxLength": 512,
                    "minLength": 1,
                    "type": "string"
                  },
                  "maxItems": 128,
                  "minItems": 1,
                  "type": "array",
                  "uniqueItems": true
                },
                "type": {
                  "enum": [
                    "offset_boundaries"
                  ]
                }
              },
              "required": [
                "type",
                "associations"
              ],
              "type": "object"
            }
          ],
          "description": "Internal selections written by the app."
        }
      ],
      "description": "Which sketch profiles to use: \"all\" (every drawn profile, drawn holes filled, letters keeping their counters; any case), an index, or a list of indices, of {\"point\": [x, y]} inside a profile, or of curve selections (a list of curve ids, {\"curves\": [ids]} or {\"loops\": [...]}), or a list mixing those picks, read with the feature's sketch. Picks by index or point are stored by the curves around the profile. Left out, a solid feature takes every drawn profile, a loop inside another its hole, projected edges neither adding nor cutting; where the sketch has such a loop that is usually saved as {\"type\": \"drawn_material_filled\"}, worked out again on every rebuild (a sketch past the size the nesting is worked out within saves \"all\", and whole faces a projection outlines keep their face pick)."
    },
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Fill the closed profiles of a sketch with cells of one shape and cut them out of the bodies\n(vents, speaker grilles, weight-saving pockets), or with `mode: raised` stand them on the\nsketch plane as material (knurling, grip pads, standoffs). A profile's outer loop is the field to fill;\na loop inside it is a keep-out that no cell crosses. The cells are cut in one operation, up to\n1000 (the command help names the limit); a sheet metal body is refused (use\n`sheet.perforate`). The faces cut have no stable names yet.",
  "properties": {
    "anchor": {
      "$ref": "#/$defs/PointExpr3",
      "description": "A cell's centre sits at this point, projected onto the sketch's plane: two grids with the\nsame anchor, angle, size and web line up across parts. Default: the sketch's origin."
    },
    "angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The grid's rotation about the anchor. Default: 0."
    },
    "body_name": {
      "default": null,
      "description": "The new body's name.",
      "type": [
        "string",
        "null"
      ]
    },
    "body_names": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Names for the new bodies, in order."
    },
    "cell_angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `shape: sketch`, the cell's turn about its own origin, apart from `angle`, which\nturns the whole grid. Default: 0."
    },
    "cell_origin": {
      "$ref": "#/$defs/PointExpr2",
      "description": "With `shape: sketch`, the cell's origin in the cell sketch's own coordinates: the point\nthat sits at each lattice point. Default: the profile's centroid."
    },
    "cell_sketch": {
      "$ref": "#/$defs/IdOrName",
      "description": "With `shape: sketch`, the sketch holding the cell, by id or name: exactly one closed\nprofile without holes, of lines and arcs, drawn and constrained like any sketch.\nRequired with `shape: sketch`, refused otherwise."
    },
    "clip": {
      "anyOf": [
        {
          "$ref": "#/$defs/CellClipParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "What happens to cells the field's edge crosses. Default: snap; `whole` with\n`shape: sketch`, which refuses `snap`."
    },
    "corner_radius": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Rounds each corner of a `voronoi` cell with this radius. Default 0: sharp corners."
    },
    "depth": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How deep the cells are cut, or how high they stand when raised, along the sketch normal.\nRequired unless `through_all`."
    },
    "direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/Direction"
        },
        {
          "type": "null"
        }
      ],
      "description": "Which way to cut or raise. Default: positive (along the sketch normal)."
    },
    "dot_grid": {
      "anyOf": [
        {
          "$ref": "#/$defs/DotGridParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "How the centres of `circle` and `polygon` cells are laid out. Default: hexagonal."
    },
    "flip": {
      "default": null,
      "description": "With `shape: sketch`, mirror every other cell (those with row plus column odd) in the\nvertical axis through its origin, for cells that interlock. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "irregularity": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far a `voronoi` cell's centre moves, from 0 (the hexagonal grid's centres) to 1 (as\nfar as they can be). Default: 0.7."
    },
    "keepout_clip": {
      "anyOf": [
        {
          "$ref": "#/$defs/CellClipParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "What happens to cells a keep-out's edge crosses (a loop inside the field). Default: the\nsame as `clip`, so one mode serves every loop. Not `snap` with `shape: sketch`."
    },
    "margin": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The least clearance from a cell to every edge of the field and its keep-outs, with\n`clip: whole`. Default 0: a cell may touch an edge."
    },
    "mode": {
      "anyOf": [
        {
          "$ref": "#/$defs/CellGridModeParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "What to do with the cells: cut them out, or raise them as material. Default: cut."
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "participants": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies taking part, each an existing body or `*`; what that changes depends on the\nfeature."
    },
    "pitch_x": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `shape: sketch`, the distance between cell origins along a row, at least 0.001 mm.\nRequired with `shape: sketch`."
    },
    "pitch_y": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `shape: sketch`, the distance between rows, at least 0.001 mm. Required with\n`shape: sketch`."
    },
    "profiles": {
      "$ref": "#/$defs/Profiles",
      "description": "Which of the sketch's profiles hold the field and its keep-outs. Default: every drawn\nprofile, a loop inside another being its keep-out."
    },
    "seed": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Which pseudo-random pattern a `voronoi` grid uses: a whole number, default 0."
    },
    "shape": {
      "anyOf": [
        {
          "$ref": "#/$defs/CellShapeParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "The cells' shape. Default: hexagon. `sketch` repeats the profile of `cell_sketch`."
    },
    "sides": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Sides of a `polygon` cell: a whole number from 3 to 64. Default: 8."
    },
    "size": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "A cell's inscribed diameter, at least 0.001 mm. Required except with `shape: sketch`,\nwhere it is not used."
    },
    "sketch": {
      "$ref": "#/$defs/IdOrName",
      "description": "The sketch holding the field, by id or name. Default: the active sketch, else the last one."
    },
    "snap_inset": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `clip: snap`, how many lattice lines further in each straight field edge moves after\nit snaps: a whole number, default 0. The edge cells become whole cells and the rim a\nwhole number of grid rows thicker. Keep-outs are not moved."
    },
    "stagger": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `shape: sketch`, how far each row shifts along the row against the one before, as a\nfraction of `pitch_x`, from 0 to 1 (0.5: hexagonal and brick layouts). Default: 0."
    },
    "target_features": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureRefList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Upstream features whose live created bodies are cut or joined."
    },
    "targets": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies to cut, or to join the raised cells to. Default: the bodies of the active component (or `participants`)."
    },
    "through_all": {
      "default": null,
      "description": "Cut through every body in the way, instead of `depth`. Refused with `mode: raised`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "web": {
      "$ref": "#/$defs/LengthExpr",
      "description": "The wall between neighbouring cells, at least 0.001 mm."
    }
  },
  "required": [
    "web"
  ],
  "title": "CellGridParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What a feature command returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds; \`null\` when that is not known (its result was taken from a design file that keeps no times, and not evaluated since). | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a Boolean that needed a retry, a reference found again elsewhere), or \`null\`. |  |
| ` broken ` | ` array \| null ` | No | A fillet or chamfer made with \`after\` and \`allow\_errors: true\`: the later features it broke; empty when it broke none. Left out otherwise. |  |
| ` component ` | ` integer \| null ` | No | The component a feature made with \`operation: new\_component\`. Left out otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` error ` | ` string \| null ` | No | Why the feature fails to build, when it was kept in its failed state (\`Session::set\_keep\_failed\_features\`, #34504). Left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message: a hole's start moved to the first face, or a cut or intersect split a body into pieces (each with its volume; the first keeps the body's name, #29302). |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` picks ` | ` array ` of ([` PickedEdge `](#output-json-schema-type-pickededge)) | No | A new fillet's or chamfer's edge picks, in the order given: the edge each one took and how far the pick was from it. A pick farther off than a five-hundredth of its body's size (at least 0.001 mm) is also named in \`warning\`. Left out by every other feature. |  |
| ` sides ` | ` array ` of ([` BoundarySide `](#output-json-schema-type-boundaryside)) | No | A boundary surface's sides with g1 or g2, \`u\` before \`v\`: how the surface meets the faces beside each. Left out by every other feature, and where no side has either. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` broken `

- ` Array item ` — [` BrokenFeature `](#output-json-schema-type-brokenfeature)

### Structure: ` changed_bodies `

- ` Array item ` — ` string `

### Structure: ` created_bodies `

- ` Array item ` — ` string `

### Structure: ` notice `

- ` anyOf 1 ` — [` FeatureNotice `](#output-json-schema-type-featurenotice)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` picks `

- ` Array item ` — [` PickedEdge `](#output-json-schema-type-pickededge)

### Structure: ` removed_bodies `

- ` Array item ` — ` string `

### Structure: ` sides `

- ` Array item ` — [` BoundarySide `](#output-json-schema-type-boundaryside)

### Referenced types

#### Output JSON Schema type BoundarySide

` object `

How one side of a boundary surface meets the faces beside it, measured on the surface as built.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body its edges are on. |  |
| ` continuity ` | ` string ` | Yes | The continuity asked for: g1 or g2. |  |
| ` curve ` | ` string ` | Yes | The curve: \`U1\` is the first of \`u\`, \`V2\` the second of \`v\`. |  |
| ` edges ` | ` array ` of ([` EdgeReport `](#output-json-schema-type-edgereport)) | Yes | Each of the curve's edges, as \`inspect.continuity\` reports a seam at its default stations and tolerances: the largest gap, angle and curvature difference, each with its place in the world. Of an edge that runs on past the surface's corners, the part between them. \`edge\` is the edge's index in \`body\`, or with \`operation: join\` in the joined body, where one edge can be several seams. |  |
| ` skipped ` | ` integer ` | Yes | Edges left out of the measurement. | minimum: ` 0 `; format: ` "uint" ` |
| ` unmeasured ` | ` integer ` | Yes | Edges that could not be measured. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BrokenFeature

` object `

A feature a move broke, which worked before.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails now. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type EdgeReport

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curvature_change_jump_per_mm2 ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` curvature_change_rate_jump_per_mm3 ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` curvature_jump_per_mm ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` edge ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` gap_mm ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` length_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` normal_angle_deg ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` order ` | ` string \| null ` | Yes | The highest continuity order met along the whole edge (\`g0\`…\`g4\`), null where the faces do not meet. |  |
| ` samples ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` verdict ` | [` Verdict `](#output-json-schema-type-verdict) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`along\_line\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
| ` message ` | ` string ` | Yes | The text to show. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Metric

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` edge_fraction ` | ` number ` | Yes |  | format: ` "double" ` |
| ` value ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type NoticeAction

` object `

A command a notice offers to run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string ` | Yes | The command's id. |  |
| ` label ` | ` string ` | Yes | The action's label. |  |
| ` params ` | ` not specified ` | Yes | Its parameters. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PickedEdge

` object `

Where one edge pick of a fillet or chamfer landed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body the edge is on. |  |
| ` distance ` | ` number \| null ` | Yes | The distance from the pick to the edge, in mm; \`null\` where none is measured (a seam). | format: ` "double" ` |
| ` edge ` | ` string ` | Yes | The edge's name (as \`model.faces\` names its faces); empty when it has none. |  |
| ` index ` | ` integer ` | Yes | The edge's index in its body's edge order (as \`body\_topology\` lists them). | minimum: ` 0 `; format: ` "uint" ` |
| ` pick ` | ` array ` of (` number `) | Yes | The point picked. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Verdict

` string `

enum: ` ["smooth", "curvature_jump", "sharp", "gap"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BoundarySide": {
      "description": "How one side of a boundary surface meets the faces beside it, measured on the surface as built.",
      "properties": {
        "body": {
          "description": "The body its edges are on.",
          "type": "string"
        },
        "continuity": {
          "description": "The continuity asked for: g1 or g2.",
          "type": "string"
        },
        "curve": {
          "description": "The curve: `U1` is the first of `u`, `V2` the second of `v`.",
          "type": "string"
        },
        "edges": {
          "description": "Each of the curve's edges, as `inspect.continuity` reports a seam at its default stations\nand tolerances: the largest gap, angle and curvature difference, each with its place in the\nworld. Of an edge that runs on past the surface's corners, the part between them. `edge` is\nthe edge's index in `body`, or with `operation: join` in the joined body, where one edge can\nbe several seams.",
          "items": {
            "$ref": "#/$defs/EdgeReport"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "skipped": {
          "description": "Edges left out of the measurement.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "unmeasured": {
          "description": "Edges that could not be measured.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "curve",
        "body",
        "continuity",
        "edges",
        "skipped",
        "unmeasured"
      ],
      "type": "object"
    },
    "BrokenFeature": {
      "description": "A feature a move broke, which worked before.",
      "properties": {
        "error": {
          "description": "Why it fails now.",
          "type": "string"
        },
        "feature": {
          "description": "The feature's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "feature",
        "error"
      ],
      "type": "object"
    },
    "EdgeReport": {
      "properties": {
        "curvature_change_jump_per_mm2": {
          "$ref": "#/$defs/Metric"
        },
        "curvature_change_rate_jump_per_mm3": {
          "$ref": "#/$defs/Metric"
        },
        "curvature_jump_per_mm": {
          "$ref": "#/$defs/Metric"
        },
        "edge": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap_mm": {
          "$ref": "#/$defs/Metric"
        },
        "length_mm": {
          "format": "double",
          "type": "number"
        },
        "normal_angle_deg": {
          "$ref": "#/$defs/Metric"
        },
        "order": {
          "description": "The highest continuity order met along the whole edge (`g0`…`g4`), null where the faces do\nnot meet.",
          "type": [
            "string",
            "null"
          ]
        },
        "samples": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "verdict": {
          "$ref": "#/$defs/Verdict"
        }
      },
      "required": [
        "edge",
        "length_mm",
        "samples",
        "gap_mm",
        "normal_angle_deg",
        "curvature_jump_per_mm",
        "curvature_change_jump_per_mm2",
        "curvature_change_rate_jump_per_mm3",
        "order",
        "verdict"
      ],
      "type": "object"
    },
    "FeatureNotice": {
      "description": "Something a feature's result tells the user without stopping them, with an action to take.",
      "properties": {
        "action": {
          "$ref": "#/$defs/NoticeAction",
          "description": "The command that changes the feature as the notice offers."
        },
        "contact": {
          "description": "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "message": {
          "description": "The text to show.",
          "type": "string"
        }
      },
      "required": [
        "message",
        "contact",
        "action"
      ],
      "type": "object"
    },
    "Metric": {
      "properties": {
        "at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "edge_fraction": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "value": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "value",
        "at",
        "edge_fraction"
      ],
      "type": "object"
    },
    "NoticeAction": {
      "description": "A command a notice offers to run.",
      "properties": {
        "command": {
          "description": "The command's id.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "label": {
          "description": "The action's label.",
          "type": "string"
        },
        "params": {
          "description": "Its parameters."
        }
      },
      "required": [
        "label",
        "command",
        "params"
      ],
      "type": "object"
    },
    "PickedEdge": {
      "description": "Where one edge pick of a fillet or chamfer landed.",
      "properties": {
        "body": {
          "description": "The body the edge is on.",
          "type": "string"
        },
        "distance": {
          "description": "The distance from the pick to the edge, in mm; `null` where none is measured (a seam).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "edge": {
          "description": "The edge's name (as `model.faces` names its faces); empty when it has none.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "The edge's index in its body's edge order (as `body_topology` lists them).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "pick": {
          "description": "The point picked.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "pick",
        "body",
        "edge",
        "index",
        "distance"
      ],
      "type": "object"
    },
    "Verdict": {
      "enum": [
        "smooth",
        "curvature_jump",
        "sharp",
        "gap"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What a feature command returns.",
  "properties": {
    "bodies": {
      "description": "Every body after the feature.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "broken": {
      "description": "A fillet or chamfer made with `after` and `allow_errors: true`: the later features it\nbroke; empty when it broke none. Left out otherwise.",
      "items": {
        "$ref": "#/$defs/BrokenFeature"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "changed_bodies": {
      "description": "Bodies that were there before and now have other geometry.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "component": {
      "description": "The component a feature made with `operation: new_component`. Left out otherwise.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "created_bodies": {
      "description": "The bodies the feature made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "error": {
      "description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "feature": {
      "description": "The new feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "ms": {
      "description": "How long the feature took to evaluate, in milliseconds; `null` when that is not known (its\nresult was taken from a design file that keeps no times, and not evaluated since).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "name": {
      "description": "The new feature's name.",
      "type": "string"
    },
    "note": {
      "description": "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302).",
      "type": [
        "string",
        "null"
      ]
    },
    "notice": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureNotice"
        },
        {
          "type": "null"
        }
      ],
      "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "picks": {
      "description": "A new fillet's or chamfer's edge picks, in the order given: the edge each one took and\nhow far the pick was from it. A pick farther off than a five-hundredth of its body's size\n(at least 0.001 mm) is also named in `warning`. Left out by every other feature.",
      "items": {
        "$ref": "#/$defs/PickedEdge"
      },
      "type": "array"
    },
    "removed_bodies": {
      "description": "Bodies that are gone.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sides": {
      "description": "A boundary surface's sides with g1 or g2, `u` before `v`: how the surface meets the faces\nbeside each. Left out by every other feature, and where no side has either.",
      "items": {
        "$ref": "#/$defs/BoundarySide"
      },
      "type": "array"
    },
    "warning": {
      "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "name",
    "bodies",
    "created_bodies",
    "changed_bodies",
    "removed_bodies",
    "warning",
    "ms"
  ],
  "title": "FeatureResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
size: expr (a cell's inscribed diameter; not with shape sketch); web: expr (the wall between cells); depth: expr (or through_all: true); shape?: hexagon|square|triangle|circle|polygon|voronoi|sketch (default hexagon; voronoi: irregular convex cells round the hexagonal grid's centres, each moved by a pseudo-random offset; sketch repeats the one closed profile of the sketch cell_sketch, on a lattice: it needs cell_sketch, pitch_x and pitch_y, ignores size, sides and dot_grid, and clip defaults to whole, snap is refused); cell_sketch?: id|name (shape sketch: the sketch holding the cell, exactly one closed profile without holes); pitch_x?, pitch_y?: expr (shape sketch: the distance between cell origins along a row, and between rows, at least 0.001 mm; a cell that overlaps a neighbour or comes nearer than web is refused); stagger?: expr (shape sketch: how far each row shifts along the row as a fraction of pitch_x, 0 to 1, default 0; 0.5 gives hexagonal and brick layouts); cell_angle?: expr (shape sketch: the cell's turn about its own origin, apart from angle, which turns the whole grid; default 0); flip?: bool (shape sketch: mirror every other cell, those with row plus column odd, in the vertical axis through its origin; default false); cell_origin?: [x,y] (shape sketch: the cell's origin in the cell sketch's own coordinates, the point at each lattice point; default the profile's centroid, anchor is where cell (0,0)'s origin sits); sides?: expr (polygon cells, 3 to 64; default 8); dot_grid?: hexagonal|square (where circle and polygon cells sit; default hexagonal); angle?: expr (the grid's rotation about the anchor; angle 45 deg with square cells gives a diamond layout); anchor?: [x,y,z] (a cell's centre, projected onto the sketch plane; default the sketch origin: grids with the same anchor, angle, size and web line up); clip?: whole|snap|free (cells the field's edge crosses: only whole cells; cells cut along the grid's own lines; cells trimmed to the edge as drawn; default snap, whole with shape sketch; with shape voronoi, snap fills the field: the cells are trimmed a web inside the edge, so the rim is as wide as the walls between cells); keepout_clip?: whole|snap|free (the same for the edges of loops inside the field, the keep-outs; default: the value of clip, so one mode serves every loop; a cell that meets both kinds is dropped if either is whole, else trimmed if either is free); snap_inset?: expr (with clip snap, a whole number of lattice lines each straight field edge moves in after it snaps, so the edge cells are whole and the rim thicker by whole grid rows; default 0; keep-outs are not moved; refused with shape voronoi, which has no lattice lines); seed?: expr (voronoi cells: a whole number picking the pattern; default 0); irregularity?: expr (voronoi cells: how far the centres move, 0 to 1; default 0.7); corner_radius?: expr (voronoi cells: rounds each corner; default 0, sharp; seed, irregularity and corner_radius are refused with any other shape); margin?: expr (with clip whole, the least clearance from a cell to every edge of the field and its keep-outs, measured exactly; default 0, a cell may touch an edge); direction?: positive|negative|symmetric (default positive); sketch?: id|name (default: active or last sketch; its closed profiles hold the field: a loop inside another is a keep-out); profiles?: as solid.extrude; targets?: [body]; mode?: cut|raised (default cut; raised adds the cells as material standing `depth` from the sketch plane in `direction`, joined to the targets, or a new body if there is none; not with through_all; the sketch plane is where they stand, so the sketch on the face they rise from and direction away from the body). Cuts or raises at most 1000 cells in one operation; not for sheet metal (use sheet.perforate). The faces cut have no stable names yet; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "perforate",
  "id": "solid.cell_grid",
  "label": "Cell Grid",
  "panel": "",
  "params": "size: expr (a cell's inscribed diameter; not with shape sketch); web: expr (the wall between cells); depth: expr (or through_all: true); shape?: hexagon|square|triangle|circle|polygon|voronoi|sketch (default hexagon; voronoi: irregular convex cells round the hexagonal grid's centres, each moved by a pseudo-random offset; sketch repeats the one closed profile of the sketch cell_sketch, on a lattice: it needs cell_sketch, pitch_x and pitch_y, ignores size, sides and dot_grid, and clip defaults to whole, snap is refused); cell_sketch?: id|name (shape sketch: the sketch holding the cell, exactly one closed profile without holes); pitch_x?, pitch_y?: expr (shape sketch: the distance between cell origins along a row, and between rows, at least 0.001 mm; a cell that overlaps a neighbour or comes nearer than web is refused); stagger?: expr (shape sketch: how far each row shifts along the row as a fraction of pitch_x, 0 to 1, default 0; 0.5 gives hexagonal and brick layouts); cell_angle?: expr (shape sketch: the cell's turn about its own origin, apart from angle, which turns the whole grid; default 0); flip?: bool (shape sketch: mirror every other cell, those with row plus column odd, in the vertical axis through its origin; default false); cell_origin?: [x,y] (shape sketch: the cell's origin in the cell sketch's own coordinates, the point at each lattice point; default the profile's centroid, anchor is where cell (0,0)'s origin sits); sides?: expr (polygon cells, 3 to 64; default 8); dot_grid?: hexagonal|square (where circle and polygon cells sit; default hexagonal); angle?: expr (the grid's rotation about the anchor; angle 45 deg with square cells gives a diamond layout); anchor?: [x,y,z] (a cell's centre, projected onto the sketch plane; default the sketch origin: grids with the same anchor, angle, size and web line up); clip?: whole|snap|free (cells the field's edge crosses: only whole cells; cells cut along the grid's own lines; cells trimmed to the edge as drawn; default snap, whole with shape sketch; with shape voronoi, snap fills the field: the cells are trimmed a web inside the edge, so the rim is as wide as the walls between cells); keepout_clip?: whole|snap|free (the same for the edges of loops inside the field, the keep-outs; default: the value of clip, so one mode serves every loop; a cell that meets both kinds is dropped if either is whole, else trimmed if either is free); snap_inset?: expr (with clip snap, a whole number of lattice lines each straight field edge moves in after it snaps, so the edge cells are whole and the rim thicker by whole grid rows; default 0; keep-outs are not moved; refused with shape voronoi, which has no lattice lines); seed?: expr (voronoi cells: a whole number picking the pattern; default 0); irregularity?: expr (voronoi cells: how far the centres move, 0 to 1; default 0.7); corner_radius?: expr (voronoi cells: rounds each corner; default 0, sharp; seed, irregularity and corner_radius are refused with any other shape); margin?: expr (with clip whole, the least clearance from a cell to every edge of the field and its keep-outs, measured exactly; default 0, a cell may touch an edge); direction?: positive|negative|symmetric (default positive); sketch?: id|name (default: active or last sketch; its closed profiles hold the field: a loop inside another is a keep-out); profiles?: as solid.extrude; targets?: [body]; mode?: cut|raised (default cut; raised adds the cells as material standing `depth` from the sketch plane in `direction`, joined to the targets, or a new body if there is none; not with through_all; the sketch plane is where they stand, so the sketch on the face they rise from and direction away from the body). Cuts or raises at most 1000 cells in one operation; not for sheet metal (use sheet.perforate). The faces cut have no stable names yet; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Cell Grid",
      "tab": "Model"
    }
  ],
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | input: modified, output: modified |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | metadata changed | input: modified |
| 0.53.0 | unchanged | input: modified |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | metadata changed | input: modified |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
