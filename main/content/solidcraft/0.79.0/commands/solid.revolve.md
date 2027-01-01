{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "solid.revolve",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/solid.revolve.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/solid.revolve.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/solid.revolve.json)

## Input JSON Schema

Revolve sketch profiles (or a planar body face) about an axis into a solid.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | [` RevolveAxis `](#input-json-schema-type-revolveaxis) | Yes | The axis to turn about. |  |
| ` all_bodies_touched ` | ` boolean ` | No | True with no \`targets\`: a Join, Cut or Intersect takes every body it touches each time the model rebuilds, hidden or not, without a default of its own: the window's All. A Cut or Intersect from a profile on the face of a body in a component inside the active one still changes only the bodies of that component. |  |
| ` angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | How far to turn: its size is more than 0 and at most 360 degrees. A positive angle turns the profile out of the sketch plane towards the side the sketch's normal points (with \`face\`, the face's outward normal), whichever way the axis points and whichever side of the axis the profile lies on; a negative angle turns it the other way. This is not the right-hand rule about the axis. With \`angle2\`, the angle on the first side, the two adding up to the turn; with \`direction: symmetric\`, the whole turn, split either side. Default: 360 deg. Not used when \`to\` is given, though it must still evaluate. |  |
| ` angle2 ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | Two Sides: the angle on the other side, turned back from the profile. With \`angle\`, it adds up to the turn, whose size is more than 0 and at most 360 degrees; a negative turn goes the other way. Not used when \`to\` is given; used instead of \`direction: symmetric\` when both are given. |  |
| ` body ` | ` string \| null ` | No | With \`face\`, among placed instances: the body whose placement \`face\` is read in (read by the engine's frame mapping, before the command runs). Default: \`face\_body\`, else the body nearest the point. | default: ` null ` |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` component_name ` | ` string \| null ` | No | With \`new\_component\`: the component's name. Default: \`Component1\`, \`Component2\`… | default: ` null ` |
| ` convention ` | [` RevolveConvention `](#input-json-schema-type-revolveconvention) | No | Where the angle starts. Default: sketch\_normal. |  |
| ` direction ` | [` RevolveDirection `](#input-json-schema-type-revolvedirection) \| ` null ` | No | \`symmetric\` splits the angle evenly either side of the profile, whichever way the axis points. \`positive\` turns one way, the same as leaving it out. The command refuses every other value, \`null\` aside, whatever the parameter check. |  |
| ` exact_regions ` | ` boolean \| null ` | No | Each index or point pick is exactly the region it names. Without it, a pick on a drawn profile that reference geometry (a face's projected outline) cuts into regions takes the whole drawn profile. The dialogs send \`true\`: they highlight the regions they pick. | default: ` null ` |
| ` face ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | A point on a planar body face to revolve instead of a sketch profile. |  |
| ` face_body ` | ` string \| null ` | No | The body whose face to use, where faces of several bodies meet at \`face\`. | default: ` null ` |
| ` fixed ` | ` boolean \| null ` | No | With \`face\`: the face's plane as a fixed plane, as \`solid.extrude\`'s. | default: ` null ` |
| ` join_profile_arcs ` | ` boolean ` | No | Join pieces of the same circular profile. Default: true. Set false to keep the face and edge layout of Revolve features saved before arc joining. |  |
| ` join_profile_curves ` | ` boolean ` | No | Turn the pieces of one spline or ellipse as one face. Default: \`join\_profile\_arcs\`. Set false to keep the face per span of Revolve features saved before it. |  |
| ` keep_removed ` | ` boolean \| null ` | No | A cut only: each body the cut takes material from also gives a new body of that material, the first named \`body\_name\`. Default: false. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` new_component ` | ` boolean \| null ` | No | True: as \`operation: new\_component\`. False, in \`timeline.redefine\`: take the feature out of the component it started. | default: ` null ` |
| ` operation ` | [` Operation `](#input-json-schema-type-operation) \| ` null ` | No | How the revolve combines with existing bodies. Default: new. |  |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` profiles ` | [` Profiles `](#input-json-schema-type-profiles) | No | Which of the sketch's profiles to revolve. Default: every drawn profile, a loop inside another its hole, worked out again from the sketch on every rebuild. Ignored when \`face\` is given. |  |
| ` sketch ` | [` IdOrName `](#input-json-schema-type-idorname) | No | The sketch to revolve, by id or name. Default: the active sketch, else the last one. Ignored when \`face\` is given. |  |
| ` symmetric ` | ` boolean \| null ` | No | When true, the same as \`direction: symmetric\`. | default: ` null ` |
| ` target_features ` | [` FeatureRefList `](#input-json-schema-type-featurereflist) \| ` null ` | No | Upstream features whose live created bodies take part in a join, cut or intersect. |  |
| ` targets ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies a join, cut or intersect works on. Default for a join from a body's face, or from a sketch on one: that body. Explicit \`targets\` or \`participants\` replace it. |  |
| ` to ` | [` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` object ` \| ` object ` \| ` string ` \| ` object ` \| ` not specified ` \| ` not specified ` | No | Turn until this face, vertex or point (To Object), or a plane or a construction point, followed when it moves. A plane that does not hold the axis, or a planar face (\`\{face: \[x, y, z\]\}\`), ends the solid in its plane. Takes the place of \`angle\`, \`angle2\` and \`direction\`. |  |
| ` touching ` | [` Touching `](#input-json-schema-type-touching) \| ` null ` | No | For new profile bodies, one\_body unites all profiles under body\_name; separate keeps one body per profile. For joins, controls pieces that share no face. Default: separate. |  |


### Structure: ` angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` angle2 `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` direction `

- ` anyOf 1 ` — [` RevolveDirection `](#input-json-schema-type-revolvedirection)
- ` anyOf 2 ` — ` null `

### Structure: ` face `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Structure: ` operation `

- ` anyOf 1 ` — [` Operation `](#input-json-schema-type-operation)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` target_features `

- ` anyOf 1 ` — [` FeatureRefList `](#input-json-schema-type-featurereflist)
- ` anyOf 2 ` — ` null `

### Structure: ` targets `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` to `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` object ` \| ` object ` \| ` string ` \| ` object `
    - ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
    - ` anyOf 2 ` — ` object `: A plane, followed when it moves: XY, XZ, YZ or a construction plane's name. A plane through the revolve's axis stops it at the first half of the plane it meets, turning its own way; a plane that does not hold the axis ends the solid in that plane, each point of the profile turning until it meets it.
        - ` plane ` — [` Plane `](#input-json-schema-type-plane) (required in this object)
    - ` anyOf 3 ` — ` object `: A construction point by name: the revolve turns to it, and follows it when it moves.
        - ` construct_point ` — ` string ` (required in this object)
    - ` anyOf 4 ` — ` object `: A point of another sketch, by the sketch's id or name and the point's id: the revolve turns to it, and follows it (and its part) when it moves.
        - ` point ` — ` string ` (required in this object)
        - ` sketch ` — ` integer \| string ` (required in this object)
    - ` anyOf 5 ` — ` string `: A plane's name, as \{plane: name\}.
    - ` anyOf 6 ` — ` object `: A target as saved (\{"type": …\}, as timeline.inspect gives it back in \`to\_ref\`): a plane, a construction point, a sketch point or the origin.
        - ` type ` — ` enum ` (required in this object): enum: ` ["plane", "construct_point", "sketch_point", "origin"] `
- ` anyOf 2 ` — ` not specified ` \| ` not specified `: A planar face of a body \{"face": \[x, y, z\] in world coordinates, "body"?, "index"?, "path"?, "fixed"?\}: the solid ends in the face's plane, each point of the profile turning until it meets it, and follows the face as the model changes ("fixed": true keeps the plane where the face is now). "body" and "index" pick the face exactly and go together; "path" is the occurrence path of the body's placement, at most 64 ids.
    - ` body ` — ` string `: minLength: ` 1 `
    - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
    - ` fixed ` — ` boolean `
    - ` index ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
    - ` path ` — ` array ` of (` integer `): maxItems: ` 64 `
        - ` Array item ` — ` integer `: minimum: ` 1 `; maximum: ` 18446744073709551615 `
    - ` anyOf 1 ` — ` not specified `
    - ` anyOf 2 ` — ` not specified `

### Structure: ` touching `

- ` anyOf 1 ` — [` Touching `](#input-json-schema-type-touching)
- ` anyOf 2 ` — ` null `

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

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Operation

` string `

How the feature combines with existing bodies: new, join, cut or intersect. The others are aliases. Matching ignores case, spaces, '\_' and '-'. enum: ` ["new", "join", "cut", "intersect", "new_body", "newbody", "new_component", "newcomponent", "union", "add", "subtract", "difference", "intersection"] `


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

#### Input JSON Schema type RevolveAxis

` string ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

The axis to turn about: a sketch line's id or name (a line of the profile's sketch wins over a construction axis of the same name); \{"sketch"?: an id or name, "curve": an id\} — a line of that sketch, which the revolve follows when that sketch is edited; x or y, the sketch's own axes; X, Y or Z, the world axes (any other case is a name); a construction axis's name, which the revolve follows when it is edited; \{"type": "world", "axis": X, Y or Z\}, as timeline.inspect gives one back; \{"origin"?: \[x, y, z\] (numbers or length expressions; default: the world origin), "dir": \[x, y, z\]\}, which the revolve follows when parameters change; or an edge or face of a body (\{"edge": \[x, y, z\]\} or \{"face": \[x, y, z\]\}, a point on a straight or circular edge, or on a cylinder, cone or torus face, or as saved: \{"type": "edge" or "face", "at", "name"?\}), about whose axis it turns, followed as the model changes.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` object `
    - ` axis ` — ` enum ` (required in this object): enum: ` ["x", "y"] `
    - ` type ` — ` enum ` (required in this object): enum: ` ["sketch_axis"] `
- ` anyOf 3 ` — ` object `
    - ` axis ` — ` enum ` (required in this object): enum: ` ["X", "Y", "Z"] `
    - ` type ` — ` enum ` (required in this object): enum: ` ["world"] `
- ` anyOf 4 ` — ` object `
    - ` curve ` — ` string ` (required in this object)
    - ` sketch ` — [` IdOrName `](#input-json-schema-type-idorname)
- ` anyOf 5 ` — ` object `
    - ` dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
    - ` origin ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3)
- ` anyOf 6 ` — ` object `
    - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 7 ` — ` object `
    - ` edge ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 8 ` — ` object `
    - ` type ` — ` enum ` (required in this object): enum: ` ["edge", "face"] `

#### Input JSON Schema type RevolveConvention

` string `

sketch\_normal (the default): the angle is measured from the sketch plane, turning about the axis as the sketch's normal sweeps. legacy\_axis\_start keeps the angular start older designs had. enum: ` ["sketch_normal", "legacy_axis_start"] `


#### Input JSON Schema type RevolveDirection

` string `

symmetric: the angle is split either side of the sketch plane, whichever way the axis points. The same as \`symmetric: true\`. positive: the angle turns one way, the same as no direction. Matching ignores case. enum: ` ["symmetric", "positive"] `


#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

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
    "Operation": {
      "description": "How the feature combines with existing bodies: new, join, cut or intersect. The others are aliases. Matching ignores case, spaces, '_' and '-'.",
      "enum": [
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
    "RevolveAxis": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "edge"
                ]
              },
              {
                "required": [
                  "face"
                ]
              }
            ]
          },
          "properties": {
            "axis": {
              "enum": [
                "x",
                "y"
              ]
            },
            "type": {
              "enum": [
                "sketch_axis"
              ]
            }
          },
          "required": [
            "type",
            "axis"
          ],
          "type": "object"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "edge"
                ]
              },
              {
                "required": [
                  "face"
                ]
              }
            ]
          },
          "properties": {
            "axis": {
              "enum": [
                "X",
                "Y",
                "Z"
              ]
            },
            "type": {
              "enum": [
                "world"
              ]
            }
          },
          "required": [
            "type",
            "axis"
          ],
          "type": "object"
        },
        {
          "not": {
            "anyOf": [
              {
                "anyOf": [
                  {
                    "required": [
                      "edge"
                    ]
                  },
                  {
                    "required": [
                      "face"
                    ]
                  }
                ]
              },
              {
                "properties": {
                  "type": {
                    "enum": [
                      "edge",
                      "face",
                      "sketch_axis",
                      "world"
                    ]
                  }
                },
                "required": [
                  "type"
                ]
              }
            ]
          },
          "properties": {
            "curve": {
              "type": "string"
            },
            "sketch": {
              "$ref": "#/$defs/IdOrName"
            }
          },
          "required": [
            "curve"
          ],
          "type": "object"
        },
        {
          "not": {
            "anyOf": [
              {
                "anyOf": [
                  {
                    "required": [
                      "edge"
                    ]
                  },
                  {
                    "required": [
                      "face"
                    ]
                  }
                ]
              },
              {
                "properties": {
                  "type": {
                    "enum": [
                      "edge",
                      "face",
                      "sketch_axis",
                      "world"
                    ]
                  }
                },
                "required": [
                  "type"
                ]
              }
            ]
          },
          "properties": {
            "dir": {
              "$ref": "#/$defs/Direction3"
            },
            "origin": {
              "$ref": "#/$defs/PointExpr3"
            }
          },
          "required": [
            "dir"
          ],
          "type": "object"
        },
        {
          "not": {
            "required": [
              "type"
            ]
          },
          "properties": {
            "face": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        },
        {
          "not": {
            "required": [
              "type"
            ]
          },
          "properties": {
            "edge": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        },
        {
          "properties": {
            "type": {
              "enum": [
                "edge",
                "face"
              ]
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        }
      ],
      "description": "The axis to turn about: a sketch line's id or name (a line of the profile's sketch wins over a construction axis of the same name); {\"sketch\"?: an id or name, \"curve\": an id} — a line of that sketch, which the revolve follows when that sketch is edited; x or y, the sketch's own axes; X, Y or Z, the world axes (any other case is a name); a construction axis's name, which the revolve follows when it is edited; {\"type\": \"world\", \"axis\": X, Y or Z}, as timeline.inspect gives one back; {\"origin\"?: [x, y, z] (numbers or length expressions; default: the world origin), \"dir\": [x, y, z]}, which the revolve follows when parameters change; or an edge or face of a body ({\"edge\": [x, y, z]} or {\"face\": [x, y, z]}, a point on a straight or circular edge, or on a cylinder, cone or torus face, or as saved: {\"type\": \"edge\" or \"face\", \"at\", \"name\"?}), about whose axis it turns, followed as the model changes."
    },
    "RevolveConvention": {
      "description": "sketch_normal (the default): the angle is measured from the sketch plane, turning about the axis as the sketch's normal sweeps. legacy_axis_start keeps the angular start older designs had.",
      "enum": [
        "sketch_normal",
        "legacy_axis_start"
      ],
      "type": "string"
    },
    "RevolveDirection": {
      "description": "symmetric: the angle is split either side of the sketch plane, whichever way the axis points. The same as `symmetric: true`. positive: the angle turns one way, the same as no direction. Matching ignores case.",
      "enum": [
        "symmetric",
        "positive"
      ],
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
  "description": "Revolve sketch profiles (or a planar body face) about an axis into a solid.",
  "properties": {
    "all_bodies_touched": {
      "description": "True with no `targets`: a Join, Cut or Intersect takes every body it touches each time\nthe model rebuilds, hidden or not, without a default of its own: the window's All. A Cut\nor Intersect from a profile on the face of a body in a component inside the active one\nstill changes only the bodies of that component.",
      "type": "boolean"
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
      "description": "How far to turn: its size is more than 0 and at most 360 degrees. A positive angle turns\nthe profile out of the sketch plane towards the side the sketch's normal points (with\n`face`, the face's outward normal), whichever way the axis points and whichever side of\nthe axis the profile lies on; a negative angle turns it the other way. This is not the\nright-hand rule about the axis. With `angle2`, the angle on the first side, the two adding\nup to the turn; with `direction: symmetric`, the whole turn, split either side. Default:\n360 deg. Not used when `to` is given, though it must still evaluate."
    },
    "angle2": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Two Sides: the angle on the other side, turned back from the profile. With `angle`, it\nadds up to the turn, whose size is more than 0 and at most 360 degrees; a negative turn\ngoes the other way. Not used when `to` is given; used instead of `direction: symmetric`\nwhen both are given."
    },
    "axis": {
      "$ref": "#/$defs/RevolveAxis",
      "description": "The axis to turn about."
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
    "component_name": {
      "default": null,
      "description": "With `new_component`: the component's name. Default: `Component1`, `Component2`…",
      "type": [
        "string",
        "null"
      ]
    },
    "convention": {
      "$ref": "#/$defs/RevolveConvention",
      "description": "Where the angle starts. Default: sketch_normal."
    },
    "direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/RevolveDirection"
        },
        {
          "type": "null"
        }
      ],
      "description": "`symmetric` splits the angle evenly either side of the profile, whichever way the axis\npoints. `positive` turns one way, the same as leaving it out. The command refuses every\nother value, `null` aside, whatever the parameter check."
    },
    "exact_regions": {
      "default": null,
      "description": "Each index or point pick is exactly the region it names. Without it, a pick on a drawn\nprofile that reference geometry (a face's projected outline) cuts into regions takes the\nwhole drawn profile. The dialogs send `true`: they highlight the regions they pick.",
      "type": [
        "boolean",
        "null"
      ]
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
      "description": "A point on a planar body face to revolve instead of a sketch profile."
    },
    "face_body": {
      "default": null,
      "description": "The body whose face to use, where faces of several bodies meet at `face`.",
      "type": [
        "string",
        "null"
      ]
    },
    "fixed": {
      "default": null,
      "description": "With `face`: the face's plane as a fixed plane, as `solid.extrude`'s.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "join_profile_arcs": {
      "description": "Join pieces of the same circular profile. Default: true. Set false to keep the face and\nedge layout of Revolve features saved before arc joining.",
      "type": "boolean"
    },
    "join_profile_curves": {
      "description": "Turn the pieces of one spline or ellipse as one face. Default: `join_profile_arcs`. Set\nfalse to keep the face per span of Revolve features saved before it.",
      "type": "boolean"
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
          "$ref": "#/$defs/Operation"
        },
        {
          "type": "null"
        }
      ],
      "description": "How the revolve combines with existing bodies. Default: new."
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
    "profiles": {
      "$ref": "#/$defs/Profiles",
      "description": "Which of the sketch's profiles to revolve. Default: every drawn profile, a loop inside\nanother its hole, worked out again from the sketch on every rebuild. Ignored when `face`\nis given."
    },
    "sketch": {
      "$ref": "#/$defs/IdOrName",
      "description": "The sketch to revolve, by id or name. Default: the active sketch, else the last one.\nIgnored when `face` is given."
    },
    "symmetric": {
      "default": null,
      "description": "When true, the same as `direction: symmetric`.",
      "type": [
        "boolean",
        "null"
      ]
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
      "description": "The bodies a join, cut or intersect works on. Default for a join from a body's face, or\nfrom a sketch on one: that body. Explicit `targets` or `participants` replace it."
    },
    "to": {
      "anyOf": [
        {
          "anyOf": [
            {
              "$ref": "#/$defs/Point3"
            },
            {
              "description": "A plane, followed when it moves: XY, XZ, YZ or a construction plane's name. A plane through the revolve's axis stops it at the first half of the plane it meets, turning its own way; a plane that does not hold the axis ends the solid in that plane, each point of the profile turning until it meets it.",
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
              "description": "A construction point by name: the revolve turns to it, and follows it when it moves.",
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
              "description": "A point of another sketch, by the sketch's id or name and the point's id: the revolve turns to it, and follows it (and its part) when it moves.",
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
          "anyOf": [
            {
              "required": [
                "body",
                "index"
              ]
            },
            {
              "not": {
                "anyOf": [
                  {
                    "required": [
                      "body"
                    ]
                  },
                  {
                    "required": [
                      "index"
                    ]
                  }
                ]
              }
            }
          ],
          "description": "A planar face of a body {\"face\": [x, y, z] in world coordinates, \"body\"?, \"index\"?, \"path\"?, \"fixed\"?}: the solid ends in the face's plane, each point of the profile turning until it meets it, and follows the face as the model changes (\"fixed\": true keeps the plane where the face is now). \"body\" and \"index\" pick the face exactly and go together; \"path\" is the occurrence path of the body's placement, at most 64 ids.",
          "properties": {
            "body": {
              "minLength": 1,
              "type": "string"
            },
            "face": {
              "$ref": "#/$defs/Point3"
            },
            "fixed": {
              "type": "boolean"
            },
            "index": {
              "maximum": 18446744073709551615,
              "minimum": 0,
              "type": "integer"
            },
            "path": {
              "items": {
                "maximum": 18446744073709551615,
                "minimum": 1,
                "type": "integer"
              },
              "maxItems": 64,
              "type": "array"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        }
      ],
      "description": "Turn until this face, vertex or point (To Object), or a plane or a construction point,\nfollowed when it moves. A plane that does not hold the axis, or a planar face\n(`{face: [x, y, z]}`), ends the solid in its plane. Takes the place of `angle`, `angle2`\nand `direction`."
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
    }
  },
  "required": [
    "axis"
  ],
  "title": "RevolveParams",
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
axis: sketch line id | x | y (sketch axes) | X|Y|Z (world) | {type: world, axis: X|Y|Z} (as returned by timeline.inspect) | {sketch, curve} (a line of another sketch, followed in that sketch) | construction axis name (followed when edited) | {origin, dir} (origin: numbers or length expressions, followed when parameters change) | {edge|face: [x,y,z]} (a straight or circular edge, or a cylinder, cone or torus face: about its axis, followed as the model changes); angle?: expr (default 360 deg; positive turns the profile towards the sketch normal's side, whichever way the axis points); angle2?: expr (Two Sides: the other side's angle); direction?: symmetric (angle split either side, independent of axis direction); convention?: sketch_normal|legacy_axis_start (default sketch_normal; legacy retains older angular starts); to?: [x,y,z] (To Object: turn until that face, vertex or point), or a plane or construction point the revolve follows when it moves: {plane: XY|name} or a plane's name (a plane through the axis: turns to the first half of it met; a plane that does not hold the axis: the solid ends in it, each point of the profile turning until it meets it), {construct_point: name}, or {face:[x,y,z]} (a planar face, whose plane the solid ends in, as a plane that does not hold the axis); sketch?, profiles? | face: [x,y,z] (a planar body face as the profile) and face_body?: name (whose face, where faces of several bodies meet) and fixed?: true (the face's plane as a fixed plane, as solid.extrude's), operation?: new|join|cut|intersect|new_component (new_component: the new body in a new component under the active one, which stays active; the feature belongs to that component), component_name?: string (with new_component: the component's name; default Component1, Component2…), new_component?: bool (true: as operation new_component; false, in timeline.redefine: take the feature out of the component it started), touching?, keep_removed?: bool (as solid.extrude's), targets?; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab); all_bodies_touched?: bool (the window's All. True with no targets: a Join, Cut or Intersect takes no default of the command's own, such as the body a profile's face is on or only the shown bodies, and changes every body it touches at each rebuild, hidden or not; a command with no such default works as without it); with all_bodies_touched, a Cut or Intersect from a profile on the face of a body in a component inside the active one still changes only the bodies of that component
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "revolve",
  "id": "solid.revolve",
  "label": "Revolve",
  "panel": "CREATE",
  "params": "axis: sketch line id | x | y (sketch axes) | X|Y|Z (world) | {type: world, axis: X|Y|Z} (as returned by timeline.inspect) | {sketch, curve} (a line of another sketch, followed in that sketch) | construction axis name (followed when edited) | {origin, dir} (origin: numbers or length expressions, followed when parameters change) | {edge|face: [x,y,z]} (a straight or circular edge, or a cylinder, cone or torus face: about its axis, followed as the model changes); angle?: expr (default 360 deg; positive turns the profile towards the sketch normal's side, whichever way the axis points); angle2?: expr (Two Sides: the other side's angle); direction?: symmetric (angle split either side, independent of axis direction); convention?: sketch_normal|legacy_axis_start (default sketch_normal; legacy retains older angular starts); to?: [x,y,z] (To Object: turn until that face, vertex or point), or a plane or construction point the revolve follows when it moves: {plane: XY|name} or a plane's name (a plane through the axis: turns to the first half of it met; a plane that does not hold the axis: the solid ends in it, each point of the profile turning until it meets it), {construct_point: name}, or {face:[x,y,z]} (a planar face, whose plane the solid ends in, as a plane that does not hold the axis); sketch?, profiles? | face: [x,y,z] (a planar body face as the profile) and face_body?: name (whose face, where faces of several bodies meet) and fixed?: true (the face's plane as a fixed plane, as solid.extrude's), operation?: new|join|cut|intersect|new_component (new_component: the new body in a new component under the active one, which stays active; the feature belongs to that component), component_name?: string (with new_component: the component's name; default Component1, Component2…), new_component?: bool (true: as operation new_component; false, in timeline.redefine: take the feature out of the component it started), touching?, keep_removed?: bool (as solid.extrude's), targets?; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab); all_bodies_touched?: bool (the window's All. True with no targets: a Join, Cut or Intersect takes no default of the command's own, such as the body a profile's face is on or only the shown bodies, and changes every body it touches at each rebuild, hidden or not; a command with no such default works as without it); with all_bodies_touched, a Cut or Intersect from a profile on the face of a body in a component inside the active one still changes only the bodies of that component",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": false,
      "label": "Revolve",
      "tab": "Model"
    }
  ],
  "shortcut": null,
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified, output: modified |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | unchanged | input: modified, output: modified |
| 0.54.1 | unchanged | input: modified |
| 0.53.0 | unchanged | input: modified |
| 0.52.0 | unchanged | input: modified |
| 0.50.0 | unchanged | input: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
