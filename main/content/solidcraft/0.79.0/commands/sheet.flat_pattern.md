{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sheet",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sheet.flat_pattern",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sheet.flat_pattern.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sheet.flat_pattern.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sheet.flat_pattern.json)

## Input JSON Schema

Read a sheet's flat pattern: its size, outline, cut-outs, pockets, bends and perforations, in flat coordinates (mm, in the sheet's flat: the plane its surface is laid out in, where the feature that made the sheet put it, its sketch's plane or the converted face's). Refused while a feature that is not sheet metal (a fillet, a join) has changed the body.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string \| null ` | No | The sheet metal body. Default: the last sheet. | default: ` null ` |
| ` summary ` | ` boolean ` | No | Return compact outlines and cut-outs instead of duplicate point lists. Default: false. | default: ` false ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read a sheet's flat pattern: its size, outline, cut-outs, pockets, bends and perforations, in\nflat coordinates (mm, in the sheet's flat: the plane its surface is laid out in, where the\nfeature that made the sheet put it, its sketch's plane or the converted face's). Refused while\na feature that is not sheet metal (a fillet, a join) has changed the body.",
  "properties": {
    "body": {
      "default": null,
      "description": "The sheet metal body. Default: the last sheet.",
      "type": [
        "string",
        "null"
      ]
    },
    "summary": {
      "default": false,
      "description": "Return compact outlines and cut-outs instead of duplicate point lists. Default: false.",
      "type": "boolean"
    }
  },
  "title": "FlatPatternParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sheet.flat\_pattern\` returns: the sheet's flat pattern in flat coordinates (mm, in the sheet's flat: the plane its surface is laid out in, where the feature that made the sheet put it, its sketch's plane or the converted face's). The \`json\` form of \`sheet.export\_bend\_table\` is this as text.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bend_zones ` | ` array ` of (` array \| null `) | Yes | One box per original bend in order, \`\[min x, max x, min y, max y\]\` in mm, or \`null\` if the whole zone was cut away. |  |
