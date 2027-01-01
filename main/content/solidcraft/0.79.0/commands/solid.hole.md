{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "solid.hole",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/solid.hole.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/solid.hole.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/solid.hole.json)

## Input JSON Schema

Drill holes: one at a point on a face of a body (\`position\`), or one at each point of a sketch (\`sketch\`, with \`points\` or all of them). A hole is simple, drilled (with a drill point), counterbored or countersunk, through all or to a depth or an object, sized by \`diameter\`, by a tapped \`thread\` (drilled with the thread service's drill) or by a bolt's \`clearance\` (ISO 273), optionally with a recess sized to a screw's \`head\`. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` allowance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` string ` \| ` null ` | No | A print allowance added to the diameter the hole has without it (\`diameter\`, the \`clearance\` bolt's ISO 273 size or the \`thread\`'s drill), negative to drill smaller; kept as given, so the hole follows its parameters while it keeps its standard. A recess \`head\` sizes grows by it too; one given keeps its size. Not with \`modeled\`. Blank text is the same as left out. Default: none. |  |
| ` body ` | ` string \| null ` | No | The body the position was picked on: the point is read in that body's frame (a moved component's). With no \`targets\` or \`participants\` it is the only body drilled; when either is given it must be among them (or \`\["\*"\]\`). \`target\_features\` count like \`targets\`: the bodies they make are among those named. A name that no body has is refused. | default: ` null ` |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` bridge ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Counterbore only: two 3D-printing bridge layers this thick below its floor, a slot along X then a square (e.g. 0.2 mm). |  |
| ` cb_depth ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Counterbore: its depth, measured from where \`depth\` is. Required with \`type: counterbore\` unless \`head\` sizes it. |  |
| ` cb_diameter ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Counterbore: its diameter. Required with \`type: counterbore\` unless \`head\` sizes it. |  |
| ` clearance ` | ` string \| null ` | No | A clearance hole for a metric bolt size, \`M1.6\` to \`M64\` (or with its pitch, \`M4x0.7\`), its diameter from ISO 273 for \`fit\`; or a text parameter or words expression that comes to one, which the hole follows. Ignored for the size when \`diameter\` is given. | default: ` null ` |
| ` cs_angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` string ` \| ` null ` | No | Countersink: the cone's included angle. Default: 90 deg. Blank text is the same as left out. |  |
| ` cs_diameter ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Countersink: its diameter at the face. Required with \`type: countersink\` unless \`head\` sizes it. |  |
| ` depth ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` string ` \| ` null ` | No | How deep, measured from the face the hole enters (for a sketch point inside a body, from the sketch plane), or with \`measure\_from: "position"\` from \`position\` along the axis. Default: through all. Blank text is the same as left out. |  |
| ` diameter ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` string ` \| ` null ` | No | The drill's diameter. Required unless \`thread\` (the thread service's drill) or \`clearance\` (ISO 273) sizes it; with either, another drill the thread or the fit takes. Blank text is the same as left out. |  |
| ` direction ` | [` HoleDirection `](#input-json-schema-type-holedirection) \| ` null ` | No |  |  |
| ` ease_out ` | [` ThreadRunout `](#input-json-schema-type-threadrunout) \| ` null ` | No | Needs \`modeled\`: the thread's inner end, towards the bottom, fades out over this length (standard 2.5 pitches, short 1.25 pitches, ISO 3508). 0 or left out: the groove stops square. |  |
| ` far ` | ` string ` \| ` object ` \| ` null ` | No | A seat on the far side, cut into the face where the hole comes out of the part for the last time along its axis: \{type: counterbore, cb\_diameter, cb\_depth\}, \{type: countersink, cs\_diameter, cs\_angle? (default 90 deg)\}, or "same" for the hole's own counterbore or countersink. Needs through all, or a \`depth\` or \`to\` that ends on that face. | default: ` null ` |
| ` fit ` | ` string \| null ` | No | With \`clearance\`: close, normal or loose (ISO 273; fine, medium and coarse are older names for them), any case. Default: normal. | default: ` null ` |
| ` flip ` | ` boolean \| null ` | No | Sketch points: drill to the other side of the sketch. Default: false. | default: ` null ` |
| ` from_position ` | ` boolean \| null ` | No | True: start the hole at \`position\` itself, measuring its depths from there, with no run-on above it. Needs \`direction\`, a numeric or expression \`position\` (no sketch points, no \`references\`) and no \`to\`; refused when \`position\` is already on a face. Default: false. | default: ` null ` |
| ` hand ` | ` string \| null ` | No | Needs \`thread\`: the tapped thread's hand, right or left. Default: right. | default: ` null `; enum: ` ["right", "left", null] ` |
| ` head ` | ` string \| null ` | No | With \`clearance\`: the recess the screw's head sits in. \`ISO 4762\` (socket head) and \`ISO 7380-1\` (button head) make a counterbore (so \`type\` defaults to counterbore), its diameter the head's dk plus \`head\_gap\` each side, its depth the head's k plus \`head\_gap\`. \`ISO 10642\` (countersunk head) makes a 90° countersink (unless \`cs\_angle\` is given), its diameter the head's dk plus \`head\_gap\` each side. A \`cb\_diameter\`, \`cb\_depth\` or \`cs\_diameter\` given keeps its value. | default: ` null ` |
| ` head_clearance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Countersink only: a cylindrical access pocket above the cone, this deep from where the hole starts (e.g. 1 mm), 0 or more. |  |
| ` head_gap ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | With \`head\`: the room left each side of the head and below it, 0 up to the head's diameter. An expression with parameters is kept, so the recess follows them. Default: 0.5 mm. |  |
| ` measure_from ` | ` string \| null ` | No | Where \`depth\` and \`cb\_depth\` start: entry\_face, the face the hole enters; or position, \`position\` itself along the axis, which may then lie above the face (the depths reach that much less far into the material) or inside the body (that much further), with \`direction\` given for a position off every face. A depth that would end at or above the entry face is refused; \`thread\_depth\` still counts from the wall's entry. Not with \`references\`. Default: entry\_face. | default: ` null `; enum: ` ["entry_face", "position", null] ` |
| ` mirror_outward ` | ` boolean \| null ` | No | A direction that leaves the face the hole starts on is mirrored into it, as designs saved before an explicit direction was kept drilled. Set on those holes, so they stay as they were when edited. Default: false. | default: ` null ` |
| ` modeled ` | ` boolean \| null ` | No | Needs \`thread\`: cut the tapped thread into the wall, as \`solid.thread\`'s modelled thread, the hole drilled at the thread's minor diameter. False: a cosmetic thread, listed only. Default: false. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` old_surface_start ` | ` boolean \| null ` | No | Sketch points: a point inside a body starts its hole at the body's surface whatever plane the sketch lies on, as designs saved before #11538 drilled. Set on those holes, so they stay as they were when edited. Default: false. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` points ` | [` StringList `](#input-json-schema-type-stringlist) | No | With \`sketch\`: the ids of the sketch points to drill at, 1 to 10 000 of them. Default: every standalone point and circle centre of the sketch. |  |
| ` position ` | [` HolePosition `](#input-json-schema-type-holeposition) | No |  |  |
| ` references ` | ` array \| null ` | No | Up to two straight edges of the hole's face, each \`\{edge: \[x, y, z\], distance\}\`: the centre goes that far from each edge's line, in the face's plane, and follows the edges. Or one circle or arc edge, \`\{circle: \[x, y, z\], offset?: \[x, y\]\}\` (lengths): the centre goes on the circle's centre, put on the hole's face, moved by the offset square to the circle's axis (X along world X projected, else world Y), and follows the edge. With a numeric \`position\` only, not with \`measure\_from: "position"\`. An edge or circle picked before a change that moved it goes by its name: \`\{point: \[x, y, z\], edge: name, body: name\}\`. | default: ` null ` |
| ` series ` | ` string \| null ` | No | Needs \`thread\`: the series the tapped thread is of, by its key (iso\_metric\_coarse, iso\_metric\_fine, mj, unc, unf, unef, un\_constant\_pitch, uns, unj, npt, nptf, npsm, npsl, npsh, bspp\_g, bspt\_r, pg, acme, stub\_acme, trapezoidal, square, buttress\_metric, buttress\_inch, whitworth\_bsw, whitworth\_bsf, ba, knuckle, sti\_inch, sti\_metric, camera\_filter, custom) or the catalogue's name for it (\`UNC\`, \`Whitworth BSW\`, \`Custom\`); matching ignores case and surrounding spaces. The designation must name a thread of it. Blank text is the same as left out. | default: ` null ` |
| ` single ` | ` boolean \| null ` | No | With one sketch point and no \`flip\`: a Single hole that follows the point, drilled into the face there rather than square to the sketch. With a \`position\` on a face too, the point may lie off that face (a sketch on another plane, a projected circle centre): the hole goes where the point, moved along the face's normal (or \`direction\`), meets the face, and follows both the point and the face. Default: false. | default: ` null ` |
| ` sketch ` | [` IdOrName `](#input-json-schema-type-idorname) | No | The sketch whose points the holes go at, by id or name: one hole at each point, square to the sketch, into the material on whichever side of its plane it is. With no \`points\`, every standalone point and circle centre of the sketch (not line or arc ends, not the origin). |  |
| ` target_features ` | [` FeatureRefList `](#input-json-schema-type-featurereflist) \| ` null ` | No | Upstream features whose live created or modified bodies are dynamically drilled alongside \`targets\`. |  |
| ` targets ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to drill, as \`participants\` (which wins when both are given); \`\["\*"\]\` every body. Default: \`body\` when given; else, for holes at the points of a sketch on a body's face, that body; else the bodies at \`position\` (the shown ones while some are hidden). |  |
| ` thread ` | ` string \| null ` | No | A tapped hole: the thread's designation as the thread service reads it, of any of its series ("M6", "M7x0.9", "1/4-20 UNC", "G 1/4", "Rp 1/4", "1/4-18 NPT", "Tr20x4", or a custom "Custom 10x1.5x60"), or a text parameter or expression that comes to one. It has an internal side. Drilled with the service's drill unless \`diameter\` or \`clearance\` is given. Cosmetic unless \`modeled\`. Blank text is the same as left out. | default: ` null ` |
| ` thread_class ` | ` string \| null ` | No | Needs \`thread\`: the tapped thread's tolerance class, one of the internal classes the thread service gives it (6H, 2B, ...); a G or Rp hole takes \`internal\`, the one tolerance its standard gives it, with no class letter. Saved for drawings, it bounds a \`diameter\` given and, with \`modeled\`, sets the size the thread is made at, the middle of the class. Blank text is none. | default: ` null ` |
| ` thread_depth ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Needs \`thread\`: how deep the thread goes, a positive length independent of the drill's depth. Default: the whole useful cylindrical wall. |  |
| ` tip_angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` string ` \| ` null ` | No | The drill point's angle, more than 0.115° and at most 180° (180° is a flat bottom). On a simple hole with a \`depth\` it makes a drilled one. Default for \`type: drilled\`: 118 deg. Blank text is the same as left out. |  |
| ` to ` | [` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` object ` \| ` object ` \| ` string ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` | No |  |  |
| ` type ` | ` string \| null ` | No | simple; drilled (with a drill point, \`tip\_angle\`); counterbore (\`cb\_diameter\`, \`cb\_depth\`, \`bridge\`); countersink (\`cs\_diameter\`, \`cs\_angle\`, \`head\_clearance\`). Default: counterbore or countersink as \`head\` needs, else simple. | default: ` null `; enum: ` ["simple", "drilled", "counterbore", "countersink", null] ` |


### Structure: ` allowance `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` string `: pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `
- ` anyOf 3 ` — ` null `

### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` bridge `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` cb_depth `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` cb_diameter `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` cs_angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` string `: pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `
- ` anyOf 3 ` — ` null `

### Structure: ` cs_diameter `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` depth `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` string `: pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `
- ` anyOf 3 ` — ` null `

### Structure: ` diameter `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` string `: pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `
- ` anyOf 3 ` — ` null `

### Structure: ` direction `

- ` anyOf 1 ` — [` HoleDirection `](#input-json-schema-type-holedirection)
- ` anyOf 2 ` — ` null `

### Structure: ` ease_out `

- ` anyOf 1 ` — [` ThreadRunout `](#input-json-schema-type-threadrunout)
- ` anyOf 2 ` — ` null `

### Structure: ` far `

- ` anyOf 1 ` — ` string `: enum: ` ["same"] `
- ` anyOf 2 ` — ` object `
    - ` cb_depth ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` cb_diameter ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` cs_angle ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
    - ` cs_diameter ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` type ` — ` string ` (required in this object): enum: ` ["counterbore", "countersink"] `
- ` anyOf 3 ` — ` null `

### Structure: ` head_clearance `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` head_gap `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` references `

- ` Array item ` — ` any `

### Structure: ` target_features `

- ` anyOf 1 ` — [` FeatureRefList `](#input-json-schema-type-featurereflist)
- ` anyOf 2 ` — ` null `

### Structure: ` targets `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` thread_depth `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` tip_angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` string `: pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `
- ` anyOf 3 ` — ` null `

### Structure: ` to `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` object ` \| ` object ` \| ` string ` \| ` object `
    - ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
    - ` anyOf 2 ` — ` object `: A plane the hole follows when it moves: XY, XZ, YZ or a construction plane's name. The hole is drilled to where its axis meets the plane; a plane the hole runs along is refused.
        - ` plane ` — [` Plane `](#input-json-schema-type-plane) (required in this object)
    - ` anyOf 3 ` — ` object `: A construction point by name: the hole is drilled level with it, along its axis, and follows it when it moves.
        - ` construct_point ` — ` string ` (required in this object)
    - ` anyOf 4 ` — ` object `: A point of another sketch, by the sketch's id or name and the point's id: the hole is drilled level with it, along its axis, and follows it when it moves.
        - ` point ` — ` string ` (required in this object)
        - ` sketch ` — ` integer \| string ` (required in this object)
    - ` anyOf 5 ` — ` string `: A plane's name, as \{plane: name\}.
    - ` anyOf 6 ` — ` object `: A target as saved (\{"type": …\}, as timeline.inspect gives it back in \`to\_ref\`): a plane, a construction point, a sketch point or the origin.
        - ` type ` — ` enum ` (required in this object): enum: ` ["plane", "construct_point", "sketch_point", "origin"] `
- ` anyOf 2 ` — ` object `: A place picked before a change of the design that moved what it lies on, by that one's name (as \`model.faces\` lists a face) and its body's: the place goes with it.
    - ` body ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
    - ` face ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 3 ` — ` object `: A place picked before a change of the design that moved what it lies on, by that one's name (as \`model.faces\` lists a face) and its body's: the place goes with it.
    - ` body ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
    - ` edge ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 4 ` — ` object `: A place picked before a change of the design that moved what it lies on, by that one's name (as \`model.faces\` lists a face) and its body's: the place goes with it.
    - ` body ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
    - ` vertex ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type FeatureRefList

` integer \| string ` \| ` array ` of (` integer \| string `)

Upstream feature(s), by id or name, whose live created bodies are dynamically selected.

- ` anyOf 1 ` — ` integer \| string `: A feature by id (a whole number) or by name. minimum: ` 0 `
- ` anyOf 2 ` — ` array ` of (` integer \| string `): minItems: ` 0 `; maxItems: ` 10000 `
    - ` Array item ` — ` integer \| string `: A feature by id (a whole number) or by name. minimum: ` 0 `

#### Input JSON Schema type HoleDirection

` array ` of (` number ` \| [` NumberExpr `](#input-json-schema-type-numberexpr)) \| ` object `

The way the hole is drilled: a non-zero \[x, y, z\] (or \{"x", "y", "z"\}), each a number or an expression with no unit such as "-sin(t)", which the hole follows as the parameters change. Default: into the face, against its outward normal (where faces of several bodies meet there, the face of a body in \`targets\`). One that leaves the face is kept: the hole removes nothing and says so. Ignored with sketch points unless \`single\`.

- ` anyOf 1 ` — ` array ` of (` number ` \| [` NumberExpr `](#input-json-schema-type-numberexpr)): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number ` \| [` NumberExpr `](#input-json-schema-type-numberexpr)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` \| [` NumberExpr `](#input-json-schema-type-numberexpr) (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
    - ` y ` — ` number ` \| [` NumberExpr `](#input-json-schema-type-numberexpr) (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
    - ` z ` — ` number ` \| [` NumberExpr `](#input-json-schema-type-numberexpr) (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)

#### Input JSON Schema type HolePosition

` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| ` object ` \| ` object `

Where the hole starts, in mm: a point on a face of a body, as \[x, y, z\] of numbers or length expressions the hole follows (or \{"x", "y", "z"\} of numbers). The hole starts at that face and its depths are measured from it; material above it is left standing. A point off the part with a \`direction\` and a \`depth\` or \`to\` moves along the direction to the first face it meets (the reply's \`note\` says how far); a point on no face is otherwise refused. A place picked before a change of the design that moved its face goes by the face's name, \{"point", "face", "body"\}: the hole starts straight across from it on the face as it is now. Required unless \`sketch\` gives the points.

- ` anyOf 1 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 3 ` — ` object `: A place picked before a change of the design that moved what it lies on, by that one's name (as \`model.faces\` lists a face) and its body's: the place goes with it.
    - ` body ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
    - ` face ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)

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

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type ThreadRunout

` string ` \| [` LengthExpr `](#input-json-schema-type-lengthexpr)

Modelled threads: the inner end, away from where the thread starts, fades out over this length (it may be shorter than a turn), its section moving out of the material as it turns. standard is 2.5 pitches and short 1.25 pitches (ISO 3508). It lies past the full-form length, up to a shoulder's clearance; at a free end it lies inside the face. 0 or left out: the groove stops square, ending in its own profile. The start never fades: it runs off its free end, plain or chamfered (\`tip\`).

- ` anyOf 1 ` — ` string `: enum: ` ["standard", "short"] `
- ` anyOf 2 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)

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
    "HoleDirection": {
      "anyOf": [
        {
          "items": {
            "anyOf": [
              {
                "type": "number"
              },
              {
                "$ref": "#/$defs/NumberExpr"
              }
            ]
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "$ref": "#/$defs/NumberExpr"
                }
              ]
            },
            "y": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "$ref": "#/$defs/NumberExpr"
                }
              ]
            },
            "z": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "$ref": "#/$defs/NumberExpr"
                }
              ]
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
      "description": "The way the hole is drilled: a non-zero [x, y, z] (or {\"x\", \"y\", \"z\"}), each a number or an expression with no unit such as \"-sin(t)\", which the hole follows as the parameters change. Default: into the face, against its outward normal (where faces of several bodies meet there, the face of a body in `targets`). One that leaves the face is kept: the hole removes nothing and says so. Ignored with sketch points unless `single`."
    },
    "HolePosition": {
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
        },
        {
          "additionalProperties": false,
          "description": "A place picked before a change of the design that moved what it lies on, by that one's name (as `model.faces` lists a face) and its body's: the place goes with it.",
          "properties": {
            "body": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            },
            "face": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            },
            "point": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "point",
            "face",
            "body"
          ],
          "type": "object"
        }
      ],
      "description": "Where the hole starts, in mm: a point on a face of a body, as [x, y, z] of numbers or length expressions the hole follows (or {\"x\", \"y\", \"z\"} of numbers). The hole starts at that face and its depths are measured from it; material above it is left standing. A point off the part with a `direction` and a `depth` or `to` moves along the direction to the first face it meets (the reply's `note` says how far); a point on no face is otherwise refused. A place picked before a change of the design that moved its face goes by the face's name, {\"point\", \"face\", \"body\"}: the hole starts straight across from it on the face as it is now. Required unless `sketch` gives the points."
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
    "ThreadRunout": {
      "anyOf": [
        {
          "enum": [
            "standard",
            "short"
          ],
          "type": "string"
        },
        {
          "$ref": "#/$defs/LengthExpr"
        }
      ],
      "description": "Modelled threads: the inner end, away from where the thread starts, fades out over this length (it may be shorter than a turn), its section moving out of the material as it turns. standard is 2.5 pitches and short 1.25 pitches (ISO 3508). It lies past the full-form length, up to a shoulder's clearance; at a free end it lies inside the face. 0 or left out: the groove stops square, ending in its own profile. The start never fades: it runs off its free end, plain or chamfered (`tip`)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Drill holes: one at a point on a face of a body (`position`), or one at each point of a sketch\n(`sketch`, with `points` or all of them). A hole is simple, drilled (with a drill point),\ncounterbored or countersunk, through all or to a depth or an object, sized by `diameter`, by a\ntapped `thread` (drilled with the thread service's drill) or by a bolt's `clearance` (ISO 273),\noptionally with a recess sized to a screw's `head`. One undo step.",
  "properties": {
    "allowance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "description": "A print allowance added to the diameter the hole has without it (`diameter`, the\n`clearance` bolt's ISO 273 size or the `thread`'s drill), negative to drill smaller; kept as\ngiven, so the hole follows its parameters while it keeps its standard. A recess `head` sizes\ngrows by it too; one given keeps its size. Not with `modeled`. Blank text is the same as\nleft out. Default: none."
    },
    "body": {
      "default": null,
      "description": "The body the position was picked on: the point is read in that body's frame (a moved\ncomponent's). With no `targets` or `participants` it is the only body drilled; when either\nis given it must be among them (or `[\"*\"]`). `target_features` count like `targets`: the\nbodies they make are among those named. A name that no body has is refused.",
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
    "bridge": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Counterbore only: two 3D-printing bridge layers this thick below its floor, a slot along X\nthen a square (e.g. 0.2 mm)."
    },
    "cb_depth": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Counterbore: its depth, measured from where `depth` is. Required with `type: counterbore`\nunless `head` sizes it."
    },
    "cb_diameter": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Counterbore: its diameter. Required with `type: counterbore` unless `head` sizes it."
    },
    "clearance": {
      "default": null,
      "description": "A clearance hole for a metric bolt size, `M1.6` to `M64` (or with its pitch, `M4x0.7`), its\ndiameter from ISO 273 for `fit`; or a text parameter or words expression that comes to one,\nwhich the hole follows. Ignored for the size when `diameter` is given.",
      "type": [
        "string",
        "null"
      ]
    },
    "cs_angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "description": "Countersink: the cone's included angle. Default: 90 deg. Blank text is the same as left\nout."
    },
    "cs_diameter": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Countersink: its diameter at the face. Required with `type: countersink` unless `head`\nsizes it."
    },
    "depth": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "description": "How deep, measured from the face the hole enters (for a sketch point inside a body, from\nthe sketch plane), or with `measure_from: \"position\"` from `position` along the axis.\nDefault: through all. Blank text is the same as left out."
    },
    "diameter": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "description": "The drill's diameter. Required unless `thread` (the thread service's drill) or `clearance`\n(ISO 273) sizes it; with either, another drill the thread or the fit takes. Blank text is\nthe same as left out."
    },
    "direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/HoleDirection"
        },
        {
          "type": "null"
        }
      ]
    },
    "ease_out": {
      "anyOf": [
        {
          "$ref": "#/$defs/ThreadRunout"
        },
        {
          "type": "null"
        }
      ],
      "description": "Needs `modeled`: the thread's inner end, towards the bottom, fades out over this length\n(standard 2.5 pitches, short 1.25 pitches, ISO 3508). 0 or left out: the groove stops\nsquare."
    },
    "far": {
      "anyOf": [
        {
          "enum": [
            "same"
          ],
          "type": "string"
        },
        {
          "properties": {
            "cb_depth": {
              "$ref": "#/$defs/LengthExpr"
            },
            "cb_diameter": {
              "$ref": "#/$defs/LengthExpr"
            },
            "cs_angle": {
              "$ref": "#/$defs/AngleExpr"
            },
            "cs_diameter": {
              "$ref": "#/$defs/LengthExpr"
            },
            "type": {
              "enum": [
                "counterbore",
                "countersink"
              ],
              "type": "string"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "A seat on the far side, cut into the face where the hole comes out of the part for the last time along its axis: {type: counterbore, cb_diameter, cb_depth}, {type: countersink, cs_diameter, cs_angle? (default 90 deg)}, or \"same\" for the hole's own counterbore or countersink. Needs through all, or a `depth` or `to` that ends on that face."
    },
    "fit": {
      "default": null,
      "description": "With `clearance`: close, normal or loose (ISO 273; fine, medium and coarse are older names\nfor them), any case. Default: normal.",
      "type": [
        "string",
        "null"
      ]
    },
    "flip": {
      "default": null,
      "description": "Sketch points: drill to the other side of the sketch. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "from_position": {
      "default": null,
      "description": "True: start the hole at `position` itself, measuring its depths from there, with no run-on\nabove it. Needs `direction`, a numeric or expression `position` (no sketch points, no\n`references`) and no `to`; refused when `position` is already on a face. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "hand": {
      "default": null,
      "description": "Needs `thread`: the tapped thread's hand, right or left. Default: right.",
      "enum": [
        "right",
        "left",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "head": {
      "default": null,
      "description": "With `clearance`: the recess the screw's head sits in. `ISO 4762` (socket head) and\n`ISO 7380-1` (button head) make a counterbore (so `type` defaults to counterbore), its\ndiameter the head's dk plus `head_gap` each side, its depth the head's k plus `head_gap`.\n`ISO 10642` (countersunk head) makes a 90° countersink (unless `cs_angle` is given), its\ndiameter the head's dk plus `head_gap` each side. A `cb_diameter`, `cb_depth` or\n`cs_diameter` given keeps its value.",
      "type": [
        "string",
        "null"
      ]
    },
    "head_clearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Countersink only: a cylindrical access pocket above the cone, this deep from where the hole\nstarts (e.g. 1 mm), 0 or more."
    },
    "head_gap": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `head`: the room left each side of the head and below it, 0 up to the head's diameter.\nAn expression with parameters is kept, so the recess follows them. Default: 0.5 mm."
    },
    "measure_from": {
      "default": null,
      "description": "Where `depth` and `cb_depth` start: entry_face, the face the hole enters; or position, `position` itself along the axis, which may then lie above the face (the depths reach that much less far into the material) or inside the body (that much further), with `direction` given for a position off every face. A depth that would end at or above the entry face is refused; `thread_depth` still counts from the wall's entry. Not with `references`. Default: entry_face.",
      "enum": [
        "entry_face",
        "position",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "mirror_outward": {
      "default": null,
      "description": "A direction that leaves the face the hole starts on is mirrored into it, as designs saved\nbefore an explicit direction was kept drilled. Set on those holes, so they stay as they\nwere when edited. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "modeled": {
      "default": null,
      "description": "Needs `thread`: cut the tapped thread into the wall, as `solid.thread`'s modelled thread,\nthe hole drilled at the thread's minor diameter. False: a cosmetic thread, listed only.\nDefault: false.",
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
    "old_surface_start": {
      "default": null,
      "description": "Sketch points: a point inside a body starts its hole at the body's surface whatever plane\nthe sketch lies on, as designs saved before #11538 drilled. Set on those holes, so they stay\nas they were when edited. Default: false.",
      "type": [
        "boolean",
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
    "points": {
      "$ref": "#/$defs/StringList",
      "description": "With `sketch`: the ids of the sketch points to drill at, 1 to 10 000 of them. Default: every\nstandalone point and circle centre of the sketch."
    },
    "position": {
      "$ref": "#/$defs/HolePosition"
    },
    "references": {
      "default": null,
      "description": "Up to two straight edges of the hole's face, each `{edge: [x, y, z], distance}`: the centre\ngoes that far from each edge's line, in the face's plane, and follows the edges. Or one\ncircle or arc edge, `{circle: [x, y, z], offset?: [x, y]}` (lengths): the centre goes on\nthe circle's centre, put on the hole's face, moved by the offset square to the circle's\naxis (X along world X projected, else world Y), and follows the edge. With a numeric\n`position` only, not with `measure_from: \"position\"`. An edge or circle picked before a\nchange that moved it goes by its name: `{point: [x, y, z], edge: name, body: name}`.",
      "items": true,
      "type": [
        "array",
        "null"
      ]
    },
    "series": {
      "default": null,
      "description": "Needs `thread`: the series the tapped thread is of, by its key (iso_metric_coarse, iso_metric_fine, mj, unc, unf, unef, un_constant_pitch, uns, unj, npt, nptf, npsm, npsl, npsh, bspp_g, bspt_r, pg, acme, stub_acme, trapezoidal, square, buttress_metric, buttress_inch, whitworth_bsw, whitworth_bsf, ba, knuckle, sti_inch, sti_metric, camera_filter, custom) or the catalogue's name for it (`UNC`, `Whitworth BSW`, `Custom`); matching ignores case and surrounding spaces. The designation must name a thread of it. Blank text is the same as left out.",
      "type": [
        "string",
        "null"
      ]
    },
    "single": {
      "default": null,
      "description": "With one sketch point and no `flip`: a Single hole that follows the point, drilled into the\nface there rather than square to the sketch. With a `position` on a face too, the point may\nlie off that face (a sketch on another plane, a projected circle centre): the hole goes\nwhere the point, moved along the face's normal (or `direction`), meets the face, and\nfollows both the point and the face. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sketch": {
      "$ref": "#/$defs/IdOrName",
      "description": "The sketch whose points the holes go at, by id or name: one hole at each point, square to\nthe sketch, into the material on whichever side of its plane it is. With no `points`, every\nstandalone point and circle centre of the sketch (not line or arc ends, not the origin)."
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
      "description": "Upstream features whose live created or modified bodies are dynamically drilled alongside\n`targets`."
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
      "description": "The bodies to drill, as `participants` (which wins when both are given); `[\"*\"]` every\nbody. Default: `body` when given; else, for holes at the points of a sketch on a body's\nface, that body; else the bodies at `position` (the shown ones while some are hidden)."
    },
    "thread": {
      "default": null,
      "description": "A tapped hole: the thread's designation as the thread service reads it, of any of its\nseries (\"M6\", \"M7x0.9\", \"1/4-20 UNC\", \"G 1/4\", \"Rp 1/4\", \"1/4-18 NPT\", \"Tr20x4\", or a\ncustom \"Custom 10x1.5x60\"), or a text parameter or expression that comes to one. It has an\ninternal side. Drilled with the service's drill unless `diameter` or `clearance` is\ngiven. Cosmetic unless `modeled`. Blank text is the same as left out.",
      "type": [
        "string",
        "null"
      ]
    },
    "thread_class": {
      "default": null,
      "description": "Needs `thread`: the tapped thread's tolerance class, one of the internal classes the\nthread service gives it (6H, 2B, ...); a G or Rp hole takes `internal`, the one tolerance\nits standard gives it, with no class letter. Saved for drawings, it bounds a `diameter`\ngiven and, with `modeled`, sets the size the thread is made at, the middle of the class.\nBlank text is none.",
      "type": [
        "string",
        "null"
      ]
    },
    "thread_depth": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Needs `thread`: how deep the thread goes, a positive length independent of the drill's\ndepth. Default: the whole useful cylindrical wall."
    },
    "tip_angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "description": "The drill point's angle, more than 0.115° and at most 180° (180° is a flat bottom). On a\nsimple hole with a `depth` it makes a drilled one. Default for `type: drilled`: 118 deg.\nBlank text is the same as left out."
    },
    "to": {
      "anyOf": [
        {
          "anyOf": [
            {
              "$ref": "#/$defs/Point3"
            },
            {
              "description": "A plane the hole follows when it moves: XY, XZ, YZ or a construction plane's name. The hole is drilled to where its axis meets the plane; a plane the hole runs along is refused.",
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
              "description": "A construction point by name: the hole is drilled level with it, along its axis, and follows it when it moves.",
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
              "description": "A point of another sketch, by the sketch's id or name and the point's id: the hole is drilled level with it, along its axis, and follows it when it moves.",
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
          ]
        },
        {
          "additionalProperties": false,
          "description": "A place picked before a change of the design that moved what it lies on, by that one's name (as `model.faces` lists a face) and its body's: the place goes with it.",
          "properties": {
            "body": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            },
            "face": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            },
            "point": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "point",
            "face",
            "body"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A place picked before a change of the design that moved what it lies on, by that one's name (as `model.faces` lists a face) and its body's: the place goes with it.",
          "properties": {
            "body": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            },
            "edge": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            },
            "point": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "point",
            "edge",
            "body"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A place picked before a change of the design that moved what it lies on, by that one's name (as `model.faces` lists a face) and its body's: the place goes with it.",
          "properties": {
            "body": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            },
            "point": {
              "$ref": "#/$defs/Point3"
            },
            "vertex": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            }
          },
          "required": [
            "point",
            "vertex",
            "body"
          ],
          "type": "object"
        }
      ]
    },
    "type": {
      "default": null,
      "description": "simple; drilled (with a drill point, `tip_angle`); counterbore (`cb_diameter`, `cb_depth`, `bridge`); countersink (`cs_diameter`, `cs_angle`, `head_clearance`). Default: counterbore or countersink as `head` needs, else simple.",
      "enum": [
        "simple",
        "drilled",
        "counterbore",
        "countersink",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "HoleParams",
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
position: [x,y,z] (numbers, or length expressions the hole follows) on a face of a body: the hole starts at that face, its depths are measured from it, and material above it (a body over it, a taller wall beside it) is left standing; an outside position with a direction and a depth or to moves along the direction to the first face hit, and depths including cb_depth are measured from that face (the reply says how far it moved); a position on no face is otherwise refused; or {point: [x,y,z], face: name, body: name}, a place picked on a named face before a change that moved it: the hole starts straight across from it on the face as it is now; from_position?: bool (default false; start at position itself, measuring depths from there, with no run-on above it; give a direction, and omit to; refused when position is already on a face) | sketch + points: [sketch point ids] (one hole each, perpendicular to the sketch, into the material on whichever side of the sketch plane it is) | sketch alone (every sketch point: standalone points and circle centres); flip?: bool (sketch points: drill to the other side); single?: bool (with one sketch point: a Single hole that follows the point, drilled into the face there); direction?: [x,y,z], each a number or an expression with no unit ("-sin(t)") the hole follows as the parameters change (default: into the face, against its outward normal; where faces of several bodies meet there, the face of a body in `targets`; one that leaves the face is kept: the hole removes nothing and says so; ignored with sketch points unless single); diameter | thread (a tapped hole: any thread the thread service reads that has an internal side, drilled with the service's drill: the standard's table drill (ISO 2306 for ISO metric, UNC, UNF, G and Rp; the federal handbook H28's for classes 1B and 2B nearest 75% of thread for the Unified series; the Pg rule), else the thread's internal minor diameter to 0.001 mm, a taper thread's at its small end; a `diameter` given with it chooses another drill, one the thread takes as its standards give it: the drilled hole is the internal thread's minor diameter, so within the minor diameter limits of `thread_class` where the class gives them (M8 in 6H: 6.647 to 6.912 mm, ISO 965-1), else from the thread's basic minor diameter to the service's drill (M8: 6.647 to 6.8 mm), a taper thread's from its drill to its minor diameter at the gauge plane) | clearance: "M6", or a text parameter or words expression that comes to one, which the hole follows while its diameter is the table's, with fit?: close|normal|loose (ISO 273); allowance?: length expr (default none; may be negative: added to the diameter the hole has without it, the given one, the clearance's or the thread's drill, so one parameter can make every hole a printer's allowance larger while it stays an M3 clearance or tapped hole; a recess `head` sizes grows by it too, one given keeps its size; not with modeled); head?: "ISO 4762" (socket head) | "ISO 7380-1" (button head) | "ISO 10642" (countersunk head) (with clearance: the recess the screw's head sits in. A cap screw's: a counterbore, so type defaults to counterbore; its diameter is the head's dk plus head_gap each side, its depth the head's k plus head_gap; a cb_diameter or cb_depth given keeps its value. A countersunk head's: a countersink, so type defaults to countersink; 90° unless cs_angle is given, its diameter the head's dk plus head_gap each side, so the head sits head_gap below the face; a cs_diameter given keeps its value; not with a clearance given as a text parameter, which the recess would not follow); head_gap?: length (default 0.5 mm; an expression with parameters is kept, so the recess follows them); depth? (default through all; measured from the snapped entry face by default, not from `position`: the face it enters, or for a sketch point inside a body the sketch plane; with measure_from: "position", from `position` itself along the hole's axis) | to?: [x,y,z] (To Object: drill to that face or point; or {point: [x,y,z], face|edge|vertex: name, body: name}, a place picked there before a change that moved it), or a plane or point the hole follows when it moves: {plane: XY|name} or a plane's name (drills to where the hole's axis meets it; a plane the hole runs along is refused), {construct_point: name} or a sketch point {sketch, point} (drills level with it, along the axis); measure_from?: "entry_face" (default) | "position" (where `depth`, `cb_depth` start: the face the hole enters, or the explicit `position` along the axis, which may then lie above the face (the depths reach that much less far into the material) or inside the body (that much further), with `direction` given for a position off every face; a depth that would end at or above the entry face is refused; `thread_depth` still counts from the wall's entry; with `to` the hole ends at the To Object and cb_depth is still measured from position; among several bodies the entry is the nearest face the axis meets from the position; not with `references`); references?: [{edge: [x,y,z] on a straight edge of the face, distance: expr}] (at most two; the centre goes that far from each edge's line, in the face's plane, and follows the edges; with a numeric position only), or [{circle: [x,y,z] on a circle or arc edge, offset?: [x,y] lengths}] (the only reference: the centre goes on the circle's centre, put on the hole's face (the circle may lie at another height), moved X and Y square to its axis (X along world X projected, else world Y), and follows the edge); edge and circle also take {point: [x,y,z], edge: name, body: name}; type?: simple|drilled|counterbore|countersink; tip_angle?; cb_diameter?, cb_depth? (measured from the same place as depth: the snapped entry face by default, `position` with measure_from), bridge?: length (counterbore: two 3D-printing bridge layers this thick below its floor, a slot along X then a square; e.g. 0.2 mm); cs_diameter?, cs_angle?, head_clearance?: length (countersink: cylindrical access pocket above the cone, from where the hole starts; e.g. 1 mm); far?: {type: counterbore, cb_diameter, cb_depth} | {type: countersink, cs_diameter, cs_angle? (default 90°)} | "same" (the type's own counterbore or countersink) (a seat on the far side, cut into the face where the hole comes out of the part for the last time along its axis; needs Through All, or a depth or `to` that ends on that face); thread?: the tapped thread's designation as the thread service reads it, of any of its series: "M6", "M7x0.9", "1/4-20 UNC", "1/4-32 UNEF", "1/4-20 BSW", "G 1/4", "Rp 1/4", "Rc 1/4", "1/4-18 NPT", "Pg 9", "Tr20x4", "1/2-10 ACME", or a custom thread off the standards' lists, "Custom <d>x<P>x<angle>" for a V (20 to 90 degrees) or "Custom <symbol><d>x<P>" for Tr, Acme, S, Butt or Square, in mm ("Custom 10x1.5x60", "Custom Tr20x2.5"), drilled to its basic minor diameter (cosmetic unless modeled; a designation without a class suffix: the class is `thread_class`); series?: the series the thread is of, by its key (iso_metric_coarse, iso_metric_fine, mj, unc, unf, unef, un_constant_pitch, uns, unj, npt, nptf, npsm, npsl, npsh, bspp_g, bspt_r, pg, acme, stub_acme, trapezoidal, square, buttress_metric, buttress_inch, whitworth_bsw, whitworth_bsf, ba, knuckle, sti_inch, sti_metric, camera_filter, custom) or the catalogue's name for it ("UNC", "Whitworth BSW", "Custom"); with it the designation must name a thread of that series; needs thread; hand?: right|left (the tapped thread's hand; default right; needs thread); thread_class?: the tapped thread's tolerance class, saved for drawings, bounding a `diameter` given (within its minor diameter limits) and, with modeled, the size the thread is made at (the middle of its tolerances): one of the internal classes the thread service gives the thread (ISO metric: 4H, 5G, 5H, 6G, 6H, 7G, 7H, 8G or 8H where ISO 965 gives the size them; Unified: 2B and 3B, and 1B for UNC and UNF from 1/4 in; Acme: 2G, 3G, 4G and, from 1/2 in, 2C to 6C); a G or Rp hole takes internal, the one tolerance its standard gives it (ISO 228-1, ISO 7-1), with no class letter, made at its middle when modelled; a thread the service gives no class (Rc, NPT, Pg, BA, the knuckle thread) takes none; empty for none; needs thread); thread_depth?: positive length independent of drill depth (default: full useful cylindrical wall; a depth past the wall it reaches threads that whole wall, with a warning); modeled?: bool (needs thread: the tapped thread cut into the wall as solid.thread's modelled one, the hole drilled at the thread's minor diameter (the middle of thread_class's limits, else the basic one), its drill point where the tap drill's is (a taper thread's hole stays at its drill), then the groove between its teeth, the thread service's (at the middle of the class with one); a knuckle thread is refused, its round form being no polygon: it is cosmetic only; default false: listed only); ease_out?: expr|standard|short (modelled tapped threads: the inner end, towards the bottom, fades out over this length, ISO 3508's runout, standard 2.5 P, short 1.25 P; without it the groove stops square at thread_depth, or clear of a blind hole's bottom); targets?: [body] (the bodies to drill; holes at the points of a sketch on a body's face default to that body, found along the holes' direction on it alone; explicit targets or participants override, ["*"] every body); body?: body name (the body `position` was picked on, read in that body's frame; with no `targets`, `target_features` or `participants` it is the only body drilled; when those given leave it out it is refused); old_surface_start?: bool (sketch points: a point inside a body starts the hole at the body's surface whatever plane the sketch lies on, as designs saved before #11538 drilled; set on those holes, keeps them as they were when edited); mirror_outward?: bool (a direction that leaves the face the hole starts on is mirrored into it, as designs saved before an explicit direction was kept drilled; set on those holes, keeps them as they were when edited); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "hole",
  "id": "solid.hole",
  "label": "Hole",
  "panel": "CREATE",
  "params": "position: [x,y,z] (numbers, or length expressions the hole follows) on a face of a body: the hole starts at that face, its depths are measured from it, and material above it (a body over it, a taller wall beside it) is left standing; an outside position with a direction and a depth or to moves along the direction to the first face hit, and depths including cb_depth are measured from that face (the reply says how far it moved); a position on no face is otherwise refused; or {point: [x,y,z], face: name, body: name}, a place picked on a named face before a change that moved it: the hole starts straight across from it on the face as it is now; from_position?: bool (default false; start at position itself, measuring depths from there, with no run-on above it; give a direction, and omit to; refused when position is already on a face) | sketch + points: [sketch point ids] (one hole each, perpendicular to the sketch, into the material on whichever side of the sketch plane it is) | sketch alone (every sketch point: standalone points and circle centres); flip?: bool (sketch points: drill to the other side); single?: bool (with one sketch point: a Single hole that follows the point, drilled into the face there); direction?: [x,y,z], each a number or an expression with no unit (\"-sin(t)\") the hole follows as the parameters change (default: into the face, against its outward normal; where faces of several bodies meet there, the face of a body in `targets`; one that leaves the face is kept: the hole removes nothing and says so; ignored with sketch points unless single); diameter | thread (a tapped hole: any thread the thread service reads that has an internal side, drilled with the service's drill: the standard's table drill (ISO 2306 for ISO metric, UNC, UNF, G and Rp; the federal handbook H28's for classes 1B and 2B nearest 75% of thread for the Unified series; the Pg rule), else the thread's internal minor diameter to 0.001 mm, a taper thread's at its small end; a `diameter` given with it chooses another drill, one the thread takes as its standards give it: the drilled hole is the internal thread's minor diameter, so within the minor diameter limits of `thread_class` where the class gives them (M8 in 6H: 6.647 to 6.912 mm, ISO 965-1), else from the thread's basic minor diameter to the service's drill (M8: 6.647 to 6.8 mm), a taper thread's from its drill to its minor diameter at the gauge plane) | clearance: \"M6\", or a text parameter or words expression that comes to one, which the hole follows while its diameter is the table's, with fit?: close|normal|loose (ISO 273); allowance?: length expr (default none; may be negative: added to the diameter the hole has without it, the given one, the clearance's or the thread's drill, so one parameter can make every hole a printer's allowance larger while it stays an M3 clearance or tapped hole; a recess `head` sizes grows by it too, one given keeps its size; not with modeled); head?: \"ISO 4762\" (socket head) | \"ISO 7380-1\" (button head) | \"ISO 10642\" (countersunk head) (with clearance: the recess the screw's head sits in. A cap screw's: a counterbore, so type defaults to counterbore; its diameter is the head's dk plus head_gap each side, its depth the head's k plus head_gap; a cb_diameter or cb_depth given keeps its value. A countersunk head's: a countersink, so type defaults to countersink; 90° unless cs_angle is given, its diameter the head's dk plus head_gap each side, so the head sits head_gap below the face; a cs_diameter given keeps its value; not with a clearance given as a text parameter, which the recess would not follow); head_gap?: length (default 0.5 mm; an expression with parameters is kept, so the recess follows them); depth? (default through all; measured from the snapped entry face by default, not from `position`: the face it enters, or for a sketch point inside a body the sketch plane; with measure_from: \"position\", from `position` itself along the hole's axis) | to?: [x,y,z] (To Object: drill to that face or point; or {point: [x,y,z], face|edge|vertex: name, body: name}, a place picked there before a change that moved it), or a plane or point the hole follows when it moves: {plane: XY|name} or a plane's name (drills to where the hole's axis meets it; a plane the hole runs along is refused), {construct_point: name} or a sketch point {sketch, point} (drills level with it, along the axis); measure_from?: \"entry_face\" (default) | \"position\" (where `depth`, `cb_depth` start: the face the hole enters, or the explicit `position` along the axis, which may then lie above the face (the depths reach that much less far into the material) or inside the body (that much further), with `direction` given for a position off every face; a depth that would end at or above the entry face is refused; `thread_depth` still counts from the wall's entry; with `to` the hole ends at the To Object and cb_depth is still measured from position; among several bodies the entry is the nearest face the axis meets from the position; not with `references`); references?: [{edge: [x,y,z] on a straight edge of the face, distance: expr}] (at most two; the centre goes that far from each edge's line, in the face's plane, and follows the edges; with a numeric position only), or [{circle: [x,y,z] on a circle or arc edge, offset?: [x,y] lengths}] (the only reference: the centre goes on the circle's centre, put on the hole's face (the circle may lie at another height), moved X and Y square to its axis (X along world X projected, else world Y), and follows the edge); edge and circle also take {point: [x,y,z], edge: name, body: name}; type?: simple|drilled|counterbore|countersink; tip_angle?; cb_diameter?, cb_depth? (measured from the same place as depth: the snapped entry face by default, `position` with measure_from), bridge?: length (counterbore: two 3D-printing bridge layers this thick below its floor, a slot along X then a square; e.g. 0.2 mm); cs_diameter?, cs_angle?, head_clearance?: length (countersink: cylindrical access pocket above the cone, from where the hole starts; e.g. 1 mm); far?: {type: counterbore, cb_diameter, cb_depth} | {type: countersink, cs_diameter, cs_angle? (default 90°)} | \"same\" (the type's own counterbore or countersink) (a seat on the far side, cut into the face where the hole comes out of the part for the last time along its axis; needs Through All, or a depth or `to` that ends on that face); thread?: the tapped thread's designation as the thread service reads it, of any of its series: \"M6\", \"M7x0.9\", \"1/4-20 UNC\", \"1/4-32 UNEF\", \"1/4-20 BSW\", \"G 1/4\", \"Rp 1/4\", \"Rc 1/4\", \"1/4-18 NPT\", \"Pg 9\", \"Tr20x4\", \"1/2-10 ACME\", or a custom thread off the standards' lists, \"Custom <d>x<P>x<angle>\" for a V (20 to 90 degrees) or \"Custom <symbol><d>x<P>\" for Tr, Acme, S, Butt or Square, in mm (\"Custom 10x1.5x60\", \"Custom Tr20x2.5\"), drilled to its basic minor diameter (cosmetic unless modeled; a designation without a class suffix: the class is `thread_class`); series?: the series the thread is of, by its key (iso_metric_coarse, iso_metric_fine, mj, unc, unf, unef, un_constant_pitch, uns, unj, npt, nptf, npsm, npsl, npsh, bspp_g, bspt_r, pg, acme, stub_acme, trapezoidal, square, buttress_metric, buttress_inch, whitworth_bsw, whitworth_bsf, ba, knuckle, sti_inch, sti_metric, camera_filter, custom) or the catalogue's name for it (\"UNC\", \"Whitworth BSW\", \"Custom\"); with it the designation must name a thread of that series; needs thread; hand?: right|left (the tapped thread's hand; default right; needs thread); thread_class?: the tapped thread's tolerance class, saved for drawings, bounding a `diameter` given (within its minor diameter limits) and, with modeled, the size the thread is made at (the middle of its tolerances): one of the internal classes the thread service gives the thread (ISO metric: 4H, 5G, 5H, 6G, 6H, 7G, 7H, 8G or 8H where ISO 965 gives the size them; Unified: 2B and 3B, and 1B for UNC and UNF from 1/4 in; Acme: 2G, 3G, 4G and, from 1/2 in, 2C to 6C); a G or Rp hole takes internal, the one tolerance its standard gives it (ISO 228-1, ISO 7-1), with no class letter, made at its middle when modelled; a thread the service gives no class (Rc, NPT, Pg, BA, the knuckle thread) takes none; empty for none; needs thread); thread_depth?: positive length independent of drill depth (default: full useful cylindrical wall; a depth past the wall it reaches threads that whole wall, with a warning); modeled?: bool (needs thread: the tapped thread cut into the wall as solid.thread's modelled one, the hole drilled at the thread's minor diameter (the middle of thread_class's limits, else the basic one), its drill point where the tap drill's is (a taper thread's hole stays at its drill), then the groove between its teeth, the thread service's (at the middle of the class with one); a knuckle thread is refused, its round form being no polygon: it is cosmetic only; default false: listed only); ease_out?: expr|standard|short (modelled tapped threads: the inner end, towards the bottom, fades out over this length, ISO 3508's runout, standard 2.5 P, short 1.25 P; without it the groove stops square at thread_depth, or clear of a blind hole's bottom); targets?: [body] (the bodies to drill; holes at the points of a sketch on a body's face default to that body, found along the holes' direction on it alone; explicit targets or participants override, [\"*\"] every body); body?: body name (the body `position` was picked on, read in that body's frame; with no `targets`, `target_features` or `participants` it is the only body drilled; when those given leave it out it is refused); old_surface_start?: bool (sketch points: a point inside a body starts the hole at the body's surface whatever plane the sketch lies on, as designs saved before #11538 drilled; set on those holes, keeps them as they were when edited); mirror_outward?: bool (a direction that leaves the face the hole starts on is mirrored into it, as designs saved before an explicit direction was kept drilled; set on those holes, keeps them as they were when edited); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": false,
      "label": "Hole",
      "tab": "Model"
    }
  ],
  "shortcut": "H",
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
| 0.76.0 | metadata changed | input: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: introduced, output: introduced |
| 0.61.0 | metadata changed | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | unchanged |
| 0.54.1 | metadata changed | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | unchanged |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | metadata changed | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
