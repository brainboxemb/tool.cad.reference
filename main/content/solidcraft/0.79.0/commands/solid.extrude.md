{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "solid.extrude",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/solid.extrude.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/solid.extrude.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/solid.extrude.json)

## Input JSON Schema

Extrude sketch profiles (or a planar body face) into a solid.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` all_bodies_touched ` | ` boolean ` | No | True with no \`targets\`: a Join or Cut takes every body it touches each time the model rebuilds, hidden or not, without the default a Join from a body's face stores or the shown bodies kept as its participants. A Cut or Intersect from a profile on the face of a body in a component inside the active one still changes only the bodies of that component. |  |
| ` body ` | ` string \| null ` | No | With \`face\`, among placed instances: the body whose placement \`face\` is read in (read by the engine's frame mapping, before the command runs). Default: \`face\_body\`, else the body nearest the point. | default: ` null ` |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` close_ends ` | [` ThinEnds `](#input-json-schema-type-thinends) \| ` null ` | No | With \`thin\`: the ends at which the space inside a closed wall is closed by a plate as thick as the wall. Default: none. |  |
| ` component_name ` | ` string \| null ` | No | With \`new\_component\`: the component's name. Default: \`Component1\`, \`Component2\`… | default: ` null ` |
| ` convention ` | [` ExtrudeConvention `](#input-json-schema-type-extrudeconvention) | No | How a symmetric distance is read. Default: total\_distance. |  |
| ` corner ` | [` DraftCorner `](#input-json-schema-type-draftcorner) | No | How the taper closes a sharp corner of the profile; a rule the kernel cannot build there is refused. |  |
| ` curves ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | With \`thin\`: the curves the wall follows. Default: every drawn curve of the sketch. Not with \`profiles\`. |  |
| ` direction ` | [` Direction `](#input-json-schema-type-direction) \| ` null ` | No | Which way to extrude. Default: positive. |  |
| ` distance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | How far: the length one way; with \`direction: symmetric\`, the total thickness (per side with \`convention: legacy\_per\_side\`); with \`distance2\`, the first side's length. Required unless \`through\_all\`, \`to\` or \`to\_next\` is given. |  |
| ` distance2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Two Sides: a second distance on the side \`direction\` leaves free; the first side may be \`through\_all\` or \`to\`. With \`direction: negative\` the first side goes against the normal and \`distance2\` along it. A negative distance only turns its own side over. |  |
| ` exact_regions ` | ` boolean \| null ` | No | Each index or point pick is exactly the region it names. Without it, a pick on a drawn profile that reference geometry (a face's projected outline) cuts into regions takes the whole drawn profile. The dialogs send \`true\`: they highlight the regions they pick. | default: ` null ` |
| ` extend_to_face ` | ` boolean \| null ` | No | With \`to\` a face: carry the face's surface on past its edges (a plane without end; a cylinder, cone, sphere or torus along its surface), so a profile wider than the face, or over a bore in it, ends on it instead of being refused. Default: false. | default: ` null ` |
| ` extent ` | [` ExtentKeyword `](#input-json-schema-type-extentkeyword) \| ` null ` | No | \`"through\_all"\`, the same as \`through\_all: true\`, or \`"to\_next"\`, as \`to\_next: true\`. |  |
| ` face ` | [` Point3 `](#input-json-schema-type-point3) | No | A point on a planar body face to extrude instead of a sketch profile. When \`face\` is given, omit \`sketch\` and \`profiles\`. |  |
| ` face_body ` | ` string \| null ` | No | The body whose face to use, where faces of several bodies meet at \`face\` (or \`faces\`). | default: ` null ` |
| ` faces ` | [` Faces `](#input-json-schema-type-faces) | No | Several coplanar faces of one body to extrude together, by a point on each. Not with \`face\`, \`sketch\` or \`profiles\`. |  |
| ` fixed ` | ` boolean \| null ` | No | With \`face\` or \`faces\`: start on the face's plane as a fixed plane, which won't follow later changes to the face (for a face whose history can't keep an attachment, such as a converted mesh's). | default: ` null ` |
| ` from ` | [` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` object ` \| ` object ` \| ` string ` \| ` object ` | No | Start at this face or point (From Object), or at a plane or a construction point, followed when it moves. On a flat face or a plane at a slant the start follows its slope, and a distance moves it along the extrusion. |  |
| ` keep_removed ` | ` boolean \| null ` | No | A cut only: each body the cut takes material from also gives a new body of that material, the first named \`body\_name\`. Default: false. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` new_component ` | ` boolean \| null ` | No | True: as \`operation: new\_component\`. False, in \`timeline.redefine\`: take the feature out of the component it started. | default: ` null ` |
| ` operation ` | [` ExtrudeOperation `](#input-json-schema-type-extrudeoperation) \| ` null ` | No | How the extrusion combines with existing bodies. Default: new. |  |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part; overrides the default scope. |  |
| ` profile_offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Profile offset: every side of the profile moved by this in the sketch plane before it is extruded, per side (positive: outward, so a cut of a 10 mm circle with 0.2 mm makes a 10.4 mm hole; negative: into the material). The sketch stays as drawn. Default: 0. Not for a thin wall. |  |
| ` profiles ` | [` Profiles `](#input-json-schema-type-profiles) | No | Which of the sketch's profiles to extrude. Default: every drawn profile, a loop inside another its hole, worked out again from the sketch on every rebuild. Must be omitted when \`face\` is given. With \`thin\`, the wall follows their outline (not with \`curves\`). |  |
| ` side ` | [` ThinSide `](#input-json-schema-type-thinside) \| ` null ` | No | With \`thin\`: which side of the curves the wall lies on. Default: center. |  |
| ` sketch ` | [` IdOrName `](#input-json-schema-type-idorname) | No | The sketch to extrude, by id or name. Default: the active sketch, else the last one. Must be omitted when \`face\` is given. |  |
| ` start_offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Start this far from the sketch plane, along its normal. |  |
| ` symmetric_offset ` | ` boolean \| null ` | No | When symmetric extrude is offset, offset both directions symmetrically away from the sketch plane, leaving a clearance gap between the two sides. | default: ` null ` |
| ` taper ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | Draft angle of the side walls (positive: outward, so the far end is larger along the extrusion direction; negative: inward, so the far end is smaller). With \`direction: symmetric\` it drafts both halves from the start plane; with \`distance2\`, the first side. |  |
| ` taper2 ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | With \`distance2\`: the second side's draft angle, from the start plane the same way (positive: that side's far end is larger). Default: \`taper\`. |  |
| ` target_features ` | [` FeatureRefList `](#input-json-schema-type-featurereflist) \| ` null ` | No | Upstream features whose live created bodies take part in a join, cut or intersect. |  |
| ` targets ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies a join, cut or intersect works on. Default for a join from a body's face: that body, and the body a Join To Object runs to. |  |
| ` thickness ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | With \`thin\`: the wall's thickness. |  |
| ` thickness2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | With \`thin\` and \`side: two\_sides\`: the thickness outside. |  |
| ` thin ` | ` boolean ` | No | A thin wall along sketch curves, or along the outline of \`profiles\`, instead of solid profiles. |  |
| ` through_all ` | ` boolean \| null ` | No | Extrude through everything in the way. | default: ` null ` |
| ` through_all2 ` | ` boolean \| null ` | No | Two Sides: the second side runs through everything in the way instead of \`distance2\`. | default: ` null ` |
| ` to ` | [` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` object ` \| ` object ` \| ` string ` \| ` object ` | No | Extrude up to this face, vertex or point (To Object), or up to a plane or a construction point, followed when it moves. |  |
| ` to2 ` | [` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` object ` \| ` object ` \| ` string ` \| ` object ` | No | Two Sides: the second side extrudes up to this vertex, point or face parallel to the sketch (To Object for the second side), or up to a plane parallel to the sketch or a construction point, followed when it moves, instead of \`distance2\`. A curved or slanted face or plane is not supported yet and is refused. |  |
| ` to_body_apart ` | ` boolean ` | No | Kept for older designs. A Join To Object joins the bodies \`to\` and \`to2\` lie on only when they are among the targets (true, the default). False is the value designs saved before that keep: those bodies join whatever the targets say. An edit that leaves it out keeps the extrude's own. Needs a Join with \`to\` or \`to2\`. |  |
| ` to_next ` | ` boolean \| null ` | No | To Next: each part of the profile runs on, one way as \`direction\` says, until it first meets a solid body's material, or, where it starts inside it, until it leaves it. | default: ` null ` |
| ` to_offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | How far past \`to\` to go. |  |
| ` to_offset2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | How far past \`to2\` to go. |  |
| ` touching ` | [` Touching `](#input-json-schema-type-touching) \| ` null ` | No | For new profile bodies, one\_body unites all profiles under body\_name; separate keeps one body per profile. For joins, controls pieces that share no face. Default: separate. |  |
| ` whole_curves ` | ` boolean \| null ` | No | With \`thin\`. Default true: the wall's offsets of one spline or ellipse on one side are one face. False: a face per fitted piece, as thin extrudes saved before it keep. | default: ` null ` |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` close_ends `

- ` anyOf 1 ` — [` ThinEnds `](#input-json-schema-type-thinends)
- ` anyOf 2 ` — ` null `

### Structure: ` curves `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` direction `

- ` anyOf 1 ` — [` Direction `](#input-json-schema-type-direction)
- ` anyOf 2 ` — ` null `

### Structure: ` distance `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` distance2 `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` extent `

- ` anyOf 1 ` — [` ExtentKeyword `](#input-json-schema-type-extentkeyword)
- ` anyOf 2 ` — ` null `

### Structure: ` from `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` object `: A plane the extent follows when it moves: XY, XZ, YZ or a construction plane's name. A plane parallel to the sketch ends the extrude on it; a plane at a slant cuts the end along it; a plane the extrusion runs along is refused.
    - ` plane ` — [` Plane `](#input-json-schema-type-plane) (required in this object)
- ` anyOf 3 ` — ` object `: A construction point by name: the extrude ends on the plane through it, parallel to the sketch, and follows it when it moves.
    - ` construct_point ` — ` string ` (required in this object)
- ` anyOf 4 ` — ` object `: A point of another sketch, by the sketch's id or name and the point's id: the extrude ends on the plane through it, parallel to the sketch, and follows it (and its part) when it moves.
    - ` point ` — ` string ` (required in this object)
    - ` sketch ` — ` integer \| string ` (required in this object)
- ` anyOf 5 ` — ` string `: A plane's name, as \{plane: name\}.
- ` anyOf 6 ` — ` object `: A target as saved (\{"type": …\}, as timeline.inspect gives it back in \`to\_ref\`): a plane, a construction point, a sketch point or the origin.
    - ` type ` — ` enum ` (required in this object): enum: ` ["plane", "construct_point", "sketch_point", "origin"] `

### Structure: ` operation `

- ` anyOf 1 ` — [` ExtrudeOperation `](#input-json-schema-type-extrudeoperation)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` profile_offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` side `

- ` anyOf 1 ` — [` ThinSide `](#input-json-schema-type-thinside)
- ` anyOf 2 ` — ` null `

### Structure: ` start_offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` taper `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` taper2 `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` target_features `

- ` anyOf 1 ` — [` FeatureRefList `](#input-json-schema-type-featurereflist)
- ` anyOf 2 ` — ` null `

### Structure: ` targets `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` thickness `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` thickness2 `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` to `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` object `: A plane the extent follows when it moves: XY, XZ, YZ or a construction plane's name. A plane parallel to the sketch ends the extrude on it; a plane at a slant cuts the end along it; a plane the extrusion runs along is refused.
    - ` plane ` — [` Plane `](#input-json-schema-type-plane) (required in this object)
- ` anyOf 3 ` — ` object `: A construction point by name: the extrude ends on the plane through it, parallel to the sketch, and follows it when it moves.
    - ` construct_point ` — ` string ` (required in this object)
- ` anyOf 4 ` — ` object `: A point of another sketch, by the sketch's id or name and the point's id: the extrude ends on the plane through it, parallel to the sketch, and follows it (and its part) when it moves.
    - ` point ` — ` string ` (required in this object)
    - ` sketch ` — ` integer \| string ` (required in this object)
- ` anyOf 5 ` — ` string `: A plane's name, as \{plane: name\}.
- ` anyOf 6 ` — ` object `: A target as saved (\{"type": …\}, as timeline.inspect gives it back in \`to\_ref\`): a plane, a construction point, a sketch point or the origin.
    - ` type ` — ` enum ` (required in this object): enum: ` ["plane", "construct_point", "sketch_point", "origin"] `

### Structure: ` to2 `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` object `: A plane the second side follows when it moves: XY, XZ, YZ or a construction plane's name. A plane parallel to the sketch ends the second side on it; a plane at a slant or one the extrusion runs along is refused.
    - ` plane ` — [` Plane `](#input-json-schema-type-plane) (required in this object)
- ` anyOf 3 ` — ` object `: A construction point by name: the second side ends on the plane through it, parallel to the sketch, and follows it when it moves.
    - ` construct_point ` — ` string ` (required in this object)
- ` anyOf 4 ` — ` object `: A point of another sketch, by the sketch's id or name and the point's id: the second side ends on the plane through it, parallel to the sketch, and follows it (and its part) when it moves.
    - ` point ` — ` string ` (required in this object)
    - ` sketch ` — ` integer \| string ` (required in this object)
- ` anyOf 5 ` — ` string `: A plane's name, as \{plane: name\}.
- ` anyOf 6 ` — ` object `: A target as saved (\{"type": …\}, as timeline.inspect gives it back in \`to\_ref\`): a plane, a construction point, a sketch point or the origin.
    - ` type ` — ` enum ` (required in this object): enum: ` ["plane", "construct_point", "sketch_point", "origin"] `

### Structure: ` to_offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` to_offset2 `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` touching `

- ` anyOf 1 ` — [` Touching `](#input-json-schema-type-touching)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Direction

` string `

Which way to extrude: positive (the default), negative, or symmetric (the distance is the total thickness, split evenly around the start plane). one\_side is an alias of positive; reverse and flip of negative. Matching ignores case. enum: ` ["positive", "negative", "symmetric", "one_side", "reverse", "flip"] `


#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type DraftCorner

` string `

How a taper closes the gap its offset opens at a sharp corner of the profile. preserve\_curvature: each wall continues as itself (a line's plane, an arc's cone) until it meets its neighbour. tangent: each continues straight along its end tangent. round: an arc about the corner. Without it, a profile of lines and arcs preserves curvature and one with another curve at a corner takes tangent, and the feature's warning says so. enum: ` ["preserve_curvature", "tangent", "round"] `


#### Input JSON Schema type ExtentKeyword

` string `

"through\_all" (any case) is the same as through\_all: true, "to\_next" as to\_next: true. enum: ` ["through_all", "to_next"] `


#### Input JSON Schema type ExtrudeConvention

` string `

total\_distance (the default): a symmetric distance is the total thickness. legacy\_per\_side keeps older designs' per-side meaning. enum: ` ["total_distance", "legacy_per_side"] `


#### Input JSON Schema type ExtrudeOperation

` string `

How the extrusion combines with existing bodies: auto (cut into a body, otherwise join; new in an empty component), new, join, cut or intersect. The others are aliases. Matching ignores case, spaces, '\_' and '-' (only case for auto). enum: ` ["auto", "new", "join", "cut", "intersect", "new_body", "newbody", "new_component", "newcomponent", "union", "add", "subtract", "difference", "intersection"] `


#### Input JSON Schema type Faces

` array ` of ([` Point3 `](#input-json-schema-type-point3))

Points in mm, one on each of the coplanar faces of one body to extrude together. minItems: ` 1 `; maxItems: ` 1024 `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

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

#### Input JSON Schema type Plane

` string ` \| ` integer ` \| ` not specified ` \| ` not specified `

A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, or an explicit plane \{"origin"?, "x\_dir", "y\_dir"\} or \{"origin"?, "normal"\}: directions \[x, y, z\] (two that aren't parallel, or a normal that isn't zero; the two directions win over normal when both are points) and an origin in mm, each coordinate a number or a length expression (default: the origin).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
- ` anyOf 3 ` — ` not specified ` \| ` not specified `
    - ` origin ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3)
    - ` anyOf 1 ` — ` not specified `
        - ` x_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
        - ` y_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
    - ` anyOf 2 ` — ` not specified `
        - ` normal ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)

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

#### Input JSON Schema type ThinEnds

` string `

Which ends of a thin wall are closed: none (the default), start (the end at the sketch, with two sides the second side's end, with symmetric the low end), end (the other end) or both. Matching ignores case and surrounding spaces. enum: ` ["none", "start", "end", "both"] `


#### Input JSON Schema type ThinSide

` string `

Which side of the curves the wall lies on: center (the default), inside, outside or two\_sides. The others are aliases. Matching ignores case and surrounding spaces, and reads ' ' and '-' as '\_'. enum: ` ["center", "inside", "outside", "two_sides", "centre", "centered", "centred", "symmetric", "side1", "side_1", "side2", "side_2", "both"] `


#### Input JSON Schema type Touching

` string `

What a join makes of pieces that share no face: separate (the default) makes each piece that touches another only along an edge or at a point a body of its own and keeps pieces that touch nothing in one body; one\_body keeps every piece in one body. enum: ` ["separate", "one_body"] `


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
    "Direction3": {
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
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
    },
    "DraftCorner": {
      "description": "How a taper closes the gap its offset opens at a sharp corner of the profile. preserve_curvature: each wall continues as itself (a line's plane, an arc's cone) until it meets its neighbour. tangent: each continues straight along its end tangent. round: an arc about the corner. Without it, a profile of lines and arcs preserves curvature and one with another curve at a corner takes tangent, and the feature's warning says so.",
      "enum": [
        "preserve_curvature",
        "tangent",
        "round"
      ],
      "type": "string"
    },
    "ExtentKeyword": {
      "description": "\"through_all\" (any case) is the same as through_all: true, \"to_next\" as to_next: true.",
      "enum": [
        "through_all",
        "to_next"
      ],
      "type": "string"
    },
    "ExtrudeConvention": {
      "description": "total_distance (the default): a symmetric distance is the total thickness. legacy_per_side keeps older designs' per-side meaning.",
      "enum": [
        "total_distance",
        "legacy_per_side"
      ],
      "type": "string"
    },
    "ExtrudeOperation": {
      "description": "How the extrusion combines with existing bodies: auto (cut into a body, otherwise join; new in an empty component), new, join, cut or intersect. The others are aliases. Matching ignores case, spaces, '_' and '-' (only case for auto).",
      "enum": [
        "auto",
        "new",
        "join",
        "cut",
        "intersect",
        "new_body",
        "newbody",
        "new_component",
        "newcomponent",
        "union",
        "add",
        "subtract",
        "difference",
        "intersection"
      ],
      "type": "string"
    },
    "Faces": {
      "description": "Points in mm, one on each of the coplanar faces of one body to extrude together.",
      "items": {
        "$ref": "#/$defs/Point3"
      },
      "maxItems": 1024,
      "minItems": 1,
      "type": "array"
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
    "Plane": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        {
          "anyOf": [
            {
              "properties": {
                "x_dir": {
                  "$ref": "#/$defs/Direction3"
                },
                "y_dir": {
                  "$ref": "#/$defs/Direction3"
                }
              },
              "required": [
                "x_dir",
                "y_dir"
              ]
            },
            {
              "properties": {
                "normal": {
                  "$ref": "#/$defs/Direction3"
                }
              },
              "required": [
                "normal"
              ]
            }
          ],
          "properties": {
            "origin": {
              "$ref": "#/$defs/PointExpr3"
            }
          },
          "type": "object"
        }
      ],
      "description": "A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, or an explicit plane {\"origin\"?, \"x_dir\", \"y_dir\"} or {\"origin\"?, \"normal\"}: directions [x, y, z] (two that aren't parallel, or a normal that isn't zero; the two directions win over normal when both are points) and an origin in mm, each coordinate a number or a length expression (default: the origin)."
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
    },
    "ThinEnds": {
      "description": "Which ends of a thin wall are closed: none (the default), start (the end at the sketch, with two sides the second side's end, with symmetric the low end), end (the other end) or both. Matching ignores case and surrounding spaces.",
      "enum": [
        "none",
        "start",
        "end",
        "both"
      ],
      "type": "string"
    },
    "ThinSide": {
      "description": "Which side of the curves the wall lies on: center (the default), inside, outside or two_sides. The others are aliases. Matching ignores case and surrounding spaces, and reads ' ' and '-' as '_'.",
      "enum": [
        "center",
        "inside",
        "outside",
        "two_sides",
        "centre",
        "centered",
        "centred",
        "symmetric",
        "side1",
        "side_1",
        "side2",
        "side_2",
        "both"
      ],
      "type": "string"
    },
    "Touching": {
      "description": "What a join makes of pieces that share no face: separate (the default) makes each piece that touches another only along an edge or at a point a body of its own and keeps pieces that touch nothing in one body; one_body keeps every piece in one body.",
      "enum": [
        "separate",
        "one_body"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Extrude sketch profiles (or a planar body face) into a solid.",
  "properties": {
    "all_bodies_touched": {
      "description": "True with no `targets`: a Join or Cut takes every body it touches each time the model\nrebuilds, hidden or not, without the default a Join from a body's face stores or the\nshown bodies kept as its participants. A Cut or Intersect from a profile on the face of a\nbody in a component inside the active one still changes only the bodies of that component.",
      "type": "boolean"
    },
    "body": {
      "default": null,
      "description": "With `face`, among placed instances: the body whose placement `face` is read in (read by\nthe engine's frame mapping, before the command runs). Default: `face_body`, else the\nbody nearest the point.",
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
    "close_ends": {
      "anyOf": [
        {
          "$ref": "#/$defs/ThinEnds"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `thin`: the ends at which the space inside a closed wall is closed by a plate as\nthick as the wall. Default: none."
    },
    "component_name": {
      "default": null,
      "description": "With `new_component`: the component's name. Default: `Component1`, `Component2`…",
      "type": [
        "string",
        "null"
      ]
    },
    "convention": {
      "$ref": "#/$defs/ExtrudeConvention",
      "description": "How a symmetric distance is read. Default: total_distance."
    },
    "corner": {
      "$ref": "#/$defs/DraftCorner",
      "description": "How the taper closes a sharp corner of the profile; a rule the kernel cannot build there\nis refused."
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
      "description": "With `thin`: the curves the wall follows. Default: every drawn curve of the sketch. Not\nwith `profiles`."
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
      "description": "Which way to extrude. Default: positive."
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
      "description": "How far: the length one way; with `direction: symmetric`, the total thickness (per side\nwith `convention: legacy_per_side`); with `distance2`, the first side's length. Required\nunless `through_all`, `to` or `to_next` is given."
    },
    "distance2": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Two Sides: a second distance on the side `direction` leaves free; the first side may be\n`through_all` or `to`. With `direction: negative` the first side goes against the normal\nand `distance2` along it. A negative distance only turns its own side over."
    },
    "exact_regions": {
      "default": null,
      "description": "Each index or point pick is exactly the region it names. Without it, a pick on a drawn\nprofile that reference geometry (a face's projected outline) cuts into regions takes the\nwhole drawn profile. The dialogs send `true`: they highlight the regions they pick.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "extend_to_face": {
      "default": null,
      "description": "With `to` a face: carry the face's surface on past its edges (a plane without end; a\ncylinder, cone, sphere or torus along its surface), so a profile wider than the face, or\nover a bore in it, ends on it instead of being refused. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "extent": {
      "anyOf": [
        {
          "$ref": "#/$defs/ExtentKeyword"
        },
        {
          "type": "null"
        }
      ],
      "description": "`\"through_all\"`, the same as `through_all: true`, or `\"to_next\"`, as `to_next: true`."
    },
    "face": {
      "$ref": "#/$defs/Point3",
      "description": "A point on a planar body face to extrude instead of a sketch profile. When `face` is given,\nomit `sketch` and `profiles`."
    },
    "face_body": {
      "default": null,
      "description": "The body whose face to use, where faces of several bodies meet at `face` (or `faces`).",
      "type": [
        "string",
        "null"
      ]
    },
    "faces": {
      "$ref": "#/$defs/Faces",
      "description": "Several coplanar faces of one body to extrude together, by a point on each. Not with\n`face`, `sketch` or `profiles`."
    },
    "fixed": {
      "default": null,
      "description": "With `face` or `faces`: start on the face's plane as a fixed plane, which won't follow later\nchanges to the face (for a face whose history can't keep an attachment, such as a converted\nmesh's).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "from": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "description": "A plane the extent follows when it moves: XY, XZ, YZ or a construction plane's name. A plane parallel to the sketch ends the extrude on it; a plane at a slant cuts the end along it; a plane the extrusion runs along is refused.",
          "properties": {
            "plane": {
              "$ref": "#/$defs/Plane"
            }
          },
          "required": [
            "plane"
          ],
          "type": "object"
        },
        {
          "description": "A construction point by name: the extrude ends on the plane through it, parallel to the sketch, and follows it when it moves.",
          "properties": {
            "construct_point": {
              "type": "string"
            }
          },
          "required": [
            "construct_point"
          ],
          "type": "object"
        },
        {
          "description": "A point of another sketch, by the sketch's id or name and the point's id: the extrude ends on the plane through it, parallel to the sketch, and follows it (and its part) when it moves.",
          "properties": {
            "point": {
              "type": "string"
            },
            "sketch": {
              "type": [
                "integer",
                "string"
              ]
            }
          },
          "required": [
            "sketch",
            "point"
          ],
          "type": "object"
        },
        {
          "description": "A plane's name, as {plane: name}.",
          "type": "string"
        },
        {
          "description": "A target as saved ({\"type\": …}, as timeline.inspect gives it back in `to_ref`): a plane, a construction point, a sketch point or the origin.",
          "properties": {
            "type": {
              "enum": [
                "plane",
                "construct_point",
                "sketch_point",
                "origin"
              ]
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        }
      ],
      "description": "Start at this face or point (From Object), or at a plane or a construction point,\nfollowed when it moves. On a flat face or a plane at a slant the start follows its slope,\nand a distance moves it along the extrusion."
    },
    "keep_removed": {
      "default": null,
      "description": "A cut only: each body the cut takes material from also gives a new body of that\nmaterial, the first named `body_name`. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "new_component": {
      "default": null,
      "description": "True: as `operation: new_component`. False, in `timeline.redefine`: take the feature out\nof the component it started.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "operation": {
      "anyOf": [
        {
          "$ref": "#/$defs/ExtrudeOperation"
        },
        {
          "type": "null"
        }
      ],
      "description": "How the extrusion combines with existing bodies. Default: new."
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
      "description": "The bodies taking part; overrides the default scope."
    },
    "profile_offset": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Profile offset: every side of the profile moved by this in the sketch plane before it is\nextruded, per side (positive: outward, so a cut of a 10 mm circle with 0.2 mm makes a\n10.4 mm hole; negative: into the material). The sketch stays as drawn. Default: 0. Not for\na thin wall."
    },
    "profiles": {
      "$ref": "#/$defs/Profiles",
      "description": "Which of the sketch's profiles to extrude. Default: every drawn profile, a loop inside\nanother its hole, worked out again from the sketch on every rebuild.\nMust be omitted when `face` is given. With `thin`, the wall follows their outline (not\nwith `curves`)."
    },
    "side": {
      "anyOf": [
        {
          "$ref": "#/$defs/ThinSide"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `thin`: which side of the curves the wall lies on. Default: center."
    },
    "sketch": {
      "$ref": "#/$defs/IdOrName",
      "description": "The sketch to extrude, by id or name. Default: the active sketch, else the last one.\nMust be omitted when `face` is given."
    },
    "start_offset": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Start this far from the sketch plane, along its normal."
    },
    "symmetric_offset": {
      "default": null,
      "description": "When symmetric extrude is offset, offset both directions symmetrically away from the sketch\nplane, leaving a clearance gap between the two sides.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "taper": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Draft angle of the side walls (positive: outward, so the far end is larger along the\nextrusion direction; negative: inward, so the far end is smaller). With `direction:\nsymmetric` it drafts both halves from the start plane; with `distance2`, the first side."
    },
    "taper2": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `distance2`: the second side's draft angle, from the start plane the same way\n(positive: that side's far end is larger). Default: `taper`."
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
      "description": "Upstream features whose live created bodies take part in a join, cut or intersect."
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
      "description": "The bodies a join, cut or intersect works on. Default for a join from a body's face:\nthat body, and the body a Join To Object runs to."
    },
    "thickness": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `thin`: the wall's thickness."
    },
    "thickness2": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `thin` and `side: two_sides`: the thickness outside."
    },
    "thin": {
      "description": "A thin wall along sketch curves, or along the outline of `profiles`, instead of solid\nprofiles.",
      "type": "boolean"
    },
    "through_all": {
      "default": null,
      "description": "Extrude through everything in the way.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "through_all2": {
      "default": null,
      "description": "Two Sides: the second side runs through everything in the way instead of `distance2`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "to": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "description": "A plane the extent follows when it moves: XY, XZ, YZ or a construction plane's name. A plane parallel to the sketch ends the extrude on it; a plane at a slant cuts the end along it; a plane the extrusion runs along is refused.",
          "properties": {
            "plane": {
              "$ref": "#/$defs/Plane"
            }
          },
          "required": [
            "plane"
          ],
          "type": "object"
        },
        {
          "description": "A construction point by name: the extrude ends on the plane through it, parallel to the sketch, and follows it when it moves.",
          "properties": {
            "construct_point": {
              "type": "string"
            }
          },
          "required": [
            "construct_point"
          ],
          "type": "object"
        },
        {
          "description": "A point of another sketch, by the sketch's id or name and the point's id: the extrude ends on the plane through it, parallel to the sketch, and follows it (and its part) when it moves.",
          "properties": {
            "point": {
              "type": "string"
            },
            "sketch": {
              "type": [
                "integer",
                "string"
              ]
            }
          },
          "required": [
            "sketch",
            "point"
          ],
          "type": "object"
        },
        {
          "description": "A plane's name, as {plane: name}.",
          "type": "string"
        },
        {
          "description": "A target as saved ({\"type\": …}, as timeline.inspect gives it back in `to_ref`): a plane, a construction point, a sketch point or the origin.",
          "properties": {
            "type": {
              "enum": [
                "plane",
                "construct_point",
                "sketch_point",
                "origin"
              ]
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        }
      ],
      "description": "Extrude up to this face, vertex or point (To Object), or up to a plane or a construction\npoint, followed when it moves."
    },
    "to2": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "description": "A plane the second side follows when it moves: XY, XZ, YZ or a construction plane's name. A plane parallel to the sketch ends the second side on it; a plane at a slant or one the extrusion runs along is refused.",
          "properties": {
            "plane": {
              "$ref": "#/$defs/Plane"
            }
          },
          "required": [
            "plane"
          ],
          "type": "object"
        },
        {
          "description": "A construction point by name: the second side ends on the plane through it, parallel to the sketch, and follows it when it moves.",
          "properties": {
            "construct_point": {
              "type": "string"
            }
          },
          "required": [
            "construct_point"
          ],
          "type": "object"
        },
        {
          "description": "A point of another sketch, by the sketch's id or name and the point's id: the second side ends on the plane through it, parallel to the sketch, and follows it (and its part) when it moves.",
          "properties": {
            "point": {
              "type": "string"
            },
            "sketch": {
              "type": [
                "integer",
                "string"
              ]
            }
          },
          "required": [
            "sketch",
            "point"
          ],
          "type": "object"
        },
        {
          "description": "A plane's name, as {plane: name}.",
          "type": "string"
        },
        {
          "description": "A target as saved ({\"type\": …}, as timeline.inspect gives it back in `to_ref`): a plane, a construction point, a sketch point or the origin.",
          "properties": {
            "type": {
              "enum": [
                "plane",
                "construct_point",
                "sketch_point",
                "origin"
              ]
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        }
      ],
      "description": "Two Sides: the second side extrudes up to this vertex, point or face parallel to the\nsketch (To Object for the second side), or up to a plane parallel to the sketch or a\nconstruction point, followed when it moves, instead of `distance2`. A curved or slanted\nface or plane is not supported yet and is refused."
    },
    "to_body_apart": {
      "description": "Kept for older designs. A Join To Object joins the bodies `to` and `to2` lie on only when\nthey are among the targets (true, the default). False is the value designs saved before\nthat keep: those bodies join whatever the targets say. An edit that leaves it out keeps\nthe extrude's own. Needs a Join with `to` or `to2`.",
      "type": "boolean"
    },
    "to_next": {
      "default": null,
      "description": "To Next: each part of the profile runs on, one way as `direction` says, until it first\nmeets a solid body's material, or, where it starts inside it, until it leaves it.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "to_offset": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far past `to` to go."
    },
    "to_offset2": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far past `to2` to go."
    },
    "touching": {
      "anyOf": [
        {
          "$ref": "#/$defs/Touching"
        },
        {
          "type": "null"
        }
      ],
      "description": "For new profile bodies, one_body unites all profiles under body_name; separate\nkeeps one body per profile. For joins, controls pieces that share no face. Default: separate."
    },
    "whole_curves": {
      "default": null,
      "description": "With `thin`. Default true: the wall's offsets of one spline or ellipse on one side are one\nface. False: a face per fitted piece, as thin extrudes saved before it keep.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "ExtrudeParams",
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
distance: expr (or through_all: true, or to_next: true); to_next?: bool (To Next, or extent: to_next: each part of the profile runs on, one way as `direction` says, until it first meets a solid body's material, or, where it starts inside it, until it leaves it; a part that meets no body, or runs on past the side of a body covering only part of it, is refused; a profile partly inside a body and partly outside is refused too, except for a Cut, which cuts from the part that starts inside; a Cut that starts wholly outside every body is refused; not with to, through_all, a second side, symmetric, a taper or a thin wall); profile_offset?: expr (default 0: every side of the profile moved by this in the sketch plane before it is extruded, per side: positive outward, so a cut of a 10 mm circle with 0.2 mm makes a 10.4 mm hole, negative into the material; the sketch stays as drawn, holes of the profile move the other way, and corners stay sharp; refused where nothing of the profile is left; not with thin); taper?: angle expr (positive: outward, so the far end is larger along the extrusion direction; negative: inward, so the far end is smaller; with direction: symmetric it drafts both halves from the start plane, with distance2 the first side); taper2?: angle expr (with distance2: the second side's taper, drafted from the start plane the same way; default: taper; a second side through_all2 or to2 takes no taper yet, refused); corner?: preserve_curvature|tangent|round (how a taper closes a sharp corner its offset opens: each wall continues as itself, a line's plane or an arc's cone, until it meets its neighbour; each continues straight along its end tangent; or an arc about the corner. Without it, each profile preserves curvature where every curve is a line or an arc and takes tangent where another curve has a corner, and the feature's warning says so; a corner rule given is kept, and refused where the kernel cannot build it); sketch?: id|name (default: active or last sketch); profiles?: all | [index] | [{curves: [ids]}] (the profile whose outer loop is made of exactly these curves, or pieces of them; found again on every recompute, so it follows parameter changes; islands inside are its holes; an error when no profile or several match) | [{point:[x,y]}] (index and point picks are stored by their curves when that finds the same profile; a pick on a drawn profile that reference geometry, such as the projected outline of the face the sketch is on, cuts into regions takes the whole drawn profile); exact_regions?: bool (each index or point pick is exactly the region it names, as the dialogs send); default: every drawn profile, except that a loop inside another is its hole and a loop inside that hole is material again, and a region that closed loops crossing each other shut off but none of them holds is left out; face?: [x,y,z] (extrude a planar body face instead of a sketch profile; refused with sketch or profiles); faces?: [[x,y,z],…] (coplanar faces of one body); face_body?: name (whose face, where faces of several bodies meet at the point); fixed?: true (with face or faces: start on the face's plane as a fixed plane, which won't follow later changes to the face; for a face whose history can't keep an attachment, such as a converted mesh's); direction?: positive|negative|symmetric (distance is total thickness, split evenly around the start plane); convention?: total_distance|legacy_per_side (how a symmetric distance is read; default total_distance, split evenly around the start plane; legacy_per_side: the distance on each side, as older symmetric extrudes keep); distance2?: expr (Two Sides: a second distance on the side direction leaves free, the first side may be through_all or to; with direction: negative the first side goes against the normal and distance2 along it; a negative distance only turns its own side over); through_all2?: bool (Two Sides: the second side runs through all, instead of distance2); to2?: [x,y,z] (Two Sides: the second side ends at that vertex, point or face parallel to the sketch, instead of distance2; a curved or slanted face is not supported yet and is refused), or a plane parallel to the sketch or a construction point the second side follows when it moves, as for `to` (a plane at a slant is refused), with to_offset2?: expr (past it); start_offset?: expr (along the sketch normal, also with direction: negative); symmetric_offset?: bool (with direction: symmetric and start_offset: offset both sides symmetrically away from the sketch plane, leaving a clearance gap); to?: [x,y,z] (To Object: a face, vertex or point; to_offset?: expr past it; extend_to_face?: bool, default false: carry the To face's surface on past its edges (a plane without end; a cylinder, cone, sphere or torus along its surface) so a profile wider than the face, or over a bore in it, ends on it instead of being refused; refused where that surface never crosses the extrusion's path over part of the profile, and not with a taper), or a plane or point the extrude follows when it moves: {plane: XY|name} or a plane's name (parallel to the sketch: ends on it; at a slant: the end is cut along it; along the extrusion: refused), {construct_point: name} or a point of another sketch {sketch, point} (ends on the plane through it, parallel to the sketch); to_body_apart?: bool (kept for older designs: a Join To Object joins the bodies `to` and the second side's `to2` lie on only when they are among the targets; false, which designs saved before that keep, joins them whatever the targets say; an edit that leaves it out keeps the extrude's own); from?: [x,y,z] (From Object: start at that face or point; on a flat face at a slant the start follows the face, and a distance moves it along the extrusion), or a plane or point it follows, as for `to`; operation?: new|join|cut|intersect|auto|new_component (auto: cut into a body, otherwise join existing solids; new in an empty component. new_component: new bodies in a new component under the active one, which stays active; the feature belongs to that component); component_name?: string (with new_component: the component's name; default Component1, Component2…); new_component?: bool (true: as operation new_component; false, in timeline.redefine: take the feature out of the component it started); touching?: separate|one_body (for new extrude, revolve, or sweep bodies, one_body unites all profiles under body_name; separate keeps one body per profile. For joins: separate, the default, makes each piece that touches another only along an edge or at a point a body of its own and keeps pieces that touch nothing in one body; one_body keeps every piece in one body); keep_removed?: bool (a cut only: each body the cut takes material from also gives a new body of that material, the first named body_name; default false); targets?: [body] (Join from a face, or from a sketch on a body's face, defaults to that face's body and, To Object, the body `to` lies on; explicit targets or participants override); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab); all_bodies_touched?: bool (the window's All. True with no targets: a Join, Cut or Intersect takes no default of the command's own, such as the body a profile's face is on or only the shown bodies, and changes every body it touches at each rebuild, hidden or not; a command with no such default works as without it); with all_bodies_touched, a Cut or Intersect from a profile on the face of a body in a component inside the active one still changes only the bodies of that component; thin?: true (Thin: a wall along sketch curves instead of the profiles) with curves?: [curve ids] (open chains and closed loops, joined where they meet end to end; default: every drawn curve of the sketch) or profiles (the wall follows their outline, outer and holes, only the pieces of the curves that bound them; not with curves), thickness: expr, side?: center|inside|outside|two_sides (a closed loop's inside is the area it encloses, an open chain's the side it bends toward, a straight line's the left of its first curve as drawn; default center), thickness2?: expr (two_sides: the thickness outside), whole_curves?: bool (default true: the wall's offsets of one spline or ellipse on one side are one face; false: a face per fitted piece, as thin extrudes saved before it keep), close_ends?: none|start|end|both (default none: the space inside a closed wall is open at both ends; start, end or both close it there with a plate as thick as the wall: start is the end at the sketch, with two sides the second side's end, with symmetric the low end, and end is the other one; not with a taper, To Next, symmetric_offset or an end on a slanted or curved face); corners are mitred, crossing walls are one
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "extrude",
  "id": "solid.extrude",
  "label": "Extrude",
  "panel": "CREATE",
  "params": "distance: expr (or through_all: true, or to_next: true); to_next?: bool (To Next, or extent: to_next: each part of the profile runs on, one way as `direction` says, until it first meets a solid body's material, or, where it starts inside it, until it leaves it; a part that meets no body, or runs on past the side of a body covering only part of it, is refused; a profile partly inside a body and partly outside is refused too, except for a Cut, which cuts from the part that starts inside; a Cut that starts wholly outside every body is refused; not with to, through_all, a second side, symmetric, a taper or a thin wall); profile_offset?: expr (default 0: every side of the profile moved by this in the sketch plane before it is extruded, per side: positive outward, so a cut of a 10 mm circle with 0.2 mm makes a 10.4 mm hole, negative into the material; the sketch stays as drawn, holes of the profile move the other way, and corners stay sharp; refused where nothing of the profile is left; not with thin); taper?: angle expr (positive: outward, so the far end is larger along the extrusion direction; negative: inward, so the far end is smaller; with direction: symmetric it drafts both halves from the start plane, with distance2 the first side); taper2?: angle expr (with distance2: the second side's taper, drafted from the start plane the same way; default: taper; a second side through_all2 or to2 takes no taper yet, refused); corner?: preserve_curvature|tangent|round (how a taper closes a sharp corner its offset opens: each wall continues as itself, a line's plane or an arc's cone, until it meets its neighbour; each continues straight along its end tangent; or an arc about the corner. Without it, each profile preserves curvature where every curve is a line or an arc and takes tangent where another curve has a corner, and the feature's warning says so; a corner rule given is kept, and refused where the kernel cannot build it); sketch?: id|name (default: active or last sketch); profiles?: all | [index] | [{curves: [ids]}] (the profile whose outer loop is made of exactly these curves, or pieces of them; found again on every recompute, so it follows parameter changes; islands inside are its holes; an error when no profile or several match) | [{point:[x,y]}] (index and point picks are stored by their curves when that finds the same profile; a pick on a drawn profile that reference geometry, such as the projected outline of the face the sketch is on, cuts into regions takes the whole drawn profile); exact_regions?: bool (each index or point pick is exactly the region it names, as the dialogs send); default: every drawn profile, except that a loop inside another is its hole and a loop inside that hole is material again, and a region that closed loops crossing each other shut off but none of them holds is left out; face?: [x,y,z] (extrude a planar body face instead of a sketch profile; refused with sketch or profiles); faces?: [[x,y,z],…] (coplanar faces of one body); face_body?: name (whose face, where faces of several bodies meet at the point); fixed?: true (with face or faces: start on the face's plane as a fixed plane, which won't follow later changes to the face; for a face whose history can't keep an attachment, such as a converted mesh's); direction?: positive|negative|symmetric (distance is total thickness, split evenly around the start plane); convention?: total_distance|legacy_per_side (how a symmetric distance is read; default total_distance, split evenly around the start plane; legacy_per_side: the distance on each side, as older symmetric extrudes keep); distance2?: expr (Two Sides: a second distance on the side direction leaves free, the first side may be through_all or to; with direction: negative the first side goes against the normal and distance2 along it; a negative distance only turns its own side over); through_all2?: bool (Two Sides: the second side runs through all, instead of distance2); to2?: [x,y,z] (Two Sides: the second side ends at that vertex, point or face parallel to the sketch, instead of distance2; a curved or slanted face is not supported yet and is refused), or a plane parallel to the sketch or a construction point the second side follows when it moves, as for `to` (a plane at a slant is refused), with to_offset2?: expr (past it); start_offset?: expr (along the sketch normal, also with direction: negative); symmetric_offset?: bool (with direction: symmetric and start_offset: offset both sides symmetrically away from the sketch plane, leaving a clearance gap); to?: [x,y,z] (To Object: a face, vertex or point; to_offset?: expr past it; extend_to_face?: bool, default false: carry the To face's surface on past its edges (a plane without end; a cylinder, cone, sphere or torus along its surface) so a profile wider than the face, or over a bore in it, ends on it instead of being refused; refused where that surface never crosses the extrusion's path over part of the profile, and not with a taper), or a plane or point the extrude follows when it moves: {plane: XY|name} or a plane's name (parallel to the sketch: ends on it; at a slant: the end is cut along it; along the extrusion: refused), {construct_point: name} or a point of another sketch {sketch, point} (ends on the plane through it, parallel to the sketch); to_body_apart?: bool (kept for older designs: a Join To Object joins the bodies `to` and the second side's `to2` lie on only when they are among the targets; false, which designs saved before that keep, joins them whatever the targets say; an edit that leaves it out keeps the extrude's own); from?: [x,y,z] (From Object: start at that face or point; on a flat face at a slant the start follows the face, and a distance moves it along the extrusion), or a plane or point it follows, as for `to`; operation?: new|join|cut|intersect|auto|new_component (auto: cut into a body, otherwise join existing solids; new in an empty component. new_component: new bodies in a new component under the active one, which stays active; the feature belongs to that component); component_name?: string (with new_component: the component's name; default Component1, Component2…); new_component?: bool (true: as operation new_component; false, in timeline.redefine: take the feature out of the component it started); touching?: separate|one_body (for new extrude, revolve, or sweep bodies, one_body unites all profiles under body_name; separate keeps one body per profile. For joins: separate, the default, makes each piece that touches another only along an edge or at a point a body of its own and keeps pieces that touch nothing in one body; one_body keeps every piece in one body); keep_removed?: bool (a cut only: each body the cut takes material from also gives a new body of that material, the first named body_name; default false); targets?: [body] (Join from a face, or from a sketch on a body's face, defaults to that face's body and, To Object, the body `to` lies on; explicit targets or participants override); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab); all_bodies_touched?: bool (the window's All. True with no targets: a Join, Cut or Intersect takes no default of the command's own, such as the body a profile's face is on or only the shown bodies, and changes every body it touches at each rebuild, hidden or not; a command with no such default works as without it); with all_bodies_touched, a Cut or Intersect from a profile on the face of a body in a component inside the active one still changes only the bodies of that component; thin?: true (Thin: a wall along sketch curves instead of the profiles) with curves?: [curve ids] (open chains and closed loops, joined where they meet end to end; default: every drawn curve of the sketch) or profiles (the wall follows their outline, outer and holes, only the pieces of the curves that bound them; not with curves), thickness: expr, side?: center|inside|outside|two_sides (a closed loop's inside is the area it encloses, an open chain's the side it bends toward, a straight line's the left of its first curve as drawn; default center), thickness2?: expr (two_sides: the thickness outside), whole_curves?: bool (default true: the wall's offsets of one spline or ellipse on one side are one face; false: a face per fitted piece, as thin extrudes saved before it keep), close_ends?: none|start|end|both (default none: the space inside a closed wall is open at both ends; start, end or both close it there with a plate as thick as the wall: start is the end at the sketch, with two sides the second side's end, with symmetric the low end, and end is the other one; not with a taper, To Next, symmetric_offset or an end on a slanted or curved face); corners are mitred, crossing walls are one",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": false,
      "label": "Extrude",
      "tab": "Model"
    }
  ],
  "shortcut": "E",
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified, output: modified |
| 0.57.0 | metadata changed | input: modified, output: modified |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | metadata changed | input: modified |
| 0.53.0 | metadata changed | input: modified |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | metadata changed | input: modified |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | metadata changed | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
