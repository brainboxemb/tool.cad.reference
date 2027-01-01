{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sheet",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sheet.flange",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sheet.flange.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sheet.flange.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sheet.flange.json)

## Input JSON Schema

Add a sheet metal flange: a base flange from sketch profiles, a contour flange along an open chain of sketch lines and tangent arcs, or edge flanges on a sheet's edges. Thickness, K-factor, bend radius and reliefs come from the sheet metal rule (\`sheet.manage\_rules\`), so those keys are refused; an edge flange may set its own \`radius\` and corner relief. \`participants\` changes nothing.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | Edge: the bend angle, more than 0 and at most 180° (an edge's own \`angle\` replaces it). Default: 90 deg. |  |
| ` bend_allowance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Edge: the bend allowance of each of these flanges' bends, the flat length of its bend zone at the bend's own angle, more than 0, in place of the rule's K-factor: the bend unfolds by the K-factor (allowance / angle in radians − radius) / thickness, which may lie outside 0 to 1 as a measured allowance does. Not with \`k\_factor\`. Refused on a base or contour flange. Default: none. |  |
| ` bend_relief_shape ` | [` BendReliefShape `](#input-json-schema-type-bendreliefshape) \| ` null ` | No | Edge: the shape of the bend relief beside these flanges' bend ends where the sheet runs on past them (rectangular, obround or tear), in place of the rule's. Refused on a base or contour flange. |  |
| ` body ` | ` string \| null ` | No | Edge: the sheet metal body. Default: the active component's sheet with an edge nearest the first point, else one of a component inside it. Needed where two are as near. | default: ` null ` |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` corner_relief ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Edge: the size across of a round or rectangular corner relief, in place of the rule's. Refused on a base or contour flange. |  |
| ` corner_relief_shape ` | [` ReliefShape `](#input-json-schema-type-reliefshape) \| ` null ` | No | Edge: the shape of the relief cut where these flanges meet at a corner, in place of the rule's. Refused on a base or contour flange. |  |
| ` corners ` | ` array \| null ` | No | Edge: corner choices by source rim names, applied after these flanges are made. Each corner must include one of this feature's bends. Refused on base and contour flanges. | maxItems: ` 2000 ` |
| ` curves ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Contour: the open chain's lines and arcs (curve ids), 1 to 1000. An arc is a bend of its own radius; it must meet the curves beside it tangentially. |  |
| ` distance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Contour: how far the flange runs from the sketch plane, positive. |  |
| ` edges ` | [` FlangeEdges `](#input-json-schema-type-flangeedges) | No | Edge: the edges that get a flange. |  |
| ` end_extension ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Edge: how far each flange's flat runs on past its bend's end. Default: 0. |  |
| ` end_setback ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Edge: how far each flange stops short of its edge's end. Default: 0. |  |
| ` flip ` | ` boolean \| null ` | No | Base: the thickness goes to the other side of the sketch plane. Contour: the material goes to the other side of the chain. Edge: the flanges bend the other way. Default: false. | default: ` null ` |
| ` height ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Edge: each flange's height, along the flange to its far edge, from where \`height\_from\` says (an edge's own \`height\` replaces it). Required for an edge flange. |  |
| ` height_from ` | [` HeightFrom `](#input-json-schema-type-heightfrom) \| ` null ` | No | Edge: where the height is measured from: the outer virtual sharp (outer), the inner virtual sharp (inner), or past 90° the line square to the flange touching the bend's outside (tangent; up to 90° the outer sharp). Default: outer. |  |
| ` k_factor ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | Edge: the K-factor these flanges' bends unfold by, 0 to 1, in place of the rule's; the folded part is the same, the flat differs. Not with \`bend\_allowance\`. Refused on a base or contour flange. Default: the rule's. |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Edge: how far each bend moves out past where \`position\` starts it, away from the panel it stands on, the panel growing by the strip between; negative moves it in. Default: 0. |  |
| ` orientation ` | [` ContourOrientation `](#input-json-schema-type-contourorientation) \| ` null ` | No | Contour: where the chain lies across the sheet thickness. Default: side1. |  |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` position ` | [` FlangePosition `](#input-json-schema-type-flangeposition) \| ` null ` | No | Edge: where the bend starts: inside (the outer virtual sharp on the edge), outside or bend\_outside (the bend starting at the edge), middle (half-way), material\_outside (the inner virtual sharp on the edge) or tangent (the bend's outer face tangent to the edge's face; below 90° the bend's end on that face). Default: inside. |  |
| ` profile ` | [` IdOrName `](#input-json-schema-type-idorname) | No | Edge: the flange's profile sketch, by id or name (#3516): one closed profile drawn on the flange's plane with its bottom line on the edge. Past the bend the flange is that profile, laid flat, its holes cut out; the bend runs along the edge as far as the profile does; the flange is as high as the profile. One edge, a plain point, no \`then\` or \`height\_from\`. |  |
| ` profile_sketch ` | ` boolean \| null ` | No | Edge: draw the flange's profile sketch first (named after the flange, \`\<name\> Profile\`, or \`Flange Profile\`, numbered where that is taken): a rectangle as long as the edge and \`height\` high on the flange's outer face, four joined lines with no constraints or dimensions, and build the flange from it; edit that sketch to change the flange's outline. One undo step. Default: false. | default: ` null ` |
| ` profiles ` | [` Profiles `](#input-json-schema-type-profiles) | No | Base: which of the sketch's profiles become the sheet. When omitted, nested loops alternate material and holes, as for Extrude. Explicit "all" includes every profile. |  |
| ` radius ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Edge: the inner bend radius. Default: the sheet's rule's. |  |
| ` reverse ` | ` boolean \| null ` | No | Contour: the flange runs from the sketch plane the other way. Default: false. | default: ` null ` |
| ` rule ` | ` string \| null ` | No | Base and contour: the sheet metal rule, by name. Default: the active rule. An edge flange takes its sheet's: that rule's name is accepted, another is refused (\`k\_factor\` or \`bend\_allowance\` gives its bends another K-factor; the rule was ignored before #32315). | default: ` null ` |
| ` segments ` | ` not specified ` | No | Edge: segments belong inside an \`edges\` item (\`\{point, segments\}\`), not here. A top-level \`segments\` is refused, naming where it goes, rather than ignored as an unknown key. | default: ` null ` |
| ` sketch ` | [` IdOrName `](#input-json-schema-type-idorname) | No | Base and contour: the sketch, by id or name. A base flange's default is the active sketch, else the last one; a contour flange needs it. |  |
| ` start_extension ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Edge: how far each flange's flat runs on past its bend's start; the bend stays as long as the edge. Default: 0. |  |
| ` start_setback ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Edge: how far each flange, its bend with it, stops short of its edge's start (met first walking along the edge with the sheet on the left). Default: 0. |  |
| ` symmetric ` | ` boolean \| null ` | No | Contour: the flange runs \`distance\` each way across the sketch plane (twice as wide). Default: false. | default: ` null ` |
| ` then ` | [` ThenSteps `](#input-json-schema-type-thensteps) \| ` null ` | No | Edge: further bends, each a flange on the far edge of the one before (at most 16). Refused on a base or contour flange. |  |
| ` type ` | [` FlangeType `](#input-json-schema-type-flangetype) \| ` null ` | No | Which flange: base, edge or contour, in any case. Default: edge when \`edges\` is given, else contour when \`curves\` is given, else base. |  |


### Structure: ` angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` bend_allowance `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` bend_relief_shape `

- ` anyOf 1 ` — [` BendReliefShape `](#input-json-schema-type-bendreliefshape)
- ` anyOf 2 ` — ` null `

### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` corner_relief `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` corner_relief_shape `

- ` anyOf 1 ` — [` ReliefShape `](#input-json-schema-type-reliefshape)
- ` anyOf 2 ` — ` null `

### Structure: ` corners `

- ` Array item ` — [` FlangeCornerParams `](#input-json-schema-type-flangecornerparams)

### Structure: ` curves `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` distance `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` end_extension `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` end_setback `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` height `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` height_from `

- ` anyOf 1 ` — [` HeightFrom `](#input-json-schema-type-heightfrom)
- ` anyOf 2 ` — ` null `

### Structure: ` k_factor `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` orientation `

- ` anyOf 1 ` — [` ContourOrientation `](#input-json-schema-type-contourorientation)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` position `

- ` anyOf 1 ` — [` FlangePosition `](#input-json-schema-type-flangeposition)
- ` anyOf 2 ` — ` null `

### Structure: ` radius `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` start_extension `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` start_setback `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` then `

- ` anyOf 1 ` — [` ThenSteps `](#input-json-schema-type-thensteps)
- ` anyOf 2 ` — ` null `

### Structure: ` type `

- ` anyOf 1 ` — [` FlangeType `](#input-json-schema-type-flangetype)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type BendReliefShape

` string `

rectangular, obround or tear, in any case (blanks around it are ignored). pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Rr][Ee][Cc][Tt][Aa][Nn][Gg][Uu][Ll][Aa][Rr]\|[Oo][Bb][Rr][Oo][Uu][Nn][Dd]\|[Tt][Ee][Aa][Rr])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


#### Input JSON Schema type ContourOrientation

` enum `

center, side1 or side2, lower case. enum: ` ["center", "side1", "side2"] `


#### Input JSON Schema type CornerJoinType

` string `

enum: ` ["butt", "partial_overlap", "full_overlap"] `


#### Input JSON Schema type FlangeCornerParams

` object `

One corner choice made with an edge flange, without a separate feature or body target.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` covered ` | [` SheetRimName `](#input-json-schema-type-sheetrimname) | Yes | The source rim of the covered flange. |  |
| ` covering ` | [` SheetRimName `](#input-json-schema-type-sheetrimname) | Yes | The source rim of the flange that covers the other. |  |
| ` gap ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Clearance between the flanges. Default: the sheet rule's gap. |  |
| ` kind ` | [` CornerJoinType `](#input-json-schema-type-cornerjointype) \| ` null ` | No | Butt by default, including an explicit null: a rip, with both flanges cut back square from the corner's diagonal by half the gap. |  |
| ` overlap ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Partial overlap's distance. Ignored by Butt and Full Overlap. |  |


#### Input JSON Schema type FlangeEdges

` array ` of ([` Point3 `](#input-json-schema-type-point3) \| ` object `)

Points in mm on the sheet's top or bottom edges, 1 to 1000: each \[x, y, z\] or \{"x", "y", "z"\}, or \{point: \[x, y, z\], angle?, height?, segments?\} for an edge with its own angle and height (null: the feature's), or split into 1 to 64 segments that tile it. minItems: ` 1 `; maxItems: ` 1000 `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3) \| ` object `
    - ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
        - ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
    - ` anyOf 2 ` — ` object `
        - ` angle ` — [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null `
            - ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
            - ` anyOf 2 ` — ` null `
        - ` height ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null `
            - ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
            - ` anyOf 2 ` — ` null `
        - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
        - ` segments ` — ` array ` of (` object `) \| ` null `
            - ` anyOf 1 ` — ` array ` of (` object `): minItems: ` 1 `; maxItems: ` 64 `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 2 ` — ` null `

#### Input JSON Schema type FlangePosition

` string `

inside, outside (bend\_outside is the same), middle, material\_outside or tangent, in any case. pattern: ` "^([Ii][Nn][Ss][Ii][Dd][Ee]\|[Oo][Uu][Tt][Ss][Ii][Dd][Ee]\|[Bb][Ee][Nn][Dd][__][Oo][Uu][Tt][Ss][Ii][Dd][Ee]\|[Mm][Ii][Dd][Dd][Ll][Ee]\|[Mm][Aa][Tt][Ee][Rr][Ii][Aa][Ll][__][Oo][Uu][Tt][Ss][Ii][Dd][Ee]\|[Tt][Aa][Nn][Gg][Ee][Nn][Tt])$" `


#### Input JSON Schema type FlangeType

` string `

base, edge or contour, in any case. pattern: ` "^([Bb][Aa][Ss][Ee]\|[Ee][Dd][Gg][Ee]\|[Cc][Oo][Nn][Tt][Oo][Uu][Rr])$" `


#### Input JSON Schema type HeightFrom

` string `

outer, inner or tangent, in any case (blanks around it are ignored). pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Oo][Uu][Tt][Ee][Rr]\|[Ii][Nn][Nn][Ee][Rr]\|[Tt][Aa][Nn][Gg][Ee][Nn][Tt])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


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

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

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

#### Input JSON Schema type ReliefShape

` string `

notch, round, rectangular or tear, in any case (blanks around it are ignored). pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Nn][Oo][Tt][Cc][Hh]\|[Rr][Oo][Uu][Nn][Dd]\|[Rr][Ee][Cc][Tt][Aa][Nn][Gg][Uu][Ll][Aa][Rr]\|[Tt][Ee][Aa][Rr])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


#### Input JSON Schema type SheetRimName

` string `

A central edge name from the built flange: \<face\>\|\<face\>. pattern: ` "^[^\|]+(?:\\\|[^\|]+)+$" `


#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type ThenSteps

` array ` of (` object `)

Further bends, at most 16, each a flange on the far edge of the one before: its height, its angle (default 90 deg) and flip (true turns that bend the other way; default: the flange's). maxItems: ` 16 `

- ` Array item ` — ` object `
    - ` angle ` — [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null `
        - ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
        - ` anyOf 2 ` — ` null `
    - ` flip ` — ` boolean \| null `
    - ` height ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)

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
    "BendReliefShape": {
      "description": "rectangular, obround or tear, in any case (blanks around it are ignored).",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Rr][Ee][Cc][Tt][Aa][Nn][Gg][Uu][Ll][Aa][Rr]|[Oo][Bb][Rr][Oo][Uu][Nn][Dd]|[Tt][Ee][Aa][Rr])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    "ContourOrientation": {
      "description": "center, side1 or side2, lower case.",
      "enum": [
        "center",
        "side1",
        "side2"
      ]
    },
    "CornerJoinType": {
      "enum": [
        "butt",
        "partial_overlap",
        "full_overlap"
      ],
      "type": "string"
    },
    "FlangeCornerParams": {
      "additionalProperties": false,
      "description": "One corner choice made with an edge flange, without a separate feature or body target.",
      "properties": {
        "covered": {
          "$ref": "#/$defs/SheetRimName",
          "description": "The source rim of the covered flange."
        },
        "covering": {
          "$ref": "#/$defs/SheetRimName",
          "description": "The source rim of the flange that covers the other."
        },
        "gap": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ],
          "description": "Clearance between the flanges. Default: the sheet rule's gap."
        },
        "kind": {
          "anyOf": [
            {
              "$ref": "#/$defs/CornerJoinType"
            },
            {
              "type": "null"
            }
          ],
          "description": "Butt by default, including an explicit null: a rip, with both flanges cut back square from\nthe corner's diagonal by half the gap."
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
          "description": "Partial overlap's distance. Ignored by Butt and Full Overlap."
        }
      },
      "required": [
        "covering",
        "covered"
      ],
      "type": "object"
    },
    "FlangeEdges": {
      "description": "Points in mm on the sheet's top or bottom edges, 1 to 1000: each [x, y, z] or {\"x\", \"y\", \"z\"}, or {point: [x, y, z], angle?, height?, segments?} for an edge with its own angle and height (null: the feature's), or split into 1 to 64 segments that tile it.",
      "items": {
        "anyOf": [
          {
            "anyOf": [
              {
                "$ref": "#/$defs/Point3"
              }
            ],
            "not": {
              "anyOf": [
                {
                  "required": [
                    "point"
                  ]
                },
                {
                  "required": [
                    "angle"
                  ]
                },
                {
                  "required": [
                    "height"
                  ]
                },
                {
                  "required": [
                    "segments"
                  ]
                }
              ],
              "type": "object"
            }
          },
          {
            "additionalProperties": false,
            "properties": {
              "angle": {
                "anyOf": [
                  {
                    "$ref": "#/$defs/AngleExpr"
                  },
                  {
                    "type": "null"
                  }
                ]
              },
              "height": {
                "anyOf": [
                  {
                    "$ref": "#/$defs/LengthExpr"
                  },
                  {
                    "type": "null"
                  }
                ]
              },
              "point": {
                "$ref": "#/$defs/Point3"
              },
              "segments": {
                "anyOf": [
                  {
                    "items": {
                      "additionalProperties": false,
                      "description": "One stretch of the edge: from and to are fractions 0…1 of the stretch the sheet still has there (the first from is 0, the last to is 1, and each from is the to of the one before); angle, height, flip and relief are its own where given.",
                      "properties": {
                        "angle": {
                          "anyOf": [
                            {
                              "$ref": "#/$defs/AngleExpr"
                            },
                            {
                              "type": "null"
                            }
                          ]
                        },
                        "flip": {
                          "anyOf": [
                            {
                              "type": "boolean"
                            },
                            {
                              "type": "null"
                            }
                          ]
                        },
                        "from": {
                          "maximum": 1,
                          "minimum": 0,
                          "type": "number"
                        },
                        "height": {
                          "anyOf": [
                            {
                              "$ref": "#/$defs/LengthExpr"
                            },
                            {
                              "type": "null"
                            }
                          ]
                        },
                        "relief": {
                          "anyOf": [
                            {
                              "additionalProperties": false,
                              "description": "The bend relief asked for at the junction after this segment (never the last segment of an edge, nor a junction the next segment merges across): a notch `width` across the junction, centred on it, from `depth` before the deeper bend line out to the nearer far edge; width and depth default to the rule's relief_width and relief_depth. `notch` is no relief; `tear` is the junction's own cut with no width, started `depth` deeper; `round` is refused.",
                              "properties": {
                                "depth": {
                                  "anyOf": [
                                    {
                                      "$ref": "#/$defs/LengthExpr"
                                    },
                                    {
                                      "type": "null"
                                    }
                                  ]
                                },
                                "shape": {
                                  "enum": [
                                    "straight",
                                    "rectangular",
                                    "obround",
                                    "tear",
                                    "notch"
                                  ]
                                },
                                "width": {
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
                                "shape"
                              ],
                              "type": "object"
                            },
                            {
                              "type": "null"
                            }
                          ]
                        },
                        "to": {
                          "maximum": 1,
                          "minimum": 0,
                          "type": "number"
                        }
                      },
                      "required": [
                        "from",
                        "to"
                      ],
                      "type": "object"
                    },
                    "maxItems": 64,
                    "minItems": 1,
                    "type": "array"
                  },
                  {
                    "type": "null"
                  }
                ]
              }
            },
            "required": [
              "point"
            ],
            "type": "object"
          }
        ]
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": "array"
    },
    "FlangePosition": {
      "description": "inside, outside (bend_outside is the same), middle, material_outside or tangent, in any case.",
      "pattern": "^([Ii][Nn][Ss][Ii][Dd][Ee]|[Oo][Uu][Tt][Ss][Ii][Dd][Ee]|[Bb][Ee][Nn][Dd][__][Oo][Uu][Tt][Ss][Ii][Dd][Ee]|[Mm][Ii][Dd][Dd][Ll][Ee]|[Mm][Aa][Tt][Ee][Rr][Ii][Aa][Ll][__][Oo][Uu][Tt][Ss][Ii][Dd][Ee]|[Tt][Aa][Nn][Gg][Ee][Nn][Tt])$",
      "type": "string"
    },
    "FlangeType": {
      "description": "base, edge or contour, in any case.",
      "pattern": "^([Bb][Aa][Ss][Ee]|[Ee][Dd][Gg][Ee]|[Cc][Oo][Nn][Tt][Oo][Uu][Rr])$",
      "type": "string"
    },
    "HeightFrom": {
      "description": "outer, inner or tangent, in any case (blanks around it are ignored).",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Oo][Uu][Tt][Ee][Rr]|[Ii][Nn][Nn][Ee][Rr]|[Tt][Aa][Nn][Gg][Ee][Nn][Tt])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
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
    "ReliefShape": {
      "description": "notch, round, rectangular or tear, in any case (blanks around it are ignored).",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Nn][Oo][Tt][Cc][Hh]|[Rr][Oo][Uu][Nn][Dd]|[Rr][Ee][Cc][Tt][Aa][Nn][Gg][Uu][Ll][Aa][Rr]|[Tt][Ee][Aa][Rr])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    "SheetRimName": {
      "description": "A central edge name from the built flange: <face>|<face>.",
      "pattern": "^[^|]+(?:\\|[^|]+)+$",
      "type": "string"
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
    },
    "ThenSteps": {
      "description": "Further bends, at most 16, each a flange on the far edge of the one before: its height, its angle (default 90 deg) and flip (true turns that bend the other way; default: the flange's).",
      "items": {
        "additionalProperties": false,
        "properties": {
          "angle": {
            "anyOf": [
              {
                "$ref": "#/$defs/AngleExpr"
              },
              {
                "type": "null"
              }
            ]
          },
          "flip": {
            "type": [
              "boolean",
              "null"
            ]
          },
          "height": {
            "$ref": "#/$defs/LengthExpr"
          }
        },
        "required": [
          "height"
        ],
        "type": "object"
      },
      "maxItems": 16,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Add a sheet metal flange: a base flange from sketch profiles, a contour flange along an open\nchain of sketch lines and tangent arcs, or edge flanges on a sheet's edges. Thickness, K-factor, bend radius\nand reliefs come from the sheet metal rule (`sheet.manage_rules`), so those keys are refused;\nan edge flange may set its own `radius` and corner relief. `participants` changes nothing.",
  "properties": {
    "angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Edge: the bend angle, more than 0 and at most 180° (an edge's own `angle` replaces it).\nDefault: 90 deg."
    },
    "bend_allowance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Edge: the bend allowance of each of these flanges' bends, the flat length of its bend\nzone at the bend's own angle, more than 0, in place of the rule's K-factor: the bend\nunfolds by the K-factor (allowance / angle in radians − radius) / thickness, which may lie\noutside 0 to 1 as a measured allowance does. Not with `k_factor`. Refused on a base or\ncontour flange. Default: none."
    },
    "bend_relief_shape": {
      "anyOf": [
        {
          "$ref": "#/$defs/BendReliefShape"
        },
        {
          "type": "null"
        }
      ],
      "description": "Edge: the shape of the bend relief beside these flanges' bend ends where the sheet runs on\npast them (rectangular, obround or tear), in place of the rule's. Refused on a base or\ncontour flange."
    },
    "body": {
      "default": null,
      "description": "Edge: the sheet metal body. Default: the active component's sheet with an edge nearest the\nfirst point, else one of a component inside it. Needed where two are as near.",
      "type": [
        "string",
        "null"
      ]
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
    "corner_relief": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Edge: the size across of a round or rectangular corner relief, in place of the rule's.\nRefused on a base or contour flange."
    },
    "corner_relief_shape": {
      "anyOf": [
        {
          "$ref": "#/$defs/ReliefShape"
        },
        {
          "type": "null"
        }
      ],
      "description": "Edge: the shape of the relief cut where these flanges meet at a corner, in place of the\nrule's. Refused on a base or contour flange."
    },
    "corners": {
      "description": "Edge: corner choices by source rim names, applied after these flanges are made.\nEach corner must include one of this feature's bends. Refused on base and contour flanges.",
      "items": {
        "$ref": "#/$defs/FlangeCornerParams"
      },
      "maxItems": 2000,
      "type": [
        "array",
        "null"
      ]
    },
    "curves": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Contour: the open chain's lines and arcs (curve ids), 1 to 1000. An arc is a bend of its\nown radius; it must meet the curves beside it tangentially."
    },
    "distance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Contour: how far the flange runs from the sketch plane, positive."
    },
    "edges": {
      "$ref": "#/$defs/FlangeEdges",
      "description": "Edge: the edges that get a flange."
    },
    "end_extension": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Edge: how far each flange's flat runs on past its bend's end. Default: 0."
    },
    "end_setback": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Edge: how far each flange stops short of its edge's end. Default: 0."
    },
    "flip": {
      "default": null,
      "description": "Base: the thickness goes to the other side of the sketch plane. Contour: the material goes\nto the other side of the chain. Edge: the flanges bend the other way. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "height": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Edge: each flange's height, along the flange to its far edge, from where `height_from` says\n(an edge's own `height` replaces it). Required for an edge flange."
    },
    "height_from": {
      "anyOf": [
        {
          "$ref": "#/$defs/HeightFrom"
        },
        {
          "type": "null"
        }
      ],
      "description": "Edge: where the height is measured from: the outer virtual sharp (outer), the inner virtual\nsharp (inner), or past 90° the line square to the flange touching the bend's outside\n(tangent; up to 90° the outer sharp). Default: outer."
    },
    "k_factor": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Edge: the K-factor these flanges' bends unfold by, 0 to 1, in place of the rule's; the\nfolded part is the same, the flat differs. Not with `bend_allowance`. Refused on a base or\ncontour flange. Default: the rule's."
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "offset": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Edge: how far each bend moves out past where `position` starts it, away from the panel it\nstands on, the panel growing by the strip between; negative moves it in. Default: 0."
    },
    "orientation": {
      "anyOf": [
        {
          "$ref": "#/$defs/ContourOrientation"
        },
        {
          "type": "null"
        }
      ],
      "description": "Contour: where the chain lies across the sheet thickness. Default: side1."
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
    "position": {
      "anyOf": [
        {
          "$ref": "#/$defs/FlangePosition"
        },
        {
          "type": "null"
        }
      ],
      "description": "Edge: where the bend starts: inside (the outer virtual sharp on the edge), outside or\nbend_outside (the bend starting at the edge), middle (half-way), material_outside (the\ninner virtual sharp on the edge) or tangent (the bend's outer face tangent to the edge's\nface; below 90° the bend's end on that face). Default: inside."
    },
    "profile": {
      "$ref": "#/$defs/IdOrName",
      "description": "Edge: the flange's profile sketch, by id or name (#3516): one closed profile drawn on the\nflange's plane with its bottom line on the edge. Past the bend the flange is that profile,\nlaid flat, its holes cut out; the bend runs along the edge as far as the profile does; the\nflange is as high as the profile. One edge, a plain point, no `then` or `height_from`."
    },
    "profile_sketch": {
      "default": null,
      "description": "Edge: draw the flange's profile sketch first (named after the flange, `<name> Profile`,\nor `Flange Profile`, numbered where that is taken): a rectangle as long as the edge and\n`height` high on the flange's outer face, four joined lines with no constraints or\ndimensions, and build the flange from it; edit that sketch to change the flange's outline.\nOne undo step. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "profiles": {
      "$ref": "#/$defs/Profiles",
      "description": "Base: which of the sketch's profiles become the sheet. When omitted, nested loops\nalternate material and holes, as for Extrude. Explicit \"all\" includes every profile."
    },
    "radius": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Edge: the inner bend radius. Default: the sheet's rule's."
    },
    "reverse": {
      "default": null,
      "description": "Contour: the flange runs from the sketch plane the other way. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "rule": {
      "default": null,
      "description": "Base and contour: the sheet metal rule, by name. Default: the active rule. An edge flange\ntakes its sheet's: that rule's name is accepted, another is refused (`k_factor` or\n`bend_allowance` gives its bends another K-factor; the rule was ignored before #32315).",
      "type": [
        "string",
        "null"
      ]
    },
    "segments": {
      "default": null,
      "description": "Edge: segments belong inside an `edges` item (`{point, segments}`), not here. A top-level\n`segments` is refused, naming where it goes, rather than ignored as an unknown key."
    },
    "sketch": {
      "$ref": "#/$defs/IdOrName",
      "description": "Base and contour: the sketch, by id or name. A base flange's default is the active sketch,\nelse the last one; a contour flange needs it."
    },
    "start_extension": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Edge: how far each flange's flat runs on past its bend's start; the bend stays as long as\nthe edge. Default: 0."
    },
    "start_setback": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Edge: how far each flange, its bend with it, stops short of its edge's start (met first\nwalking along the edge with the sheet on the left). Default: 0."
    },
    "symmetric": {
      "default": null,
      "description": "Contour: the flange runs `distance` each way across the sketch plane (twice as wide).\nDefault: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "then": {
      "anyOf": [
        {
          "$ref": "#/$defs/ThenSteps"
        },
        {
          "type": "null"
        }
      ],
      "description": "Edge: further bends, each a flange on the far edge of the one before (at most 16). Refused\non a base or contour flange."
    },
    "type": {
      "anyOf": [
        {
          "$ref": "#/$defs/FlangeType"
        },
        {
          "type": "null"
        }
      ],
      "description": "Which flange: base, edge or contour, in any case. Default: edge when `edges` is given,\nelse contour when `curves` is given, else base."
    }
  },
  "title": "FlangeParams",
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
base: sketch + profiles? (omitted: nested outlines keep holes; rule?, flip?) | contour: sketch + curves (open chain of lines and tangent arcs) + distance; radius? (default: rule); orientation?: center|side1|side2 (where the contour lies across the sheet thickness; default side1); symmetric?: bool (the distance each way across the sketch plane; total width is twice the distance); rule?, flip?, reverse? | edge: edges: [[x,y,z] on top/bottom edges, or {point: [x,y,z], angle?, height?, segments?} for an edge with its own angle and height, or split into 1…64 segments [{from, to, angle?, height?, flip?}] that tile the stretch the sheet still has there (from, to are fractions 0…1 of it, first from 0, last to 1; consecutive segments that match make one bend)] + height (along the flange, to its far edge), angle? (default 90 deg), radius? (default: rule), height_from?: outer|inner|tangent (where the height is measured from: the outer virtual sharp (default), the inner virtual sharp, or past 90 deg the line square to the flange touching the bend's outside (tangent; up to 90 deg the outer sharp)), position?: inside|outside|middle|material_outside|tangent (where the bend starts: the outer virtual sharp on the edge (default), the bend starting at the edge (bend_outside is the same), half way, the inner virtual sharp on the edge, or the bend's outer face tangent to the edge's face (below 90 deg the bend's end on that face)), offset? (how far each bend moves out past its position, the panel growing by that strip; negative moves it in; default 0), start_setback?, end_setback? (how far each flange, its bend with it, stops short of its edge's start and end, the start met first walking along the edge with the sheet on the left; only at an end no other edge of the feature meets, a corner between two of its edges closing as without them; the rule's bend relief is cut beside each end it stops short of, or where the sheet runs on less than its width past the end, the sheet is cut back to the bend's tangent line; default 0), start_extension?, end_extension? (how far each flange's flat runs on past its bend's start and end, at the same ends, the bend staying as long as the edge; default 0), flip?, body?, corner_relief_shape?: notch|round|rectangular|tear and corner_relief? (size across): the relief at the corners these flanges make (default: the rule's); bend_relief_shape?: rectangular|obround|tear (the relief beside a bend's end where the sheet runs on past it; default: the rule's); k_factor?: 0…1 or bend_allowance?: length (one of them: these flanges' bends unfold by that K-factor, or by the one that gives each bend that flat length at its own angle, K = (allowance / angle in radians − radius) / thickness, which may lie outside 0…1; the folded part is the same; default: the rule's K-factor); then?: [{angle?, height, flip?}] further bends (at most 16), each a flange on the far edge of the one before, flip: true turns that bend the other way (edge only); profile?: sketch (one closed profile on the flange's plane, bottom line on the edge: the flange's outline past the bend, its holes cut-outs, its stretch of the edge and its height; one plain edge) or profile_sketch?: true (draw that sketch first, a rectangle edge-long and `height` high on the flange's face, four joined lines with no constraints or dimensions; edit it to reshape the flange) (edge only); type?: base|edge|contour (default from the inputs). Thickness, K-factor and bend radius come from the rule (sheet.manage_rules); passing them here is refused (but an edge flange's own k_factor), and so is the corner or bend relief, k_factor or bend_allowance on a base or contour flange; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "flange",
  "id": "sheet.flange",
  "label": "Flange",
  "panel": "CREATE",
  "params": "base: sketch + profiles? (omitted: nested outlines keep holes; rule?, flip?) | contour: sketch + curves (open chain of lines and tangent arcs) + distance; radius? (default: rule); orientation?: center|side1|side2 (where the contour lies across the sheet thickness; default side1); symmetric?: bool (the distance each way across the sketch plane; total width is twice the distance); rule?, flip?, reverse? | edge: edges: [[x,y,z] on top/bottom edges, or {point: [x,y,z], angle?, height?, segments?} for an edge with its own angle and height, or split into 1…64 segments [{from, to, angle?, height?, flip?}] that tile the stretch the sheet still has there (from, to are fractions 0…1 of it, first from 0, last to 1; consecutive segments that match make one bend)] + height (along the flange, to its far edge), angle? (default 90 deg), radius? (default: rule), height_from?: outer|inner|tangent (where the height is measured from: the outer virtual sharp (default), the inner virtual sharp, or past 90 deg the line square to the flange touching the bend's outside (tangent; up to 90 deg the outer sharp)), position?: inside|outside|middle|material_outside|tangent (where the bend starts: the outer virtual sharp on the edge (default), the bend starting at the edge (bend_outside is the same), half way, the inner virtual sharp on the edge, or the bend's outer face tangent to the edge's face (below 90 deg the bend's end on that face)), offset? (how far each bend moves out past its position, the panel growing by that strip; negative moves it in; default 0), start_setback?, end_setback? (how far each flange, its bend with it, stops short of its edge's start and end, the start met first walking along the edge with the sheet on the left; only at an end no other edge of the feature meets, a corner between two of its edges closing as without them; the rule's bend relief is cut beside each end it stops short of, or where the sheet runs on less than its width past the end, the sheet is cut back to the bend's tangent line; default 0), start_extension?, end_extension? (how far each flange's flat runs on past its bend's start and end, at the same ends, the bend staying as long as the edge; default 0), flip?, body?, corner_relief_shape?: notch|round|rectangular|tear and corner_relief? (size across): the relief at the corners these flanges make (default: the rule's); bend_relief_shape?: rectangular|obround|tear (the relief beside a bend's end where the sheet runs on past it; default: the rule's); k_factor?: 0…1 or bend_allowance?: length (one of them: these flanges' bends unfold by that K-factor, or by the one that gives each bend that flat length at its own angle, K = (allowance / angle in radians − radius) / thickness, which may lie outside 0…1; the folded part is the same; default: the rule's K-factor); then?: [{angle?, height, flip?}] further bends (at most 16), each a flange on the far edge of the one before, flip: true turns that bend the other way (edge only); profile?: sketch (one closed profile on the flange's plane, bottom line on the edge: the flange's outline past the bend, its holes cut-outs, its stretch of the edge and its height; one plain edge) or profile_sketch?: true (draw that sketch first, a rectangle edge-long and `height` high on the flange's face, four joined lines with no constraints or dimensions; edit it to reshape the flange) (edge only); type?: base|edge|contour (default from the inputs). Thickness, K-factor and bend radius come from the rule (sheet.manage_rules); passing them here is refused (but an edge flange's own k_factor), and so is the corner or bend relief, k_factor or bend_allowance on a base or contour flange; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": false,
      "label": "Flange",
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
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | input: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified, output: modified |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | input: modified |
| 0.53.0 | metadata changed | input: modified |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
