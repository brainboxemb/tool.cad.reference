{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "weld.create",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/weld.create.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/weld.create.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/weld.create.json)

## Input JSON Schema

Save one weld graphic, without adding timeline features or bodies.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` weld_type ` | ` string ` | Yes | Type id: fillet, butt, edge, plug, spot, seam, stud, surfacing or tack. |  |
| ` add_fillet ` | ` boolean \| null ` | No | Add a fillet to the butt weld. Default: false. |  |
| ` all_around ` | ` boolean \| null ` | No | all around. Default: false. | default: ` null ` |
| ` angle ` | ` number \| null ` | No | With path: a fillet's angle between its legs, or a groove's opening α (V, Y) or bevel β (bevel, half-Y, U, J), in degrees over 0 and under 180. Omitted: 90 for a fillet, ISO 9692-1 Table 1's for a groove. | default: ` null `; format: ` "double" ` |
| ` bead_colour ` | ` array \| null ` | No | The colour of its beads, sRGB, each 0 to 255. Omitted: weld blue with the process's tints. | default: ` null `; minItems: ` 3 `; maxItems: ` 3 ` |
| ` blend_toes ` | ` boolean \| null ` | No | blend toes. Default: false. | default: ` null ` |
| ` both_sides ` | ` boolean \| null ` | No | both sides. weld.create refuses it for a fillet, butt, edge, tack or surfacing weld with path, except a groove x, k, uu or jj with no other\_side. Default: false. | default: ` null ` |
| ` corners ` | ` string \| null ` | No | How the bead turns its path's corners, for edge welds and fillets alike: mitred, rounded or wrapped. Omitted: the type's own (an edge weld's wrap\_corners). | default: ` null ` |
| ` corners_at ` | ` array \| null ` | No | Corners turned on their own, each by its point. Omitted: every corner as \`corners\`. |  |
| ` density ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | Material density in kg/m³, as a number or unitless expression. The bead itself adds no mass; the bodies weld.to\_bodies makes of it have this density. Omitted: they are given no material. |  |
| ` different_halves ` | ` boolean \| null ` | No | Each half of a fillet's face set on its own (face2, size h2). Default: false. | default: ` null ` |
| ` ends ` | ` string \| null ` | No | End treatment: square (default), tapered or rounded; the start's, and the last end's too unless last\_end is given. | default: ` null ` |
| ` extent ` | ` array \| null ` | No | From/To: \[start, length\] (mm), the start from the path's start. Fillet, butt, edge and seam welds along one run. Omitted: the whole path. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` face ` | ` string \| null ` | No | Face: standard (no surface finish given), flat, convex or concave. Default: flat for butt/plug, convex otherwise. | default: ` null ` |
| ` face2 ` | ` string \| null ` | No | A fillet's second half's face, with different\_halves: flat, convex or concave. Default: face. | default: ` null ` |
| ` field_weld ` | ` boolean \| null ` | No | field weld. Default: false. | default: ` null ` |
| ` filler ` | ` string \| null ` | No | Filler metal designation, one line of at most 128 bytes. | default: ` null ` |
| ` flip_up ` | ` boolean \| null ` | No | With path: the second leg, or the groove, below the sketch's plane. Default: false. | default: ` null ` |
| ` groove ` | ` string \| null ` | No | Butt groove: square, v (default), bevel, u, j, y, hy, x, k, uu (double-U), jj (double-J), flare\_bevel or flare\_v. |  |
| ` last_end ` | ` string \| null ` | No | The last end's treatment where it differs from the start's: square, tapered or rounded. | default: ` null ` |
| ` merge_crossing ` | ` boolean \| null ` | No | merge crossing. Default: true. | default: ` null ` |
| ` ndt ` | [` WeldNdtParams `](#input-json-schema-type-weldndtparams) \| ` null ` | No | Non-destructive testing: methods VT, PT, MT, UT, RT with their extent in per cent, and a note. |  |
| ` nugget_depth ` | ` number \| null ` | No | A seam weld's nugget depth: the fraction, over 0 and under 1, of each sheet it reaches into. Omitted: half. Drawn when spot\_look is ball (the nugget alone) or marks\_ball. | default: ` null `; format: ` "double" ` |
| ` other_side ` | [` WeldOtherSideParams `](#input-json-schema-type-weldothersideparams) \| ` null ` | No | With both\_sides: the other side's own weld where it differs from the arrow side's (its type, groove, penetration, face and sizes). Omitted: the same weld on both sides. weld.create refuses it without both\_sides, and for a weld with path. |  |
| ` overlap ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Optional overlap (mm); omitted follows h. |  |
| ` pass_height ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The height of each layer of passes (length expression), which sets how many layers the weld is laid in. Omitted: from the standard where the weld is taller than one pass lays. |  |
| ` passes ` | ` array \| null ` | No | Passes per layer, root first, shown with passes\_shown. Default: one pass. | default: ` null ` |
| ` passes_shown ` | ` boolean \| null ` | No | passes shown. Default: false. | default: ` null ` |
| ` passes_vertical ` | ` boolean \| null ` | No | The layers stand side by side (a weld built up sideways) instead of stacked. Default: false. | default: ` null ` |
| ` path ` | [` WeldPathParams `](#input-json-schema-type-weldpathparams) \| ` null ` | No | A floating weld (fillet, butt, edge, tack or surfacing; spot, seam, plug and stud welds need their parts): sketch curves it runs along, in place of picks. A floating groove takes its plates' thickness as size t (s with partial penetration; a flare groove's rounds' diameter), an edge weld its width w, a surfacing weld a closed profile. Omitted: the weld is placed by its picks. |  |
| ` penetration ` | ` string \| null ` | No | Butt penetration: full (default, no s) or partial (requires s). |  |
| ` penetration_shown ` | ` boolean \| null ` | No | penetration shown. Default: false. | default: ` null ` |
| ` picks ` | ` object \| null ` | No | Pick groups: line, groove, point, hole, ring, area or backing (the face of a butt weld's backing strip, with a backing root). Default: empty. |  |
| ` plain_texture ` | ` boolean \| null ` | No | The beads without their process's texture. Default: false. | default: ` null ` |
| ` position ` | ` string \| null ` | No | ISO 6947 main welding position: PA, PB, PC, PD, PE, PF, PG, PH, PJ or PK. | default: ` null ` |
| ` process ` | ` string \| null ` | No | Optional ISO 4063 process: 1-3 digits ("135", group "13"), an optional variant ("131-D"), several joined by + for a hybrid ("522+15"). | default: ` null ` |
| ` quality ` | ` string \| null ` | No | Quality level: ISO 5817, ISO 10042, ISO 13919-1 or ISO 13919-2, then -B, -C or -D, e.g. "ISO 5817-C". | default: ` null ` |
| ` reference_plane ` | ` string \| null ` | No | Reference plane: sketch. | default: ` null ` |
| ` replace ` | ` integer \| null ` | No | The weld this one replaces (Edit Weld), keeping its identity and number. | minimum: ` 0 `; format: ` "uint64" ` |
| ` root ` | ` string \| null ` | No | Butt root: as\_welded (default), melt\_through, backing\_run, backing\_permanent (backing strip left in place, ISO 2553 M) or backing\_removable (taken off after welding, MR). |  |
| ` root_face ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | With path: a groove's root face c, and the radius R at a U's or J's root (mm). Omitted: ISO 9692-1's. |  |
| ` root_gap ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Optional root gap in mm (zero is allowed). |  |
| ` root_radius ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No |  |  |
| ` sections ` | ` array \| null ` | No | Lengths of the intermittent row (spans) set on their own or left out, each by its number in the row (1 the first from the weld's start). Omitted: the row as laid. |  |
| ` sharp_mitre ` | ` boolean \| null ` | No | sharp mitre. Default: false. | default: ` null ` |
| ` sheet_picked ` | ` boolean \| null ` | No | sheet picked. Default: false. | default: ` null ` |
| ` side ` | ` string \| null ` | No | Semantic side: arrow (default) or other. | default: ` null ` |
| ` size ` | ` object \| null ` | No | Type-specific positive sizes: a,z,z1,z2,h,h2,s,d,w,t,l,e,o (length expressions), n (unitless positive integer). A spot weld with the inset \`o\`, an edge of its top sheet in \`line\` and a click on the face beside it in \`point\` lays a row of spots along the edge, \`o\` in from it: one every \`e\`, or \`n\` (at most 10000) spread evenly (#24180 W48); without \`o\` it lays its clicked spots. h2: a fillet's second half's face height, with different\_halves. A butt weld's t only with path (a floating groove's plate thickness). |  |
| ` size_by_leg ` | ` boolean \| null ` | No | size by leg. Default: false. | default: ` null ` |
| ` spans ` | [` WeldSpansParams `](#input-json-schema-type-weldspansparams) \| ` null ` | No | Optional intermittent elements: count, length\_mm and pitch\_mm. |  |
| ` spot_look ` | ` string \| null ` | No | Spot appearance: marks, ball, marks\_ball, marks\_pin, pin or dent. | default: ` null ` |
| ` spots_grouped ` | ` boolean \| null ` | No | Spots evenly spaced in a row drawn as one symbol, d ○ n (e) (ISO 2553:2019 5.8). Default: false, one symbol per spot. | default: ` null ` |
| ` staggered ` | ` boolean \| null ` | No | staggered. Default: false. | default: ` null ` |
| ` symbol ` | [` SymbolSchema `](#input-json-schema-type-symbolschema) \| ` null ` | No | Welding symbol built from the settings; validated using the geometry record's rules. | default: ` null ` |
| ` symbol_look ` | [` SymbolLookSchema `](#input-json-schema-type-symbollookschema) \| ` null ` | No | How its symbol looks in the 3D view; a part left out takes the design's default. | default: ` null ` |
| ` symbol_standard ` | ` string \| null ` | No | Symbol convention: iso2553\_2019\_a (default), iso2553\_2019\_b or aws\_a2\_4\_2020. |  |
| ` tack_mode ` | ` string \| null ` | No | Tack placement: pitch (default), count or points. Size n is a positive integer. |  |
| ` tail_text ` | ` string \| null ` | No | Free text for the symbol's tail, one line of at most 256 bytes. | default: ` null ` |
| ` tangent_chain ` | ` boolean \| null ` | No | tangent chain. Default: false. | default: ` null ` |
| ` treatment ` | [` WeldTreatmentParams `](#input-json-schema-type-weldtreatmentparams) \| ` null ` | No | Pre-heat, post-weld heat treatment and low hydrogen, as the WPS or drawing gives them. |  |
| ` wps ` | ` string \| null ` | No | Welding procedure specification reference, one line of at most 64 bytes. | default: ` null ` |
| ` wrap_corners ` | ` boolean \| null ` | No | wrap corners (an edge weld's cap round its path's corners, not following the material). Default: false. | default: ` null ` |


### Structure: ` bead_colour `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" `

### Structure: ` corners_at `

- ` Array item ` — [` WeldCornerAtParams `](#input-json-schema-type-weldcorneratparams)

### Structure: ` density `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` extent `

- ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)

### Structure: ` ndt `

- ` anyOf 1 ` — [` WeldNdtParams `](#input-json-schema-type-weldndtparams)
- ` anyOf 2 ` — ` null `

### Structure: ` other_side `

- ` anyOf 1 ` — [` WeldOtherSideParams `](#input-json-schema-type-weldothersideparams)
- ` anyOf 2 ` — ` null `

### Structure: ` overlap `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` pass_height `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` passes `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint32" `

### Structure: ` path `

- ` anyOf 1 ` — [` WeldPathParams `](#input-json-schema-type-weldpathparams)
- ` anyOf 2 ` — ` null `

### Structure: ` root_face `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` root_gap `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` root_radius `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` sections `

- ` Array item ` — [` WeldSectionParams `](#input-json-schema-type-weldsectionparams)

### Structure: ` spans `

- ` anyOf 1 ` — [` WeldSpansParams `](#input-json-schema-type-weldspansparams)
- ` anyOf 2 ` — ` null `

### Structure: ` symbol `

- ` anyOf 1 ` — [` SymbolSchema `](#input-json-schema-type-symbolschema)
- ` anyOf 2 ` — ` null `

### Structure: ` symbol_look `

- ` anyOf 1 ` — [` SymbolLookSchema `](#input-json-schema-type-symbollookschema)
- ` anyOf 2 ` — ` null `

### Structure: ` treatment `

- ` anyOf 1 ` — [` WeldTreatmentParams `](#input-json-schema-type-weldtreatmentparams)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Contour

` string `

enum: ` ["flush", "convex", "concave"] `


#### Input JSON Schema type Intermittent

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` pitch_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` count ` | ` integer \| null ` | No |  | minimum: ` 0 `; maximum: ` 65535 `; format: ` "uint16" ` |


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

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SymbolFont

` string ` \| ` object `



- ` oneOf 1 ` — ` string `: enum: ` ["proportional", "monospace"] `
- ` oneOf 2 ` — ` object `: An installed font by its family name; a computer without it draws the proportional one.
    - ` named ` — ` string ` (required in this object)

#### Input JSON Schema type SymbolKind

` string `

enum: ` ["fillet", "square_butt", "single_v_butt"] `


#### Input JSON Schema type SymbolLookSchema

` object `

How a weld symbol looks in the 3D view (W79); a part left out takes the design's default, then the view's own.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` colour ` | ` array \| null ` | No | sRGB, each 0 to 255. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` font ` | [` SymbolFont `](#input-json-schema-type-symbolfont) \| ` null ` | No |  |  |
| ` font_size ` | ` number \| null ` | No | The lettering's height, screen points, 4 to 72; the whole symbol scales with it. | format: ` "double" ` |
| ` line_width ` | ` number \| null ` | No | Every line's width, screen points, 0.1 to 10. | format: ` "double" ` |


#### Input JSON Schema type SymbolSchema

` object `

Optional manufacturing symbol, independent of bead geometry.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` all_round ` | ` boolean ` | Yes |  |  |
| ` field ` | ` boolean ` | Yes |  |  |
| ` arrow_side ` | [` SymbolSide `](#input-json-schema-type-symbolside) \| ` null ` | No |  |  |
| ` other_side ` | [` SymbolSide `](#input-json-schema-type-symbolside) \| ` null ` | No |  |  |
| ` tail ` | ` string \| null ` | No |  |  |


#### Input JSON Schema type SymbolSide

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | [` SymbolKind `](#input-json-schema-type-symbolkind) | Yes |  |  |
| ` contour ` | [` Contour `](#input-json-schema-type-contour) \| ` null ` | No |  |  |
| ` intermittent ` | [` Intermittent `](#input-json-schema-type-intermittent) \| ` null ` | No |  |  |
| ` length_mm ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` size ` | [` SymbolSize `](#input-json-schema-type-symbolsize) \| ` null ` | No |  |  |


#### Input JSON Schema type SymbolSize

` object ` \| ` object ` \| ` object ` \| ` object `



- ` oneOf 1 ` — ` object `
    - ` kind ` — ` "leg" ` (required in this object)
    - ` mm ` — ` number ` (required in this object): format: ` "double" `
- ` oneOf 2 ` — ` object `
    - ` kind ` — ` "throat" ` (required in this object)
    - ` mm ` — ` number ` (required in this object): format: ` "double" `
- ` oneOf 3 ` — ` object `
    - ` kind ` — ` "deep_penetration_throat" ` (required in this object)
    - ` mm ` — ` object ` (required in this object)
        - ` nominal_mm ` — ` number ` (required in this object): format: ` "double" `
        - ` total_mm ` — ` number ` (required in this object): format: ` "double" `
- ` oneOf 4 ` — ` object `
    - ` kind ` — ` "butt_penetration" ` (required in this object)
    - ` mm ` — ` number ` (required in this object): format: ` "double" `

#### Input JSON Schema type WeldCornerAtParams

` object `

One corner of the weld's path turned on its own, against \`corners\` (clicked in the Weld panel's preview).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The corner's point in mm, as the weld's build reads it. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` corners ` | ` string ` | Yes | mitred, rounded or wrapped. |  |


#### Input JSON Schema type WeldNdtParams

` object `

Non-destructive testing of one weld.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` methods ` | ` object ` | No | Method (VT, PT, MT, UT, RT) -\> extent in per cent of the weld, above 0 and at most 100. | default: ` {} ` |
| ` note ` | ` string \| null ` | No | One plain line of at most 256 bytes. | default: ` null ` |


#### Input JSON Schema type WeldOtherSideParams

` object `

The other side's own weld, on a weld on both sides (ISO 2553:2019 5.4.2: each side dimensioned on its own). The picks and everything else are the arrow side's.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` weld_type ` | ` string ` | Yes | Type id, as weld\_type. |  |
| ` face ` | ` string \| null ` | No | Face, as face. Default: convex. | default: ` null ` |
| ` groove ` | ` string \| null ` | No | Butt groove, as groove. Default: v. | default: ` null ` |
| ` penetration ` | ` string \| null ` | No | Butt penetration, as penetration. Default: full. | default: ` null ` |
| ` size ` | ` object \| null ` | No | Sizes, as size. Omitted: the type's basic sizes. |  |
| ` size_by_leg ` | ` boolean \| null ` | No | size by leg. Default: false. | default: ` null ` |


#### Input JSON Schema type WeldPathParams

` object `

A floating weld's path: the sketch (its feature id) and its curves' ids, chained end to end from the first curve's start, or closed contours of it, welded round (a surfacing weld fills them, holes left out); the second leg stands on the sketch's normal side.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sketch ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` contours ` | ` array \| null ` | No | Contours, each by the ids of the curves round it. | default: ` null ` |
| ` curves ` | ` array ` of (` string `) | No |  | default: ` [] ` |
| ` profiles ` | ` array \| null ` | No | Contours by their index in the sketch's closed profiles. | default: ` null ` |


#### Input JSON Schema type WeldPickParams

` object `

A fixed point, or an edge/face with a body name and exact topology index.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string \| null ` | No | Model body name for an edge or face. A body/index pair alone means a face in groove/area/backing groups, otherwise an edge. | default: ` null ` |
| ` edge ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | Point on the edge in mm; requires body and index. |  |
| ` face ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | Point on the face in mm; requires body and index. |  |
| ` index ` | ` integer \| null ` | No | Zero-based exact edge/face index. | default: ` null `; minimum: ` 0 `; format: ` "uint" ` |
| ` point ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | Fixed point in mm; cannot have body/index or edge/face. |  |
| ` source ` | [` WeldPickSource `](#input-json-schema-type-weldpicksource) \| ` null ` | No | On a spot weld's fixed point: the id it has in the system it came from, kept with the point. |  |


#### Input JSON Schema type WeldPickSource

` object `

Where a spot weld's point came from. The id is used once in its system, and once among the points with no system; a weld that repeats one is refused.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes | The point's id there: 1 to 256 bytes of text. |  |
| ` system ` | ` string \| null ` | No | The originating program or data set, as the user names it; never a file's path. | default: ` null ` |


#### Input JSON Schema type WeldSectionParams

` object `

One length of an intermittent row set on its own; start and length accept length expressions in mm, the start from the path's start.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` number ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` ends ` | ` string \| null ` | No | This length's start end: square, tapered or rounded. Omitted: the weld's. Its last end is \`last\_end\`'s alone (FO32: give both to shape both ends). | default: ` null ` |
| ` last_end ` | ` string \| null ` | No | This length's last end: square, tapered or rounded. Omitted: the weld's last end. | default: ` null ` |
| ` length ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No |  |  |
| ` other_side ` | ` boolean \| null ` | No | A length of the other side's row (a fillet on both sides). Default: false. | default: ` null ` |
| ` skip ` | ` boolean \| null ` | No | Left out. Default: false. | default: ` null ` |
| ` start ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No |  |  |


#### Input JSON Schema type WeldSpansParams

` object `

Intermittent elements; dimensions accept length expressions in mm.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` length_mm ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes |  |  |
| ` pitch_mm ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes |  |  |


#### Input JSON Schema type WeldTreatmentParams

` object `

A weld's treatment; at least one field set.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` low_hydrogen ` | ` boolean ` | No | Low-hydrogen consumables and practice required. | default: ` false ` |
| ` preheat ` | ` string \| null ` | No | Pre-heat, one plain line of at most 64 bytes, e.g. "min 100 °C". | default: ` null ` |
| ` pwht ` | ` string \| null ` | No | Post-weld heat treatment, one plain line of at most 128 bytes. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "Contour": {
      "enum": [
        "flush",
        "convex",
        "concave"
      ],
      "type": "string"
    },
    "Intermittent": {
      "additionalProperties": false,
      "properties": {
        "count": {
          "format": "uint16",
          "maximum": 65535,
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "pitch_mm": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "pitch_mm"
      ],
      "type": "object"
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
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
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
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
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
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    },
    "SymbolFont": {
      "oneOf": [
        {
          "enum": [
            "proportional",
            "monospace"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "description": "An installed font by its family name; a computer without it draws the proportional one.",
          "properties": {
            "named": {
              "type": "string"
            }
          },
          "required": [
            "named"
          ],
          "type": "object"
        }
      ]
    },
    "SymbolKind": {
      "enum": [
        "fillet",
        "square_butt",
        "single_v_butt"
      ],
      "type": "string"
    },
    "SymbolLookSchema": {
      "additionalProperties": false,
      "description": "How a weld symbol looks in the 3D view (W79); a part left out takes the design's default, then\nthe view's own.",
      "properties": {
        "colour": {
          "description": "sRGB, each 0 to 255.",
          "items": {
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "font": {
          "anyOf": [
            {
              "$ref": "#/$defs/SymbolFont"
            },
            {
              "type": "null"
            }
          ]
        },
        "font_size": {
          "description": "The lettering's height, screen points, 4 to 72; the whole symbol scales with it.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "line_width": {
          "description": "Every line's width, screen points, 0.1 to 10.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "SymbolSchema": {
      "additionalProperties": false,
      "description": "Optional manufacturing symbol, independent of bead geometry.",
      "properties": {
        "all_round": {
          "type": "boolean"
        },
        "arrow_side": {
          "anyOf": [
            {
              "$ref": "#/$defs/SymbolSide"
            },
            {
              "type": "null"
            }
          ]
        },
        "field": {
          "type": "boolean"
        },
        "other_side": {
          "anyOf": [
            {
              "$ref": "#/$defs/SymbolSide"
            },
            {
              "type": "null"
            }
          ]
        },
        "tail": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "all_round",
        "field"
      ],
      "type": "object"
    },
    "SymbolSide": {
      "additionalProperties": false,
      "properties": {
        "contour": {
          "anyOf": [
            {
              "$ref": "#/$defs/Contour"
            },
            {
              "type": "null"
            }
          ]
        },
        "intermittent": {
          "anyOf": [
            {
              "$ref": "#/$defs/Intermittent"
            },
            {
              "type": "null"
            }
          ]
        },
        "kind": {
          "$ref": "#/$defs/SymbolKind"
        },
        "length_mm": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "size": {
          "anyOf": [
            {
              "$ref": "#/$defs/SymbolSize"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [
        "kind"
      ],
      "type": "object"
    },
    "SymbolSize": {
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "leg",
              "type": "string"
            },
            "mm": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "kind",
            "mm"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "throat",
              "type": "string"
            },
            "mm": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "kind",
            "mm"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "deep_penetration_throat",
              "type": "string"
            },
            "mm": {
              "additionalProperties": false,
              "properties": {
                "nominal_mm": {
                  "format": "double",
                  "type": "number"
                },
                "total_mm": {
                  "format": "double",
                  "type": "number"
                }
              },
              "required": [
                "total_mm",
                "nominal_mm"
              ],
              "type": "object"
            }
          },
          "required": [
            "kind",
            "mm"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "butt_penetration",
              "type": "string"
            },
            "mm": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "kind",
            "mm"
          ],
          "type": "object"
        }
      ]
    },
    "WeldCornerAtParams": {
      "additionalProperties": false,
      "description": "One corner of the weld's path turned on its own, against `corners` (clicked in the Weld\npanel's preview).",
      "properties": {
        "at": {
          "description": "The corner's point in mm, as the weld's build reads it.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "corners": {
          "description": "mitred, rounded or wrapped.",
          "type": "string"
        }
      },
      "required": [
        "at",
        "corners"
      ],
      "type": "object"
    },
    "WeldNdtParams": {
      "additionalProperties": false,
      "description": "Non-destructive testing of one weld.",
      "properties": {
        "methods": {
          "additionalProperties": {
            "format": "double",
            "type": "number"
          },
          "default": {},
          "description": "Method (VT, PT, MT, UT, RT) -> extent in per cent of the weld, above 0 and at most 100.",
          "type": "object"
        },
        "note": {
          "default": null,
          "description": "One plain line of at most 256 bytes.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "WeldOtherSideParams": {
      "additionalProperties": false,
      "description": "The other side's own weld, on a weld on both sides (ISO 2553:2019 5.4.2: each side dimensioned\non its own). The picks and everything else are the arrow side's.",
      "properties": {
        "face": {
          "default": null,
          "description": "Face, as face. Default: convex.",
          "type": [
            "string",
            "null"
          ]
        },
        "groove": {
          "default": null,
          "description": "Butt groove, as groove. Default: v.",
          "type": [
            "string",
            "null"
          ]
        },
        "penetration": {
          "default": null,
          "description": "Butt penetration, as penetration. Default: full.",
          "type": [
            "string",
            "null"
          ]
        },
        "size": {
          "additionalProperties": {
            "$ref": "#/$defs/LengthExpr"
          },
          "description": "Sizes, as size. Omitted: the type's basic sizes.",
          "type": [
            "object",
            "null"
          ]
        },
        "size_by_leg": {
          "default": null,
          "description": "size by leg. Default: false.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "weld_type": {
          "description": "Type id, as weld_type.",
          "type": "string"
        }
      },
      "required": [
        "weld_type"
      ],
      "type": "object"
    },
    "WeldPathParams": {
      "additionalProperties": false,
      "description": "A floating weld's path: the sketch (its feature id) and its curves' ids, chained end to end\nfrom the first curve's start, or closed contours of it, welded round (a surfacing weld fills\nthem, holes left out); the second leg stands on the sketch's normal side.",
      "properties": {
        "contours": {
          "default": null,
          "description": "Contours, each by the ids of the curves round it.",
          "items": {
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "curves": {
          "default": [],
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "profiles": {
          "default": null,
          "description": "Contours by their index in the sketch's closed profiles.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "sketch": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "sketch"
      ],
      "type": "object"
    },
    "WeldPickParams": {
      "additionalProperties": false,
      "description": "A fixed point, or an edge/face with a body name and exact topology index.",
      "properties": {
        "body": {
          "default": null,
          "description": "Model body name for an edge or face. A body/index pair alone means a face in groove/area/backing groups, otherwise an edge.",
          "type": [
            "string",
            "null"
          ]
        },
        "edge": {
          "anyOf": [
            {
              "$ref": "#/$defs/Point3"
            },
            {
              "type": "null"
            }
          ],
          "description": "Point on the edge in mm; requires body and index."
        },
        "face": {
          "anyOf": [
            {
              "$ref": "#/$defs/Point3"
            },
            {
              "type": "null"
            }
          ],
          "description": "Point on the face in mm; requires body and index."
        },
        "index": {
          "default": null,
          "description": "Zero-based exact edge/face index.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "point": {
          "anyOf": [
            {
              "$ref": "#/$defs/Point3"
            },
            {
              "type": "null"
            }
          ],
          "description": "Fixed point in mm; cannot have body/index or edge/face."
        },
        "source": {
          "anyOf": [
            {
              "$ref": "#/$defs/WeldPickSource"
            },
            {
              "type": "null"
            }
          ],
          "description": "On a spot weld's fixed point: the id it has in the system it came from, kept with the point."
        }
      },
      "type": "object"
    },
    "WeldPickSource": {
      "additionalProperties": false,
      "description": "Where a spot weld's point came from. The id is used once in its system, and once among the\npoints with no system; a weld that repeats one is refused.",
      "properties": {
        "id": {
          "description": "The point's id there: 1 to 256 bytes of text.",
          "type": "string"
        },
        "system": {
          "default": null,
          "description": "The originating program or data set, as the user names it; never a file's path.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id"
      ],
      "type": "object"
    },
    "WeldSectionParams": {
      "additionalProperties": false,
      "description": "One length of an intermittent row set on its own; start and length accept length expressions\nin mm, the start from the path's start.",
      "properties": {
        "ends": {
          "default": null,
          "description": "This length's start end: square, tapered or rounded. Omitted: the weld's. Its last end is\n`last_end`'s alone (FO32: give both to shape both ends).",
          "type": [
            "string",
            "null"
          ]
        },
        "last_end": {
          "default": null,
          "description": "This length's last end: square, tapered or rounded. Omitted: the weld's last end.",
          "type": [
            "string",
            "null"
          ]
        },
        "length": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ]
        },
        "number": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "other_side": {
          "default": null,
          "description": "A length of the other side's row (a fillet on both sides). Default: false.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "skip": {
          "default": null,
          "description": "Left out. Default: false.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "start": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [
        "number"
      ],
      "type": "object"
    },
    "WeldSpansParams": {
      "additionalProperties": false,
      "description": "Intermittent elements; dimensions accept length expressions in mm.",
      "properties": {
        "count": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "length_mm": {
          "$ref": "#/$defs/LengthExpr"
        },
        "pitch_mm": {
          "$ref": "#/$defs/LengthExpr"
        }
      },
      "required": [
        "count",
        "length_mm",
        "pitch_mm"
      ],
      "type": "object"
    },
    "WeldTreatmentParams": {
      "additionalProperties": false,
      "description": "A weld's treatment; at least one field set.",
      "properties": {
        "low_hydrogen": {
          "default": false,
          "description": "Low-hydrogen consumables and practice required.",
          "type": "boolean"
        },
        "preheat": {
          "default": null,
          "description": "Pre-heat, one plain line of at most 64 bytes, e.g. \"min 100 °C\".",
          "type": [
            "string",
            "null"
          ]
        },
        "pwht": {
          "default": null,
          "description": "Post-weld heat treatment, one plain line of at most 128 bytes.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Save one weld graphic, without adding timeline features or bodies.",
  "properties": {
    "add_fillet": {
      "description": "Add a fillet to the butt weld. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "all_around": {
      "default": null,
      "description": "all around. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "angle": {
      "default": null,
      "description": "With path: a fillet's angle between its legs, or a groove's opening α (V, Y) or bevel β\n(bevel, half-Y, U, J), in degrees over 0 and under 180. Omitted: 90 for a fillet, ISO\n9692-1 Table 1's for a groove.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "bead_colour": {
      "default": null,
      "description": "The colour of its beads, sRGB, each 0 to 255. Omitted: weld blue with the process's tints.",
      "items": {
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "blend_toes": {
      "default": null,
      "description": "blend toes. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "both_sides": {
      "default": null,
      "description": "both sides. weld.create refuses it for a fillet, butt, edge, tack or surfacing weld with path,\nexcept a groove x, k, uu or jj with no other_side. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "corners": {
      "default": null,
      "description": "How the bead turns its path's corners, for edge welds and fillets alike: mitred, rounded\nor wrapped. Omitted: the type's own (an edge weld's wrap_corners).",
      "type": [
        "string",
        "null"
      ]
    },
    "corners_at": {
      "description": "Corners turned on their own, each by its point. Omitted: every corner as `corners`.",
      "items": {
        "$ref": "#/$defs/WeldCornerAtParams"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "density": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Material density in kg/m³, as a number or unitless expression. The bead itself adds no\nmass; the bodies weld.to_bodies makes of it have this density. Omitted: they are given no\nmaterial."
    },
    "different_halves": {
      "default": null,
      "description": "Each half of a fillet's face set on its own (face2, size h2). Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "ends": {
      "default": null,
      "description": "End treatment: square (default), tapered or rounded; the start's, and the last end's too\nunless last_end is given.",
      "type": [
        "string",
        "null"
      ]
    },
    "extent": {
      "description": "From/To: [start, length] (mm), the start from the path's start. Fillet, butt, edge and seam\nwelds along one run. Omitted: the whole path.",
      "items": {
        "$ref": "#/$defs/LengthExpr"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": [
        "array",
        "null"
      ]
    },
    "face": {
      "default": null,
      "description": "Face: standard (no surface finish given), flat, convex or concave. Default: flat for\nbutt/plug, convex otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "face2": {
      "default": null,
      "description": "A fillet's second half's face, with different_halves: flat, convex or concave. Default: face.",
      "type": [
        "string",
        "null"
      ]
    },
    "field_weld": {
      "default": null,
      "description": "field weld. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "filler": {
      "default": null,
      "description": "Filler metal designation, one line of at most 128 bytes.",
      "type": [
        "string",
        "null"
      ]
    },
    "flip_up": {
      "default": null,
      "description": "With path: the second leg, or the groove, below the sketch's plane. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "groove": {
      "description": "Butt groove: square, v (default), bevel, u, j, y, hy, x, k, uu (double-U), jj (double-J),\nflare_bevel or flare_v.",
      "type": [
        "string",
        "null"
      ]
    },
    "last_end": {
      "default": null,
      "description": "The last end's treatment where it differs from the start's: square, tapered or rounded.",
      "type": [
        "string",
        "null"
      ]
    },
    "merge_crossing": {
      "default": null,
      "description": "merge crossing. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "ndt": {
      "anyOf": [
        {
          "$ref": "#/$defs/WeldNdtParams"
        },
        {
          "type": "null"
        }
      ],
      "description": "Non-destructive testing: methods VT, PT, MT, UT, RT with their extent in per cent, and a note."
    },
    "nugget_depth": {
      "default": null,
      "description": "A seam weld's nugget depth: the fraction, over 0 and under 1, of each sheet it reaches\ninto. Omitted: half. Drawn when spot_look is ball (the nugget alone) or marks_ball.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "other_side": {
      "anyOf": [
        {
          "$ref": "#/$defs/WeldOtherSideParams"
        },
        {
          "type": "null"
        }
      ],
      "description": "With both_sides: the other side's own weld where it differs from the arrow side's (its\ntype, groove, penetration, face and sizes). Omitted: the same weld on both sides.\nweld.create refuses it without both_sides, and for a weld with path."
    },
    "overlap": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Optional overlap (mm); omitted follows h."
    },
    "pass_height": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The height of each layer of passes (length expression), which sets how many layers the\nweld is laid in. Omitted: from the standard where the weld is taller than one pass lays."
    },
    "passes": {
      "default": null,
      "description": "Passes per layer, root first, shown with passes_shown. Default: one pass.",
      "items": {
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "passes_shown": {
      "default": null,
      "description": "passes shown. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "passes_vertical": {
      "default": null,
      "description": "The layers stand side by side (a weld built up sideways) instead of stacked. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "path": {
      "anyOf": [
        {
          "$ref": "#/$defs/WeldPathParams"
        },
        {
          "type": "null"
        }
      ],
      "description": "A floating weld (fillet, butt, edge, tack or surfacing; spot, seam, plug and stud welds\nneed their parts): sketch curves it runs along, in place of picks. A floating groove takes\nits plates' thickness as size t (s with partial penetration; a flare groove's rounds'\ndiameter), an edge weld its width w, a surfacing weld a closed profile. Omitted: the weld\nis placed by its picks."
    },
    "penetration": {
      "description": "Butt penetration: full (default, no s) or partial (requires s).",
      "type": [
        "string",
        "null"
      ]
    },
    "penetration_shown": {
      "default": null,
      "description": "penetration shown. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "picks": {
      "additionalProperties": {
        "items": {
          "$ref": "#/$defs/WeldPickParams"
        },
        "type": "array"
      },
      "description": "Pick groups: line, groove, point, hole, ring, area or backing (the face of a butt weld's\nbacking strip, with a backing root). Default: empty.",
      "type": [
        "object",
        "null"
      ]
    },
    "plain_texture": {
      "default": null,
      "description": "The beads without their process's texture. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "position": {
      "default": null,
      "description": "ISO 6947 main welding position: PA, PB, PC, PD, PE, PF, PG, PH, PJ or PK.",
      "type": [
        "string",
        "null"
      ]
    },
    "process": {
      "default": null,
      "description": "Optional ISO 4063 process: 1-3 digits (\"135\", group \"13\"), an optional variant (\"131-D\"), several joined by + for a hybrid (\"522+15\").",
      "type": [
        "string",
        "null"
      ]
    },
    "quality": {
      "default": null,
      "description": "Quality level: ISO 5817, ISO 10042, ISO 13919-1 or ISO 13919-2, then -B, -C or -D, e.g. \"ISO 5817-C\".",
      "type": [
        "string",
        "null"
      ]
    },
    "reference_plane": {
      "default": null,
      "description": "Reference plane: sketch.",
      "type": [
        "string",
        "null"
      ]
    },
    "replace": {
      "description": "The weld this one replaces (Edit Weld), keeping its identity and number.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "root": {
      "description": "Butt root: as_welded (default), melt_through, backing_run, backing_permanent (backing strip\nleft in place, ISO 2553 M) or backing_removable (taken off after welding, MR).",
      "type": [
        "string",
        "null"
      ]
    },
    "root_face": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "With path: a groove's root face c, and the radius R at a U's or J's root (mm). Omitted: ISO\n9692-1's."
    },
    "root_gap": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Optional root gap in mm (zero is allowed)."
    },
    "root_radius": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ]
    },
    "sections": {
      "description": "Lengths of the intermittent row (spans) set on their own or left out, each by its number\nin the row (1 the first from the weld's start). Omitted: the row as laid.",
      "items": {
        "$ref": "#/$defs/WeldSectionParams"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "sharp_mitre": {
      "default": null,
      "description": "sharp mitre. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sheet_picked": {
      "default": null,
      "description": "sheet picked. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "side": {
      "default": null,
      "description": "Semantic side: arrow (default) or other.",
      "type": [
        "string",
        "null"
      ]
    },
    "size": {
      "additionalProperties": {
        "$ref": "#/$defs/LengthExpr"
      },
      "description": "Type-specific positive sizes: a,z,z1,z2,h,h2,s,d,w,t,l,e,o (length expressions), n (unitless positive integer).\nA spot weld with the inset `o`, an edge of its top sheet in `line` and a click on the face\nbeside it in `point` lays a row of spots along the edge, `o` in from it: one every `e`, or\n`n` (at most 10000) spread evenly (#24180 W48); without `o` it lays its clicked spots.\nh2: a fillet's second half's face height, with different_halves. A butt weld's t only with\npath (a floating groove's plate thickness).",
      "type": [
        "object",
        "null"
      ]
    },
    "size_by_leg": {
      "default": null,
      "description": "size by leg. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "spans": {
      "anyOf": [
        {
          "$ref": "#/$defs/WeldSpansParams"
        },
        {
          "type": "null"
        }
      ],
      "description": "Optional intermittent elements: count, length_mm and pitch_mm."
    },
    "spot_look": {
      "default": null,
      "description": "Spot appearance: marks, ball, marks_ball, marks_pin, pin or dent.",
      "type": [
        "string",
        "null"
      ]
    },
    "spots_grouped": {
      "default": null,
      "description": "Spots evenly spaced in a row drawn as one symbol, d ○ n (e) (ISO 2553:2019 5.8). Default:\nfalse, one symbol per spot.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "staggered": {
      "default": null,
      "description": "staggered. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "symbol": {
      "anyOf": [
        {
          "$ref": "#/$defs/SymbolSchema"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Welding symbol built from the settings; validated using the geometry record's rules."
    },
    "symbol_look": {
      "anyOf": [
        {
          "$ref": "#/$defs/SymbolLookSchema"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "How its symbol looks in the 3D view; a part left out takes the design's default."
    },
    "symbol_standard": {
      "description": "Symbol convention: iso2553_2019_a (default), iso2553_2019_b or aws_a2_4_2020.",
      "type": [
        "string",
        "null"
      ]
    },
    "tack_mode": {
      "description": "Tack placement: pitch (default), count or points. Size n is a positive integer.",
      "type": [
        "string",
        "null"
      ]
    },
    "tail_text": {
      "default": null,
      "description": "Free text for the symbol's tail, one line of at most 256 bytes.",
      "type": [
        "string",
        "null"
      ]
    },
    "tangent_chain": {
      "default": null,
      "description": "tangent chain. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "treatment": {
      "anyOf": [
        {
          "$ref": "#/$defs/WeldTreatmentParams"
        },
        {
          "type": "null"
        }
      ],
      "description": "Pre-heat, post-weld heat treatment and low hydrogen, as the WPS or drawing gives them."
    },
    "weld_type": {
      "description": "Type id: fillet, butt, edge, plug, spot, seam, stud, surfacing or tack.",
      "type": "string"
    },
    "wps": {
      "default": null,
      "description": "Welding procedure specification reference, one line of at most 64 bytes.",
      "type": [
        "string",
        "null"
      ]
    },
    "wrap_corners": {
      "default": null,
      "description": "wrap corners (an edge weld's cap round its path's corners, not following the material).\nDefault: false.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "weld_type"
  ],
  "title": "WeldCreateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Identity assigned to the new weld graphic.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | Shared document identity. | minimum: ` 0 `; format: ` "uint64" ` |
| ` number ` | ` string ` | Yes | Visible weld number, W1, W2, etc. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` notes ` | ` array ` of (` string `) | No | What the Weld panel tells of the weld built here, in its builder's words (a size made smaller, a step filled, a stretch left out); none for a weld whose previewed bead was placed (the panel told them already) or one still being worked out. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | Parameter diagnostics in warn mode. |  |


### Structure: ` notes `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Identity assigned to the new weld graphic.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "Shared document identity.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "notes": {
      "description": "What the Weld panel tells of the weld built here, in its builder's words (a size made\nsmaller, a step filled, a stretch left out); none for a weld whose previewed bead was\nplaced (the panel told them already) or one still being worked out.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "number": {
      "description": "Visible weld number, W1, W2, etc.",
      "type": "string"
    },
    "param_warnings": {
      "description": "Parameter diagnostics in warn mode.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "id",
    "number"
  ],
  "title": "WeldCreated",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
weld_type: fillet|butt|edge|plug|spot|seam|stud|surfacing|tack; replace?: weld id an edit replaces; size?: type-specific {a,z,z1,z2,h,h2,s,d,w,t,l,e: length expr, a bare number in the design's unit; n: positive integer}; face2?: a fillet's second half's face (flat|convex|concave) with different_halves; picks?: grouped exact references; side?: arrow|other; process?: ISO 4063 text (135, 131-D, 522+15); position?: PA..PK; quality?: e.g. ISO 5817-C; wps?, tail_text?, filler?: text; treatment?: {preheat?, pwht?: text, low_hydrogen?: bool}; ndt?: {methods: {VT|PT|MT|UT|RT: extent %}, note?}; density?, overlap?: optional expressions; spans?: {count,length_mm,pitch_mm}; symbol_standard?: iso2553_2019_a|iso2553_2019_b|aws_a2_4_2020; groove?, penetration?, root?, tack_mode?: names; root_gap?: length; pass_height?: length, each layer no taller; passes_vertical?: bool, layers side by side; add_fillet?: bool; ends?, last_end?, spot_look?, reference_plane?: names; nugget_depth?: seam nugget depth, fraction of each sheet (0..1, default 0.5); symbol?: settings symbol; symbol_look?: the 3D symbol's look, as weld.symbol.look's look → id, number
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "weld",
  "id": "weld.create",
  "label": "Weld",
  "panel": "CREATE",
  "params": "weld_type: fillet|butt|edge|plug|spot|seam|stud|surfacing|tack; replace?: weld id an edit replaces; size?: type-specific {a,z,z1,z2,h,h2,s,d,w,t,l,e: length expr, a bare number in the design's unit; n: positive integer}; face2?: a fillet's second half's face (flat|convex|concave) with different_halves; picks?: grouped exact references; side?: arrow|other; process?: ISO 4063 text (135, 131-D, 522+15); position?: PA..PK; quality?: e.g. ISO 5817-C; wps?, tail_text?, filler?: text; treatment?: {preheat?, pwht?: text, low_hydrogen?: bool}; ndt?: {methods: {VT|PT|MT|UT|RT: extent %}, note?}; density?, overlap?: optional expressions; spans?: {count,length_mm,pitch_mm}; symbol_standard?: iso2553_2019_a|iso2553_2019_b|aws_a2_4_2020; groove?, penetration?, root?, tack_mode?: names; root_gap?: length; pass_height?: length, each layer no taller; passes_vertical?: bool, layers side by side; add_fillet?: bool; ends?, last_end?, spot_look?, reference_plane?: names; nugget_depth?: seam nugget depth, fraction of each sheet (0..1, default 0.5); symbol?: settings symbol; symbol_look?: the 3D symbol's look, as weld.symbol.look's look → id, number",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": false,
      "label": "Weld",
      "tab": "Weldments"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "WELDMENTS"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | input: modified |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | input: modified |
| 0.52.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