| ` bends ` | ` array ` of ([` FlatBend `](#output-json-schema-type-flatbend)) | Yes |  |  |
| ` blank_angle_deg ` | ` number ` | Yes | The counter-clockwise turn in degrees \`\[0, 360)\`, kept to 0.01°, that brings the blank's length horizontal. | format: ` "double" ` |
| ` blank_axes ` | [` BlankAxes `](#output-json-schema-type-blankaxes) | Yes | How the blank's own axes were chosen: \`"bends"\` when aligned to bend lines, or \`"min\_area"\` when taken from the minimum-area enclosing rectangle around the outline. |  |
| ` blank_size_mm ` | ` array ` of (` number `) | Yes | The blank's own length and width along its own axes (\`\[length, width\]\`, \`length \>= width\`), in mm. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` body ` | ` string ` | Yes | The sheet metal body. |  |
| ` cutout_shapes ` | ` array ` of ([` FlatShape `](#output-json-schema-type-flatshape)) | Yes | The same cut-outs exactly, in the same order. |  |
| ` flat_size_mm ` | ` array ` of (` number `) | Yes | The flat pattern's width and height (its bounding box) and its thickness, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` k_factor ` | ` number ` | Yes | The K-factor its bends unfold with. | format: ` "double" ` |
| ` perforations ` | ` array ` of ([` FlatPerforation `](#output-json-schema-type-flatperforation)) | Yes |  |  |
| ` pockets ` | ` array ` of ([` FlatPocket `](#output-json-schema-type-flatpocket)) | Yes |  |  |
| ` roll_lines ` | ` array ` of ([` FlatRollLine `](#output-json-schema-type-flatrollline)) | Yes | The lines across each roll: where it starts, where it ends and its middle. |  |
| ` roll_table ` | ` array ` of ([` FlatRoll `](#output-json-schema-type-flatroll)) | Yes | Each roll's row. |  |
| ` rolls ` | ` integer ` | Yes | How many of the sheet's panels are rolls. | minimum: ` 0 `; format: ` "uint" ` |
| ` rule ` | ` string ` | Yes | Its sheet metal rule, by name. |  |
| ` thickness ` | ` number ` | Yes | The sheet's thickness, in mm. | format: ` "double" ` |
| ` unfolded ` | ` boolean ` | Yes | Whether the sheet is unfolded now. |  |
| ` beads ` | ` array ` of ([` FlatBead `](#output-json-schema-type-flatbead)) | No | Left out when there are none. |  |
| ` bores ` | ` array ` of ([` FlatBore `](#output-json-schema-type-flatbore)) | No | Left out when there are none. |  |
| ` cutouts ` | ` array \| null ` | No | The cut-outs through the sheet, as points within 0.001 mm (omitted in a summary). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` hardware ` | ` array ` of ([` FlatHardware `](#output-json-schema-type-flathardware)) | No | The mounting holes of press-in hardware the flat has, in the order they were cut. Left out when none. |  |
| ` outline ` | ` array \| null ` | No | The outer contours, one per piece, as points within 0.001 mm (omitted in a summary). |  |
| ` outline_shapes ` | ` array \| null ` | No | The compact outer contours, one per piece, in a summary. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` slits ` | ` array ` of (` array ` of (` array ` of (` number `))) | No | The cuts with no width, each from its start to its end: a tear relief's, where the stretches of a split edge part, and along the sides of a flange that fills its hole's edge. They aren't in the outline. Left out when there are none. |  |


### Structure: ` beads `

- ` Array item ` — [` FlatBead `](#output-json-schema-type-flatbead)

### Structure: ` bend_zones `

- ` Array item ` — ` array \| null `: minItems: ` 4 `; maxItems: ` 4 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` bends `

- ` Array item ` — [` FlatBend `](#output-json-schema-type-flatbend)

### Structure: ` blank_size_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` bores `

- ` Array item ` — [` FlatBore `](#output-json-schema-type-flatbore)

### Structure: ` cutout_shapes `

- ` Array item ` — [` FlatShape `](#output-json-schema-type-flatshape)

### Structure: ` cutouts `

- ` Array item ` — ` array ` of (` array ` of (` number `))
    - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` flat_size_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` hardware `

- ` Array item ` — [` FlatHardware `](#output-json-schema-type-flathardware)

### Structure: ` outline `

- ` Array item ` — ` array ` of (` array ` of (` number `))
    - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` outline_shapes `

- ` Array item ` — [` FlatShape `](#output-json-schema-type-flatshape)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` perforations `

- ` Array item ` — [` FlatPerforation `](#output-json-schema-type-flatperforation)

### Structure: ` pockets `

- ` Array item ` — [` FlatPocket `](#output-json-schema-type-flatpocket)

### Structure: ` roll_lines `

- ` Array item ` — [` FlatRollLine `](#output-json-schema-type-flatrollline)

### Structure: ` roll_table `

- ` Array item ` — [` FlatRoll `](#output-json-schema-type-flatroll)

### Structure: ` slits `

- ` Array item ` — ` array ` of (` array ` of (` number `)): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Output JSON Schema type BendDirection

` string `

Which way a bend folds: up toward the flat's top face (+z), down toward its bottom. enum: ` ["up", "down"] `


#### Output JSON Schema type BlankAxes

` "bends" ` \| ` "min_area" `

How a flat pattern's own blank axes were chosen (\`sheet.flat\_pattern\`).

- ` oneOf 1 ` — ` "bends" `: Aligned to the flat's bend lines.
- ` oneOf 2 ` — ` "min_area" `: Minimum-area enclosing rectangle around the flat's outer contours (used when there are no bend lines).

#### Output JSON Schema type FlatBead

` object `

A formed bead (\`sheet.bead\`): pressed after cutting, not in the outline (the blank is flat).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_deg ` | ` number ` | Yes |  | format: ` "double" ` |
| ` base_radius ` | ` number ` | Yes | The inner radii of its bends at the base and at the crown, and each end ramp's length, in mm. | format: ` "double" ` |
| ` crown_length ` | ` number ` | Yes |  | format: ` "double" ` |
| ` crown_radius ` | ` number ` | Yes |  | format: ` "double" ` |
| ` crown_width ` | ` number ` | Yes | Its crown's width and length between the virtual sharps, in mm. | format: ` "double" ` |
| ` curve ` | ` string ` | Yes |  |  |
| ` depth ` | ` number ` | Yes | Its depth and width on the side it stands out of, in mm, and its flanks' angle to the face, in degrees. | format: ` "double" ` |
| ` direction ` | [` FlatBeadDirection `](#output-json-schema-type-flatbeaddirection) | Yes |  |  |
| ` end ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` end_length ` | ` number ` | Yes |  | format: ` "double" ` |
| ` feature ` | ` integer ` | Yes | The \`sheet.bead\` feature's id, and the sketch curve its centreline is. | minimum: ` 0 `; format: ` "uint64" ` |
| ` footprint ` | ` array ` of (` array ` of (` number `)) | Yes |  | minItems: ` 4 `; maxItems: ` 4 ` |
| ` start ` | ` array ` of (` number `) | Yes | Its centreline's ends, where the end ramps meet the face, and its footprint's four corners. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` width ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FlatBeadDirection

` string `

Which side a formed bead stands out of: up out of the sheet's surface, the side the flat is drawn from, or down out of the other. enum: ` ["up", "down"] `


#### Output JSON Schema type FlatBend

` object `

A bend of the flat pattern.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` allowance ` | ` number ` | Yes | The bend allowance (the bend zone's width in the flat), in mm. | format: ` "double" ` |
| ` angle_deg ` | ` number ` | Yes | The bend angle, in degrees. | format: ` "double" ` |
| ` bend ` | ` integer ` | Yes | The bend's number, from 1. The stretches that cut-outs leave of one bend each have a row, with the same number. | minimum: ` 0 `; format: ` "uint" ` |
| ` direction ` | [` BendDirection `](#output-json-schema-type-benddirection) | Yes |  |  |
| ` end ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` included_angle_deg ` | ` number ` | Yes | The angle left between the bend's sides, in degrees: 180 less \`angle\_deg\`. | format: ` "double" ` |
| ` length ` | ` number ` | Yes | The length of this stretch of the bend's centre line, in mm. | format: ` "double" ` |
| ` radius ` | ` number ` | Yes | The inner bend radius, in mm. | format: ` "double" ` |
| ` start ` | ` array ` of (` number `) | Yes | The bend's centre line, from \`start\` to \`end\`. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FlatBore

` object `

A hole drilled along a panel into its rim, drilled after cutting and not in the outline.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` array ` of (` number `) | Yes | Its direction, a unit vector. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` diameter ` | ` number ` | Yes | Its diameter and length, in mm. | format: ` "double" ` |
| ` length ` | ` number ` | Yes |  | format: ` "double" ` |
| ` panel ` | ` integer ` | Yes | The panel it is drilled into, by number from 0. | minimum: ` 0 `; format: ` "uint" ` |
| ` start ` | ` array ` of (` number `) | Yes | Where it starts, in flat coordinates with z up from the bottom face, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FlatCircle

` object `

A circle's centre and radius, in mm.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` radius ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FlatHardware

` object `

The mounting hole of press-in hardware (a nut, stud or standoff) in the flat pattern (\`sheet.hardware\`, #17752).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` copy ` | ` integer ` | Yes | Which of the feature's holes it is, from 0, as cut: a later cut that removes another of them doesn't change it (\`drawing.hardware\_callout.add\` names a hole by it). | minimum: ` 0 `; format: ` "uint32" ` |
| ` feature ` | ` integer ` | Yes | The hole feature's id (a pattern's or mirror's, for a copy). | minimum: ` 0 `; format: ` "uint64" ` |
| ` hole_diameter ` | ` number ` | Yes | The hole's diameter, in mm. | format: ` "double" ` |
| ` kind ` | [` HardwareKindParam `](#output-json-schema-type-hardwarekindparam) | Yes | The kind of hardware. |  |
| ` length ` | ` number \| null ` | Yes | A stud's or standoff's length, in mm; null for a nut. | format: ` "double" ` |
| ` part ` | ` string ` | Yes | The part id a component or a drawing can name it by (\`nut.m3\`). |  |
| ` position ` | ` array ` of (` number `) | Yes | The hole's centre in the flat pattern, in mm. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` thread ` | ` string ` | Yes | The thread (\`M3\`). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FlatPerforation

` object `

A perforation field: round holes in the flat pattern, not cut into the solid.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes | How many holes the field has. | minimum: ` 0 `; format: ` "uint" ` |
| ` diameter ` | ` number ` | Yes | The holes' diameter, the distance between their centres and how far they stay clear of edges, cut-outs and bends, in mm. | format: ` "double" ` |
| ` feature ` | ` integer ` | Yes | The \`sheet.perforate\` feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` margin ` | ` number ` | Yes |  | format: ` "double" ` |
| ` open_area_mm2 ` | ` number ` | Yes | The holes' area together, in mm². | format: ` "double" ` |
| ` pattern ` | [` FlatPerforationPattern `](#output-json-schema-type-flatperforationpattern) | Yes |  |  |
| ` pitch ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FlatPerforationPattern

` string ` \| ` "staggered" `

How a perforation field lays out its holes.

- ` oneOf 1 ` — ` string `: enum: ` ["square"] `
- ` oneOf 2 ` — ` "staggered" `: Rows offset for a 60° pattern.

#### Output JSON Schema type FlatPocket

` object `

A pocket: material machined to a depth, not through the sheet.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cutout_shapes ` | ` array ` of ([` FlatShape `](#output-json-schema-type-flatshape)) | Yes | The same islands exactly, in the same order. |  |
| ` depth_mm ` | ` number ` | Yes | \`z1\_mm\` less \`z0\_mm\`. | format: ` "double" ` |
| ` outline_shape ` | [` FlatShape `](#output-json-schema-type-flatshape) | Yes | The same contour exactly; in a summary, compactly. |  |
| ` side ` | [` PocketSide `](#output-json-schema-type-pocketside) | Yes |  |  |
| ` z0_mm ` | ` number ` | Yes | The pocket's bottom and top, measured from the flat's bottom face, in mm. | format: ` "double" ` |
| ` z1_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` cutouts ` | ` array \| null ` | No | Islands inside it that keep their material, as points within 0.001 mm (omitted in a summary). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` outline ` | ` array \| null ` | No | Its outer contour, as points within 0.001 mm (omitted in a summary). |  |


#### Output JSON Schema type FlatRoll

` object `

A roll of the flat (a rolled panel: part of a cylinder or a cone), as a bend has its row.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_deg ` | ` number ` | Yes | How far it turns, in degrees. | format: ` "double" ` |
| ` length ` | ` number ` | Yes | Its length along its rulings, and how wide it lies in the flat, in mm. | format: ` "double" ` |
| ` panel ` | ` integer ` | Yes | Its panel, by number from 0. | minimum: ` 0 `; format: ` "uint" ` |
| ` radius ` | ` number \| null ` | Yes | The inside radius, in mm; \`null\` for a cone, whose radius runs along it. | format: ` "double" ` |
| ` roll ` | ` integer ` | Yes | The roll's number, from 1. | minimum: ` 0 `; format: ` "uint" ` |
| ` width ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FlatRollEdge

` "start" ` \| ` "end" ` \| ` "middle" `

Which of a roll's lines a \[\`FlatRollLine\`\] is.

- ` oneOf 1 ` — ` "start" `: Where the roll starts.
- ` oneOf 2 ` — ` "end" `: Where it ends.
- ` oneOf 3 ` — ` "middle" `: Its middle.

#### Output JSON Schema type FlatRollLine

` object `

A line across a roll in the flat, along its rulings, as a bend has its centre line.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` end ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` line ` | [` FlatRollEdge `](#output-json-schema-type-flatrolledge) | Yes |  |  |
| ` panel ` | ` integer ` | Yes | The roll's panel, by number from 0. | minimum: ` 0 `; format: ` "uint" ` |
| ` start ` | ` array ` of (` number `) | Yes | The line, from \`start\` to \`end\`. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FlatSegment

` object ` \| ` object ` \| ` object `

One curve of a cut-out's exact shape.

- ` oneOf 1 ` — ` object `: A straight line from its first point to its second.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` line ` — ` array ` of (` array ` of (` number `)) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `: format: ` "double" `
- ` oneOf 2 ` — ` object `: A circular arc.
    - ` arc ` — ` object ` (required in this object)
        - ` center ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `: format: ` "double" `
        - ` radius ` — ` number ` (required in this object): format: ` "double" `
        - ` start_deg ` — ` number ` (required in this object): Where the arc starts, in degrees counterclockwise from +X. format: ` "double" `
        - ` sweep_deg ` — ` number ` (required in this object): How far it turns, in degrees: positive counterclockwise. format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 3 ` — ` object `: Any other curve (an ellipse, a spline), as points within 0.001 mm of it.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` polyline ` — ` array ` of (` array ` of (` number `)) (required in this object)
        - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `: format: ` "double" `

#### Output JSON Schema type FlatShape

` object ` \| ` object `

A cut-out's exact shape: a whole circle, or its curves in order.

- ` anyOf 1 ` — ` object `
    - ` circle ` — [` FlatCircle `](#output-json-schema-type-flatcircle) (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` anyOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` segments ` — ` array ` of ([` FlatSegment `](#output-json-schema-type-flatsegment)) (required in this object)
        - ` Array item ` — [` FlatSegment `](#output-json-schema-type-flatsegment)

#### Output JSON Schema type HardwareKindParam

` "nut" ` \| ` "flush_nut" ` \| ` "stud" ` \| ` "standoff" `

What press-in hardware a mounting hole is for (\`sheet.hardware\`'s \`kind\`).

- ` oneOf 1 ` — ` "nut" `: A self-clinching nut.
- ` oneOf 2 ` — ` "flush_nut" `: A self-clinching nut that ends flush with the sheet on its far side.
- ` oneOf 3 ` — ` "stud" `: A self-clinching stud; needs \`length\`.
- ` oneOf 4 ` — ` "standoff" `: A self-clinching standoff; needs \`length\`.

#### Output JSON Schema type PocketSide

` "bottom" ` \| ` "top" ` \| ` "internal" `

Which side of the sheet a pocket is machined from.

- ` oneOf 1 ` — ` "bottom" `: From the flat's bottom face.
- ` oneOf 2 ` — ` "top" `: From its top face.
- ` oneOf 3 ` — ` "internal" `: Inside the sheet, open to neither face.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "BendDirection": {
      "description": "Which way a bend folds: up toward the flat's top face (+z), down toward its bottom.",
      "enum": [
        "up",
        "down"
      ],
      "type": "string"
    },
    "BlankAxes": {
      "description": "How a flat pattern's own blank axes were chosen (`sheet.flat_pattern`).",
      "oneOf": [
        {
          "const": "bends",
          "description": "Aligned to the flat's bend lines.",
          "type": "string"
        },
        {
          "const": "min_area",
          "description": "Minimum-area enclosing rectangle around the flat's outer contours (used when there are no\nbend lines).",
          "type": "string"
        }
      ]
    },
    "FlatBead": {
      "description": "A formed bead (`sheet.bead`): pressed after cutting, not in the outline (the blank is flat).",
      "properties": {
        "angle_deg": {
          "format": "double",
          "type": "number"
        },
        "base_radius": {
          "description": "The inner radii of its bends at the base and at the crown, and each end ramp's length, in\nmm.",
          "format": "double",
          "type": "number"
        },
        "crown_length": {
          "format": "double",
          "type": "number"
        },
        "crown_radius": {
          "format": "double",
          "type": "number"
        },
        "crown_width": {
          "description": "Its crown's width and length between the virtual sharps, in mm.",
          "format": "double",
          "type": "number"
        },
        "curve": {
          "type": "string"
        },
        "depth": {
          "description": "Its depth and width on the side it stands out of, in mm, and its flanks' angle to the\nface, in degrees.",
          "format": "double",
          "type": "number"
        },
        "direction": {
          "$ref": "#/$defs/FlatBeadDirection"
        },
        "end": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "end_length": {
          "format": "double",
          "type": "number"
        },
        "feature": {
          "description": "The `sheet.bead` feature's id, and the sketch curve its centreline is.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "footprint": {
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
        "start": {
          "description": "Its centreline's ends, where the end ramps meet the face, and its footprint's four corners.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "width": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "feature",
        "curve",
        "direction",
        "start",
        "end",
        "footprint",
        "depth",
        "width",
        "angle_deg",
        "crown_width",
        "crown_length",
        "base_radius",
        "crown_radius",
        "end_length"
      ],
      "type": "object"
    },
    "FlatBeadDirection": {
      "description": "Which side a formed bead stands out of: up out of the sheet's surface, the side the flat is\ndrawn from, or down out of the other.",
      "enum": [
        "up",
        "down"
      ],
      "type": "string"
    },
    "FlatBend": {
      "description": "A bend of the flat pattern.",
      "properties": {
        "allowance": {
          "description": "The bend allowance (the bend zone's width in the flat), in mm.",
          "format": "double",
          "type": "number"
        },
        "angle_deg": {
          "description": "The bend angle, in degrees.",
          "format": "double",
          "type": "number"
        },
        "bend": {
          "description": "The bend's number, from 1. The stretches that cut-outs leave of one bend each have a row,\nwith the same number.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "direction": {
          "$ref": "#/$defs/BendDirection"
        },
        "end": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "included_angle_deg": {
          "description": "The angle left between the bend's sides, in degrees: 180 less `angle_deg`.",
          "format": "double",
          "type": "number"
        },
        "length": {
          "description": "The length of this stretch of the bend's centre line, in mm.",
          "format": "double",
          "type": "number"
        },
        "radius": {
          "description": "The inner bend radius, in mm.",
          "format": "double",
          "type": "number"
        },
        "start": {
          "description": "The bend's centre line, from `start` to `end`.",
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
        "bend",
        "angle_deg",
        "included_angle_deg",
        "radius",
        "direction",
        "allowance",
        "length",
        "start",
        "end"
      ],
      "type": "object"
    },
    "FlatBore": {
      "description": "A hole drilled along a panel into its rim, drilled after cutting and not in the outline.",
      "properties": {
        "axis": {
          "description": "Its direction, a unit vector.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "diameter": {
          "description": "Its diameter and length, in mm.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "length": {
          "format": "double",
          "type": "number"
        },
        "panel": {
          "description": "The panel it is drilled into, by number from 0.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "start": {
          "description": "Where it starts, in flat coordinates with z up from the bottom face, in mm.",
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
        "panel",
        "start",
        "axis",
        "diameter",
        "length"
      ],
      "type": "object"
    },
    "FlatCircle": {
      "description": "A circle's centre and radius, in mm.",
      "properties": {
        "center": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "radius": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "center",
        "radius"
      ],
      "type": "object"
    },
    "FlatHardware": {
      "description": "The mounting hole of press-in hardware (a nut, stud or standoff) in the flat pattern\n(`sheet.hardware`, #17752).",
      "properties": {
        "copy": {
          "description": "Which of the feature's holes it is, from 0, as cut: a later cut that removes another of them\ndoesn't change it (`drawing.hardware_callout.add` names a hole by it).",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "feature": {
          "description": "The hole feature's id (a pattern's or mirror's, for a copy).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hole_diameter": {
          "description": "The hole's diameter, in mm.",
          "format": "double",
          "type": "number"
        },
        "kind": {
          "$ref": "#/$defs/HardwareKindParam",
          "description": "The kind of hardware."
        },
        "length": {
          "description": "A stud's or standoff's length, in mm; null for a nut.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "part": {
          "description": "The part id a component or a drawing can name it by (`nut.m3`).",
          "type": "string"
        },
        "position": {
          "description": "The hole's centre in the flat pattern, in mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "thread": {
          "description": "The thread (`M3`).",
          "type": "string"
        }
      },
      "required": [
        "feature",
        "copy",
        "kind",
        "thread",
        "length",
        "part",
        "position",
        "hole_diameter"
      ],
      "type": "object"
    },
    "FlatPerforation": {
      "description": "A perforation field: round holes in the flat pattern, not cut into the solid.",
      "properties": {
        "count": {
          "description": "How many holes the field has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "diameter": {
          "description": "The holes' diameter, the distance between their centres and how far they stay clear of\nedges, cut-outs and bends, in mm.",
          "format": "double",
          "type": "number"
        },
        "feature": {
          "description": "The `sheet.perforate` feature's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "margin": {
          "format": "double",
          "type": "number"
        },
        "open_area_mm2": {
          "description": "The holes' area together, in mm².",
          "format": "double",
          "type": "number"
        },
        "pattern": {
          "$ref": "#/$defs/FlatPerforationPattern"
        },
        "pitch": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "feature",
        "diameter",
        "pitch",
        "margin",
        "pattern",
        "count",
        "open_area_mm2"
      ],
      "type": "object"
    },
    "FlatPerforationPattern": {
      "description": "How a perforation field lays out its holes.",
      "oneOf": [
        {
          "enum": [
            "square"
          ],
          "type": "string"
        },
        {
          "const": "staggered",
          "description": "Rows offset for a 60° pattern.",
          "type": "string"
        }
      ]
    },
    "FlatPocket": {
      "description": "A pocket: material machined to a depth, not through the sheet.",
      "properties": {
        "cutout_shapes": {
          "description": "The same islands exactly, in the same order.",
          "items": {
            "$ref": "#/$defs/FlatShape"
          },
          "type": "array"
        },
        "cutouts": {
          "description": "Islands inside it that keep their material, as points within 0.001 mm (omitted in a summary).",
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
          "type": [
            "array",
            "null"
          ]
        },
        "depth_mm": {
          "description": "`z1_mm` less `z0_mm`.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "outline": {
          "description": "Its outer contour, as points within 0.001 mm (omitted in a summary).",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "outline_shape": {
          "$ref": "#/$defs/FlatShape",
          "description": "The same contour exactly; in a summary, compactly."
        },
        "side": {
          "$ref": "#/$defs/PocketSide"
        },
        "z0_mm": {
          "description": "The pocket's bottom and top, measured from the flat's bottom face, in mm.",
          "format": "double",
          "type": "number"
        },
        "z1_mm": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "outline_shape",
        "cutout_shapes",
        "side",
        "depth_mm",
        "z0_mm",
        "z1_mm"
      ],
      "type": "object"
    },
    "FlatRoll": {
      "description": "A roll of the flat (a rolled panel: part of a cylinder or a cone), as a bend has its row.",
      "properties": {
        "angle_deg": {
          "description": "How far it turns, in degrees.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "length": {
          "description": "Its length along its rulings, and how wide it lies in the flat, in mm.",
          "format": "double",
          "type": "number"
        },
        "panel": {
          "description": "Its panel, by number from 0.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "radius": {
          "description": "The inside radius, in mm; `null` for a cone, whose radius runs along it.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "roll": {
          "description": "The roll's number, from 1.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "width": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "roll",
        "panel",
        "radius",
        "angle_deg",
        "length",
        "width"
      ],
      "type": "object"
    },
    "FlatRollEdge": {
      "description": "Which of a roll's lines a [`FlatRollLine`] is.",
      "oneOf": [
        {
          "const": "start",
          "description": "Where the roll starts.",
          "type": "string"
        },
        {
          "const": "end",
          "description": "Where it ends.",
          "type": "string"
        },
        {
          "const": "middle",
          "description": "Its middle.",
          "type": "string"
        }
      ]
    },
    "FlatRollLine": {
      "description": "A line across a roll in the flat, along its rulings, as a bend has its centre line.",
      "properties": {
        "end": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "line": {
          "$ref": "#/$defs/FlatRollEdge"
        },
        "panel": {
          "description": "The roll's panel, by number from 0.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "start": {
          "description": "The line, from `start` to `end`.",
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
        "panel",
        "line",
        "start",
        "end"
      ],
      "type": "object"
    },
    "FlatSegment": {
      "description": "One curve of a cut-out's exact shape.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "A straight line from its first point to its second.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "line": {
              "items": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            }
          },
          "required": [
            "line"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A circular arc.",
          "properties": {
            "arc": {
              "properties": {
                "center": {
                  "items": {
                    "format": "double",
                    "type": "number"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "radius": {
                  "format": "double",
                  "type": "number"
                },
                "start_deg": {
                  "description": "Where the arc starts, in degrees counterclockwise from +X.",
                  "format": "double",
                  "type": "number"
                },
                "sweep_deg": {
                  "description": "How far it turns, in degrees: positive counterclockwise.",
                  "format": "double",
                  "type": "number"
                }
              },
              "required": [
                "center",
                "radius",
                "start_deg",
                "sweep_deg"
              ],
              "type": "object"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "arc"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Any other curve (an ellipse, a spline), as points within 0.001 mm of it.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "polyline": {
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
            }
          },
          "required": [
            "polyline"
          ],
          "type": "object"
        }
      ]
    },
    "FlatShape": {
      "anyOf": [
        {
          "properties": {
            "circle": {
              "$ref": "#/$defs/FlatCircle"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "circle"
          ],
          "type": "object"
        },
        {
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "segments": {
              "items": {
                "$ref": "#/$defs/FlatSegment"
              },
              "type": "array"
            }
          },
          "required": [
            "segments"
          ],
          "type": "object"
        }
      ],
      "description": "A cut-out's exact shape: a whole circle, or its curves in order."
    },
    "HardwareKindParam": {
      "description": "What press-in hardware a mounting hole is for (`sheet.hardware`'s `kind`).",
      "oneOf": [
        {
          "const": "nut",
          "description": "A self-clinching nut.",
          "type": "string"
        },
        {
          "const": "flush_nut",
          "description": "A self-clinching nut that ends flush with the sheet on its far side.",
          "type": "string"
        },
        {
          "const": "stud",
          "description": "A self-clinching stud; needs `length`.",
          "type": "string"
        },
        {
          "const": "standoff",
          "description": "A self-clinching standoff; needs `length`.",
          "type": "string"
        }
      ]
    },
    "PocketSide": {
      "description": "Which side of the sheet a pocket is machined from.",
      "oneOf": [
        {
          "const": "bottom",
          "description": "From the flat's bottom face.",
          "type": "string"
        },
        {
          "const": "top",
          "description": "From its top face.",
          "type": "string"
        },
        {
          "const": "internal",
          "description": "Inside the sheet, open to neither face.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sheet.flat_pattern` returns: the sheet's flat pattern in flat coordinates (mm, in the\nsheet's flat: the plane its surface is laid out in, where the feature that made the sheet put\nit, its sketch's plane or the converted face's). The `json` form of `sheet.export_bend_table`\nis this as text.",
  "properties": {
    "beads": {
      "description": "Left out when there are none.",
      "items": {
        "$ref": "#/$defs/FlatBead"
      },
      "type": "array"
    },
    "bend_zones": {
      "description": "One box per original bend in order, `[min x, max x, min y, max y]` in mm, or `null` if the whole zone was cut away.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": [
          "array",
          "null"
        ]
      },
      "type": "array"
    },
    "bends": {
      "items": {
        "$ref": "#/$defs/FlatBend"
      },
      "type": "array"
    },
    "blank_angle_deg": {
      "description": "The counter-clockwise turn in degrees `[0, 360)`, kept to 0.01°, that brings the blank's\nlength horizontal.",
      "format": "double",
      "type": "number"
    },
    "blank_axes": {
      "$ref": "#/$defs/BlankAxes",
      "description": "How the blank's own axes were chosen: `\"bends\"` when aligned to bend lines, or `\"min_area\"`\nwhen taken from the minimum-area enclosing rectangle around the outline."
    },
    "blank_size_mm": {
      "description": "The blank's own length and width along its own axes (`[length, width]`, `length >= width`),\nin mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "body": {
      "description": "The sheet metal body.",
      "type": "string"
    },
    "bores": {
      "description": "Left out when there are none.",
      "items": {
        "$ref": "#/$defs/FlatBore"
      },
      "type": "array"
    },
    "cutout_shapes": {
      "description": "The same cut-outs exactly, in the same order.",
      "items": {
        "$ref": "#/$defs/FlatShape"
      },
      "type": "array"
    },
    "cutouts": {
      "description": "The cut-outs through the sheet, as points within 0.001 mm (omitted in a summary).",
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
      "type": [
        "array",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "flat_size_mm": {
      "description": "The flat pattern's width and height (its bounding box) and its thickness, in mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "hardware": {
      "description": "The mounting holes of press-in hardware the flat has, in the order they were cut. Left out\nwhen none.",
      "items": {
        "$ref": "#/$defs/FlatHardware"
      },
      "type": "array"
    },
    "k_factor": {
      "description": "The K-factor its bends unfold with.",
      "format": "double",
      "type": "number"
    },
    "outline": {
      "description": "The outer contours, one per piece, as points within 0.001 mm (omitted in a summary).",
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
      "type": [
        "array",
        "null"
      ]
    },
    "outline_shapes": {
      "description": "The compact outer contours, one per piece, in a summary.",
      "items": {
        "$ref": "#/$defs/FlatShape"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "perforations": {
      "items": {
        "$ref": "#/$defs/FlatPerforation"
      },
      "type": "array"
    },
    "pockets": {
      "items": {
        "$ref": "#/$defs/FlatPocket"
      },
      "type": "array"
    },
    "roll_lines": {
      "description": "The lines across each roll: where it starts, where it ends and its middle.",
      "items": {
        "$ref": "#/$defs/FlatRollLine"
      },
      "type": "array"
    },
    "roll_table": {
      "description": "Each roll's row.",
      "items": {
        "$ref": "#/$defs/FlatRoll"
      },
      "type": "array"
    },
    "rolls": {
      "description": "How many of the sheet's panels are rolls.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "rule": {
      "description": "Its sheet metal rule, by name.",
      "type": "string"
    },
    "slits": {
      "description": "The cuts with no width, each from its start to its end: a tear relief's, where the stretches of a\nsplit edge part, and along the sides of a flange that fills its hole's edge. They aren't in the\noutline. Left out when there are none.",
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
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "thickness": {
      "description": "The sheet's thickness, in mm.",
      "format": "double",
      "type": "number"
    },
    "unfolded": {
      "description": "Whether the sheet is unfolded now.",
      "type": "boolean"
    }
  },
  "required": [
    "body",
    "rule",
    "thickness",
    "k_factor",
    "flat_size_mm",
    "blank_size_mm",
    "blank_angle_deg",
    "blank_axes",
    "cutout_shapes",
    "pockets",
    "bends",
    "roll_lines",
    "roll_table",
    "rolls",
    "unfolded",
    "perforations",
    "bend_zones"
  ],
  "title": "FlatPatternResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body?, summary?: bool (default false; replace outline and cutout point lists with compact shapes) → flat size (flat_size_mm), blank's own length × width (blank_size_mm), counter-clockwise turn in degrees to bring the blank's length horizontal (blank_angle_deg, kept to 0.01°), how its axes were chosen (blank_axes: bends|min_area), outline loops and cut-outs (flat coordinates, as point lists), cutout_shapes (the same cut-outs exactly, in the same order: {circle: {center, radius}} for a round hole, else {segments: [{line: [a, b]} | {arc: {center, radius, start_deg, sweep_deg}} | {polyline: [...]}]}), pockets (with their own cutout_shapes), bend lines and the bend table
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "flat",
  "id": "sheet.flat_pattern",
  "label": "Create Flat Pattern",
  "panel": "CREATE",
  "params": "body?, summary?: bool (default false; replace outline and cutout point lists with compact shapes) → flat size (flat_size_mm), blank's own length × width (blank_size_mm), counter-clockwise turn in degrees to bring the blank's length horizontal (blank_angle_deg, kept to 0.01°), how its axes were chosen (blank_axes: bends|min_area), outline loops and cut-outs (flat coordinates, as point lists), cutout_shapes (the same cut-outs exactly, in the same order: {circle: {center, radius}} for a round hole, else {segments: [{line: [a, b]} | {arc: {center, radius, start_deg, sweep_deg}} | {polyline: [...]}]}), pockets (with their own cutout_shapes), bend lines and the bend table",
  "ribbon": [
    {
      "group": "Flat",
      "in_menu": false,
      "label": "Flat Pattern",
      "tab": "Sheet Metal"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SHEET METAL"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | output: modified |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | output: modified |
| 0.54.1 | metadata changed | input: modified, output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | output: modified |
| 0.48.1 | unchanged | input: modified, output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
