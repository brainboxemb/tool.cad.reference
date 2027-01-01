{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "solid.combine",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/solid.combine.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/solid.combine.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/solid.combine.json)

## Input JSON Schema

Combine bodies: join the tool bodies to the target, cut them from it, or keep only the space the target shares with them. Whether each body exists stays the handler's to check.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` target ` | ` string ` | Yes | The body the tools combine with, by name. |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` component_name ` | ` string \| null ` | No | With \`new\_component\`: the new component's name. Default: the target's name and " Combined". | default: ` null ` |
| ` keep_tools ` | ` boolean \| null ` | No | Keep the tool bodies as they are. Default: false (the combine uses them up). | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` new_component ` | ` boolean \| null ` | No | Move the result into a new component, made for it. Default: false. | default: ` null ` |
| ` offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | A cut only: how far each tool is grown along its faces' outward normals before it cuts (negative: shrunk, for a press fit), so the cut leaves that clearance round it. The tool bodies themselves are not changed. Default: 0. |  |
| ` offset_edges ` | [` OffsetEdges `](#input-json-schema-type-offsetedges) \| ` null ` | No | With \`offset\`: what the grown tool's convex edges become. Default: sharp. |  |
| ` offset_faces ` | [` ToolFaces `](#input-json-schema-type-toolfaces) \| ` null ` | No | With \`offset\`: points on the tool faces that move; the other faces, and tools with none of them, cut as they are. Default: every face of every tool. |  |
| ` offset_radius ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | With \`offset\_edges: round\`: the radius of the rounds. Default: the offset's size. |  |
| ` operation ` | [` CombineOperation `](#input-json-schema-type-combineoperation) \| ` null ` | No | What the tools do to the target. Default: join. |  |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` placement ` | ` array \| null ` | No | Where the one tool goes against the target: 1 to 32 assembly constraints between a reference on the target and one on the tool. The boolean uses a copy of the tool moved to where they put it, worked out again on every rebuild; the tool body stays where it is. Needs exactly one tool. Default: the tool is combined where it is. | minItems: ` 1 `; maxItems: ` 32 ` |
| ` tool_features ` | [` FeatureRefListNonEmpty `](#input-json-schema-type-featurereflistnonempty) \| ` null ` | No | Upstream features whose live created bodies are dynamically combined as tools. |  |
| ` tools ` | ` string ` \| ` array ` of (` string `) | No | The bodies combined with the target, by name: a name, or a list of one or more names (at most 10000). |  |
| ` touching ` | [` Touching `](#input-json-schema-type-touching) \| ` null ` | No | What a join makes of pieces that share no face. Default: separate. |  |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` offset_edges `

- ` anyOf 1 ` — [` OffsetEdges `](#input-json-schema-type-offsetedges)
- ` anyOf 2 ` — ` null `

### Structure: ` offset_faces `

- ` anyOf 1 ` — [` ToolFaces `](#input-json-schema-type-toolfaces)
- ` anyOf 2 ` — ` null `

### Structure: ` offset_radius `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` operation `

- ` anyOf 1 ` — [` CombineOperation `](#input-json-schema-type-combineoperation)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` placement `

- ` Array item ` — [` CombineConstraintParam `](#input-json-schema-type-combineconstraintparam)

### Structure: ` tool_features `

- ` anyOf 1 ` — [` FeatureRefListNonEmpty `](#input-json-schema-type-featurereflistnonempty)
- ` anyOf 2 ` — ` null `

### Structure: ` tools `

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Structure: ` touching `

- ` anyOf 1 ` — [` Touching `](#input-json-schema-type-touching)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type BetweenFacesSnap

` string ` \| ` object `

A snap reference on the same occurrence whose resolved point is projected onto the midplane between \`faces\`: a named joint origin or an origin object (face, circle, edge, point, sketch, plane, axis or frame), not another \`faces\`.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type CombineConstraintParam

` object `

One constraint of a Combine's \`placement\` (#23542): a rule between a reference on the target and one on the tool, as \`assembly.constraint.create\` takes its \`a\` and \`b\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` target ` | [` CombineRefArg `](#input-json-schema-type-combinerefarg) | Yes | The reference on the target, which stays: a joint origin as joint.create takes a side. |  |
| ` tool ` | [` CombineRefArg `](#input-json-schema-type-combinerefarg) | Yes | The reference on the tool, which moves. |  |
| ` type ` | [` ConstraintType `](#input-json-schema-type-constrainttype) | Yes | The rule, as assembly.constraint.create takes it. |  |
| ` angle ` | [` JointValue `](#input-json-schema-type-jointvalue) \| ` null ` | No | An angle rule's angle, in degrees or an expression (needed for angle). |  |
| ` flip ` | ` boolean \| null ` | No | Turn the tool over: its reference along the target's instead of the way the rule puts it. Default: a mate is against, a flush along, the others as the bodies face now. | default: ` null ` |
| ` offset ` | [` JointValue `](#input-json-schema-type-jointvalue) \| ` null ` | No | The gap from the target's reference to the tool's, in mm or an expression (needed for distance; a tangent's is on top of the radius). Default: 0. |  |


#### Input JSON Schema type CombineOperation

` string `

What the tools do to the target: join (the default), cut or intersect. The others are aliases. Matching ignores case, spaces, '\_' and '-'. enum: ` ["join", "cut", "intersect", "union", "add", "subtract", "difference", "intersection"] `


#### Input JSON Schema type CombineRefArg

[` JointOriginArg `](#input-json-schema-type-jointoriginarg) \| ` object `

A reference: a joint origin as joint.create takes a side, or one as the Combine feature saves it (\{occurrence, inside?, snap\}).

- ` anyOf 1 ` — [` JointOriginArg `](#input-json-schema-type-jointoriginarg)
- ` anyOf 2 ` — ` object `
    - ` inside ` — ` array ` of (` integer `)
        - ` Array item ` — ` integer `: minimum: ` 0 `
    - ` occurrence ` — ` integer ` (required in this object): minimum: ` 0 `
    - ` snap ` — ` object ` (required in this object)

#### Input JSON Schema type ConstraintType

` string `

The rule: mate (two planes against each other), flush (two planes facing the same way), distance (a plane or a point \`offset\` from a plane), concentric (two round faces on one axis), insert (two round edges at one centre: only a turn is left), parallel, perpendicular, angle (two planes or axes), tangent (a cylinder resting on a plane), point\_on\_axis, or center (a plane aligned to the midplane of two parallel faces; at least one side needs \`faces\`). Case, spaces, \`\_\` and \`-\` are ignored; coincident, axis and centered are also taken. minLength: ` 1 `


#### Input JSON Schema type FaceRef

[` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` string `

A face: a point in mm on it (\[x, y, z\], \{"x", "y", "z"\} or \{"point": \[x, y, z\]\}), or its name as model.faces lists it (at most 512 bytes of UTF-8).

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` object `
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 3 ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `

#### Input JSON Schema type FeatureRefListNonEmpty

` integer \| string ` \| ` array ` of (` integer \| string `)

Upstream feature(s), by id or name, whose live created bodies are dynamically selected.

- ` anyOf 1 ` — ` integer \| string `: A feature by id (a whole number) or by name. minimum: ` 0 `
- ` anyOf 2 ` — ` array ` of (` integer \| string `): minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` integer \| string `: A feature by id (a whole number) or by name. minimum: ` 0 `

#### Input JSON Schema type JointOriginArg

` string ` \| ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified `

A joint origin: the name of a joint origin made with joint.origin, or an object that says where it is, in world coordinates. Give one of face, circle, edge, point, sketch (with point or curve), plane or axis (a point \[x, y, z\]; for face and circle also a face's name; a plane or axis by name or definition object), faces (two points, one on each of two faces of one part: the plane midway between them, with optional \`snap\` projected onto that midplane), or a frame \{origin, z, x?\}.

- ` anyOf 1 ` — ` string `: The name of a joint origin.
- ` anyOf 2 ` — ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified `
    - ` axis ` — ` string ` \| ` object `: The axis to sit on: "X", "Y" or "Z", "o:\<ids\>/origin/\<item\>" (a placement's origin axis), a construction axis's name, or an axis definition object.
        - ` anyOf 1 ` — ` string `: minLength: ` 1 `
        - ` anyOf 2 ` — ` object `
    - ` body ` — ` string `: The body the origin is on, by its name as model.bodies lists it: the origin goes on that body's placement, even where another part is as near the point (a copy's name says which copy; the body's own name, its placement nearest the point). With occurrence or path: a body of that placement. Also the body a face name is on.
    - ` circle ` — ` array ` of (` number `) \| ` object ` \| ` string `: The centre of a round end: a point \[x, y, z\] on its wall, rim or centre, or the round face's name. The usual form for a screw, pin or shaft in a hole: it follows the hole when the part changes.
        - ` anyOf 1 ` — ` array ` of (` number `) \| ` object `
            - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 2 ` — ` object `
                - Further nesting: see exact JSON Schema.
        - ` anyOf 2 ` — ` string `
    - ` corner ` — ` array ` of (` number `) \| ` object `: An edge origin: a point near one end of the edge, for the corner there.
        - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` anyOf 2 ` — ` object `
            - ` x ` — ` number ` (required in this object)
            - ` y ` — ` number ` (required in this object)
            - ` z ` — ` number ` (required in this object)
    - ` curve ` — ` string `: With sketch: a circle, arc or ellipse curve id whose centre the origin snaps to. minLength: ` 1 `
    - ` edge ` — ` array ` of (` number `) \| ` object `: A point \[x, y, z\] on an edge of a planar face: the edge's middle. On a round edge it is a point on the rim, not the centre: use circle for a hole.
        - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` anyOf 2 ` — ` object `
            - ` x ` — ` number ` (required in this object)
            - ` y ` — ` number ` (required in this object)
            - ` z ` — ` number ` (required in this object)
    - ` end ` — ` string `: A circle's end: the name of the face across its rim there.
    - ` face ` — ` array ` of (` number `) \| ` object ` \| ` string `: The centre of a planar face, or a round end of a round face: a point on it \[x, y, z\], or its name. A planar face's centre moves with the face's outline, not with a hole in it.
        - ` anyOf 1 ` — ` array ` of (` number `) \| ` object `
            - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 2 ` — ` object `
                - Further nesting: see exact JSON Schema.
        - ` anyOf 2 ` — ` string `
    - ` faces ` — ` array ` of ([` WorldPoint `](#input-json-schema-type-worldpoint)): Two distinct parallel planar faces of one occurrence, a world point on each. Defines the midplane, independent of their order. Do not also give another reference, x or z.
        - ` allOf 1 ` — ` array ` of ([` WorldPoint `](#input-json-schema-type-worldpoint)): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — [` WorldPoint `](#input-json-schema-type-worldpoint)
    - ` frame ` — ` object `: An explicit frame \{origin: \[x, y, z\], z: \[x, y, z\], x?: \[x, y, z\]\}.
    - ` occurrence ` — ` number \| string `: The occurrence the origin is on, by id or name. Default: the placement of \`body\`, else found from the point, or the named face's or sketch's component.
    - ` on ` — ` array ` of (` number `) \| ` object `: An edge origin: a point on the face to use.
        - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` anyOf 2 ` — ` object `
            - ` x ` — ` number ` (required in this object)
            - ` y ` — ` number ` (required in this object)
            - ` z ` — ` number ` (required in this object)
    - ` past_chamfer ` — ` boolean `: For a circle on a hole's cylindrical wall: reach the flat end over widening internal cones. Default false. default: ` false `
    - ` path ` — [` OccurrencePath `](#input-json-schema-type-occurrencepath) \| ` null `: The placement picked, as occurrence ids from the top of the assembly down to occurrence: says which copy of a sub-assembly placed more than once.
        - ` anyOf 1 ` — [` OccurrencePath `](#input-json-schema-type-occurrencepath)
        - ` anyOf 2 ` — ` null `
    - ` plane ` — ` string ` \| ` object `: The plane to sit on: "XY", "XZ" or "YZ" (the design's own), "o:\<ids\>/origin/\<item\>" (a placement's origin plane), a construction plane's name, or a plane definition object.
        - ` anyOf 1 ` — ` string `: minLength: ` 1 `
        - ` anyOf 2 ` — ` object `
    - ` point ` — ` array ` of (` number `) \| ` object ` \| ` string `: A point \[x, y, z\], fixed in the part unless slot\_faces names a slot opening (use circle for a hole). Or with sketch a sketch point id (e.g. "c1.center", "p1", "origin"), which follows the sketch.
        - ` anyOf 1 ` — ` array ` of (` number `) \| ` object `
            - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 2 ` — ` object `
                - Further nesting: see exact JSON Schema.
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `
    - ` sketch ` — ` number \| string `: A sketch on the component, by id or name, paired with point or curve.
    - ` slot_faces ` — ` array ` of (` string `): With point, follow the middle of one straight slot. Name the face around the opening, then both round walls. minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 16384 `
    - ` snap ` — [` BetweenFacesSnap `](#input-json-schema-type-betweenfacessnap) \| ` null `: With \`faces\`: an optional snap reference on the same occurrence whose resolved point is projected onto the midplane.
        - ` allOf 1 ` — [` BetweenFacesSnap `](#input-json-schema-type-betweenfacessnap) \| ` null `
            - ` anyOf 1 ` — [` BetweenFacesSnap `](#input-json-schema-type-betweenfacessnap)
            - ` anyOf 2 ` — ` null `
    - ` x ` — ` array ` of (` number `) \| ` object ` \| ` string ` \| ` object ` \| ` null `: The frame's turn about z: a direction \[x, y, z\], a face's name or \{face: \[x, y, z\]\}. Null is omitted.
        - ` anyOf 1 ` — ` array ` of (` number `) \| ` object `
            - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 2 ` — ` object `
                - Further nesting: see exact JSON Schema.
        - ` anyOf 2 ` — ` string `
        - ` anyOf 3 ` — ` object `
        - ` anyOf 4 ` — ` null `
    - ` z ` — ` array ` of (` number `) \| ` object ` \| ` null `: The frame's z axis, a direction \[x, y, z\], where it is not the face's normal. Null is omitted.
        - ` anyOf 1 ` — ` array ` of (` number `) \| ` object `
            - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 2 ` — ` object `
                - Further nesting: see exact JSON Schema.
        - ` anyOf 2 ` — ` null `
    - ` allOf 1 ` — ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified `
        - ` anyOf 1 ` — ` not specified `
        - ` anyOf 2 ` — ` not specified ` & ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified `
            - ` allOf 1 ` — ` not specified `
                - Further nesting: see exact JSON Schema.
            - ` allOf 2 ` — ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified `
                - Further nesting: see exact JSON Schema.
    - ` allOf 2 ` — ` not specified ` \| ` not specified `
        - ` anyOf 1 ` — ` not specified `
            - ` snap ` — ` null `
        - ` anyOf 2 ` — ` not specified `
            - ` x ` — ` null `
            - ` z ` — ` null `

#### Input JSON Schema type JointValue

` number ` \| ` string `

A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as "width / 2" or "30 deg".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

An exact placement path: 1 to 64 occurrence ids from the root down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

#### Input JSON Schema type OffsetEdges

` string `

What a grown tool's convex edges become: sharp (the default) extends the grown faces until they meet; round rounds each convex edge with the offset as its radius. enum: ` ["sharp", "round"] `


#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type ToolFaces

` array ` of ([` FaceRef `](#input-json-schema-type-faceref))

The tool faces that move, one entry on each: a point on the face or its name. minItems: ` 1 `; maxItems: ` 1000 `

- ` Array item ` — [` FaceRef `](#input-json-schema-type-faceref)

#### Input JSON Schema type Touching

` string `

What a join makes of pieces that share no face: separate (the default) makes each piece that touches another only along an edge or at a point a body of its own and keeps pieces that touch nothing in one body; one\_body keeps every piece in one body. enum: ` ["separate", "one_body"] `


#### Input JSON Schema type WorldPoint

` array ` of (` number `) \| ` object `

A point \[x, y, z\] in mm, or \{x, y, z\}, each number below 1e9 in size.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object)
    - ` y ` — ` number ` (required in this object)
    - ` z ` — ` number ` (required in this object)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "BetweenFacesSnap": {
      "anyOf": [
        {
          "minLength": 1,
          "type": "string"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "faces"
                ]
              },
              {
                "required": [
                  "snap"
                ]
              }
            ]
          },
          "type": "object"
        }
      ],
      "description": "A snap reference on the same occurrence whose resolved point is projected onto the midplane between `faces`: a named joint origin or an origin object (face, circle, edge, point, sketch, plane, axis or frame), not another `faces`."
    },
    "CombineConstraintParam": {
      "additionalProperties": false,
      "description": "One constraint of a Combine's `placement` (#23542): a rule between a reference on the target\nand one on the tool, as `assembly.constraint.create` takes its `a` and `b`.",
      "properties": {
        "angle": {
          "anyOf": [
            {
              "$ref": "#/$defs/JointValue"
            },
            {
              "type": "null"
            }
          ],
          "description": "An angle rule's angle, in degrees or an expression (needed for angle)."
        },
        "flip": {
          "default": null,
          "description": "Turn the tool over: its reference along the target's instead of the way the rule puts it.\nDefault: a mate is against, a flush along, the others as the bodies face now.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "offset": {
          "anyOf": [
            {
              "$ref": "#/$defs/JointValue"
            },
            {
              "type": "null"
            }
          ],
          "description": "The gap from the target's reference to the tool's, in mm or an expression (needed for\ndistance; a tangent's is on top of the radius). Default: 0."
        },
        "target": {
          "$ref": "#/$defs/CombineRefArg",
          "description": "The reference on the target, which stays: a joint origin as joint.create takes a side."
        },
        "tool": {
          "$ref": "#/$defs/CombineRefArg",
          "description": "The reference on the tool, which moves."
        },
        "type": {
          "$ref": "#/$defs/ConstraintType",
          "description": "The rule, as assembly.constraint.create takes it."
        }
      },
      "required": [
        "type",
        "target",
        "tool"
      ],
      "type": "object"
    },
    "CombineOperation": {
      "description": "What the tools do to the target: join (the default), cut or intersect. The others are aliases. Matching ignores case, spaces, '_' and '-'.",
      "enum": [
        "join",
        "cut",
        "intersect",
        "union",
        "add",
        "subtract",
        "difference",
        "intersection"
      ],
      "type": "string"
    },
    "CombineRefArg": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointOriginArg"
        },
        {
          "properties": {
            "inside": {
              "items": {
                "minimum": 0,
                "type": "integer"
              },
              "type": "array"
            },
            "occurrence": {
              "minimum": 0,
              "type": "integer"
            },
            "snap": {
              "type": "object"
            }
          },
          "required": [
            "occurrence",
            "snap"
          ],
          "type": "object"
        }
      ],
      "description": "A reference: a joint origin as joint.create takes a side, or one as the Combine feature saves it ({occurrence, inside?, snap})."
    },
    "ConstraintType": {
      "description": "The rule: mate (two planes against each other), flush (two planes facing the same way), distance (a plane or a point `offset` from a plane), concentric (two round faces on one axis), insert (two round edges at one centre: only a turn is left), parallel, perpendicular, angle (two planes or axes), tangent (a cylinder resting on a plane), point_on_axis, or center (a plane aligned to the midplane of two parallel faces; at least one side needs `faces`). Case, spaces, `_` and `-` are ignored; coincident, axis and centered are also taken.",
      "minLength": 1,
      "type": "string"
    },
    "FaceRef": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "properties": {
            "point": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "point"
          ],
          "type": "object"
        },
        {
          "maxLength": 512,
          "minLength": 1,
          "type": "string"
        }
      ],
      "description": "A face: a point in mm on it ([x, y, z], {\"x\", \"y\", \"z\"} or {\"point\": [x, y, z]}), or its name as model.faces lists it (at most 512 bytes of UTF-8)."
    },
    "FeatureRefListNonEmpty": {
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
          "minItems": 1,
          "type": "array"
        }
      ],
      "description": "Upstream feature(s), by id or name, whose live created bodies are dynamically selected."
    },
    "JointOriginArg": {
      "anyOf": [
        {
          "description": "The name of a joint origin.",
          "type": "string"
        },
        {
          "allOf": [
            {
              "anyOf": [
                {
                  "not": {
                    "properties": {
                      "x": {
                        "anyOf": [
                          {
                            "required": [
                              "reference"
                            ]
                          },
                          {
                            "required": [
                              "planar_face"
                            ]
                          }
                        ],
                        "type": "object"
                      }
                    },
                    "required": [
                      "x"
                    ],
                    "type": "object"
                  }
                },
                {
                  "allOf": [
                    {
                      "properties": {
                        "x": {
                          "anyOf": [
                            {
                              "additionalProperties": false,
                              "properties": {
                                "reference": {
                                  "anyOf": [
                                    {
                                      "additionalProperties": false,
                                      "properties": {
                                        "name": {
                                          "maxLength": 512,
                                          "minLength": 1,
                                          "type": "string"
                                        },
                                        "type": {
                                          "enum": [
                                            "edge"
                                          ]
                                        }
                                      },
                                      "required": [
                                        "type",
                                        "name"
                                      ],
                                      "type": "object"
                                    },
                                    {
                                      "additionalProperties": false,
                                      "properties": {
                                        "name": {
                                          "maxLength": 512,
                                          "minLength": 1,
                                          "type": "string"
                                        },
                                        "type": {
                                          "enum": [
                                            "cylinder"
                                          ]
                                        }
                                      },
                                      "required": [
                                        "type",
                                        "name"
                                      ],
                                      "type": "object"
                                    },
                                    {
                                      "additionalProperties": false,
                                      "properties": {
                                        "end": {
                                          "maxLength": 512,
                                          "minLength": 1,
                                          "type": "string"
                                        },
                                        "name": {
                                          "maxLength": 512,
                                          "minLength": 1,
                                          "type": "string"
                                        },
                                        "type": {
                                          "enum": [
                                            "circle_center"
                                          ]
                                        }
                                      },
                                      "required": [
                                        "type",
                                        "name",
                                        "end"
                                      ],
                                      "type": "object"
                                    },
                                    {
                                      "additionalProperties": false,
                                      "properties": {
                                        "feature": {
                                          "minimum": 1,
                                          "type": "integer"
                                        },
                                        "type": {
                                          "enum": [
                                            "construction"
                                          ]
                                        }
                                      },
                                      "required": [
                                        "type",
                                        "feature"
                                      ],
                                      "type": "object"
                                    },
                                    {
                                      "additionalProperties": false,
                                      "properties": {
                                        "feature": {
                                          "minimum": 1,
                                          "type": "integer"
                                        },
                                        "type": {
                                          "enum": [
                                            "construction_plane"
                                          ]
                                        }
                                      },
                                      "required": [
                                        "type",
                                        "feature"
                                      ],
                                      "type": "object"
                                    },
                                    {
                                      "additionalProperties": false,
                                      "properties": {
                                        "curve": {
                                          "maxLength": 512,
                                          "minLength": 1,
                                          "type": "string"
                                        },
                                        "sketch": {
                                          "minimum": 1,
                                          "type": "integer"
                                        },
                                        "type": {
                                          "enum": [
                                            "sketch_line"
                                          ]
                                        }
                                      },
                                      "required": [
                                        "type",
                                        "sketch",
                                        "curve"
                                      ],
                                      "type": "object"
                                    },
                                    {
                                      "additionalProperties": false,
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
                                            "origin_axis"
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
                                      "additionalProperties": false,
                                      "properties": {
                                        "plane": {
                                          "enum": [
                                            "XY",
                                            "XZ",
                                            "YZ"
                                          ]
                                        },
                                        "type": {
                                          "enum": [
                                            "origin_plane"
                                          ]
                                        }
                                      },
                                      "required": [
                                        "type",
                                        "plane"
                                      ],
                                      "type": "object"
                                    }
                                  ]
                                },
                                "reverse": {
                                  "type": "boolean"
                                }
                              },
                              "required": [
                                "reference"
                              ],
                              "type": "object"
                            },
                            {
                              "additionalProperties": false,
                              "properties": {
                                "planar_face": {
                                  "maxLength": 512,
                                  "minLength": 1,
                                  "type": "string"
                                },
                                "reverse": {
                                  "type": "boolean"
                                }
                              },
                              "required": [
                                "planar_face"
                              ],
                              "type": "object"
                            }
                          ]
                        }
                      }
                    },
                    {
                      "anyOf": [
                        {
                          "required": [
                            "sketch"
                          ]
                        },
                        {
                          "required": [
                            "plane"
                          ]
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
                                  "point"
                                ]
                              }
                            ]
                          },
                          "required": [
                            "axis"
                          ]
                        },
                        {
                          "properties": {
                            "face": {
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
                                  "properties": {
                                    "x": {
                                      "type": "number"
                                    },
                                    "y": {
                                      "type": "number"
                                    },
                                    "z": {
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
                                  "type": "string"
                                }
                              ]
                            }
                          },
                          "required": [
                            "face"
                          ]
                        },
                        {
                          "properties": {
                            "circle": {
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
                                  "properties": {
                                    "x": {
                                      "type": "number"
                                    },
                                    "y": {
                                      "type": "number"
                                    },
                                    "z": {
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
                                  "type": "string"
                                }
                              ]
                            }
                          },
                          "required": [
                            "circle"
                          ]
                        }
                      ]
                    }
                  ]
                }
              ]
            },
            {
              "anyOf": [
                {
                  "not": {
                    "required": [
                      "faces"
                    ]
                  },
                  "properties": {
                    "snap": {
                      "type": "null"
                    }
                  }
                },
                {
                  "not": {
                    "anyOf": [
                      {
                        "required": [
                          "face"
                        ]
                      },
                      {
                        "required": [
                          "circle"
                        ]
                      },
                      {
                        "required": [
                          "edge"
                        ]
                      },
                      {
                        "required": [
                          "point"
                        ]
                      },
                      {
                        "required": [
                          "frame"
                        ]
                      },
                      {
                        "required": [
                          "plane"
                        ]
                      },
                      {
                        "required": [
                          "axis"
                        ]
                      },
                      {
                        "required": [
                          "sketch"
                        ]
                      },
                      {
                        "required": [
                          "curve"
                        ]
                      },
                      {
                        "required": [
                          "end"
                        ]
                      }
                    ]
                  },
                  "properties": {
                    "x": {
                      "type": "null"
                    },
                    "z": {
                      "type": "null"
                    }
                  },
                  "required": [
                    "faces"
                  ]
                }
              ]
            }
          ],
          "properties": {
            "axis": {
              "anyOf": [
                {
                  "minLength": 1,
                  "type": "string"
                },
                {
                  "type": "object"
                }
              ],
              "description": "The axis to sit on: \"X\", \"Y\" or \"Z\", \"o:<ids>/origin/<item>\" (a placement's origin axis), a construction axis's name, or an axis definition object."
            },
            "body": {
              "description": "The body the origin is on, by its name as model.bodies lists it: the origin goes on that body's placement, even where another part is as near the point (a copy's name says which copy; the body's own name, its placement nearest the point). With occurrence or path: a body of that placement. Also the body a face name is on.",
              "type": "string"
            },
            "circle": {
              "anyOf": [
                {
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
                      "properties": {
                        "x": {
                          "type": "number"
                        },
                        "y": {
                          "type": "number"
                        },
                        "z": {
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
                  ]
                },
                {
                  "type": "string"
                }
              ],
              "description": "The centre of a round end: a point [x, y, z] on its wall, rim or centre, or the round face's name. The usual form for a screw, pin or shaft in a hole: it follows the hole when the part changes."
            },
            "corner": {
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
                  "properties": {
                    "x": {
                      "type": "number"
                    },
                    "y": {
                      "type": "number"
                    },
                    "z": {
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
              "description": "An edge origin: a point near one end of the edge, for the corner there."
            },
            "curve": {
              "description": "With sketch: a circle, arc or ellipse curve id whose centre the origin snaps to.",
              "minLength": 1,
              "type": "string"
            },
            "edge": {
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
                  "properties": {
                    "x": {
                      "type": "number"
                    },
                    "y": {
                      "type": "number"
                    },
                    "z": {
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
              "description": "A point [x, y, z] on an edge of a planar face: the edge's middle. On a round edge it is a point on the rim, not the centre: use circle for a hole."
            },
            "end": {
              "description": "A circle's end: the name of the face across its rim there.",
              "type": "string"
            },
            "face": {
              "anyOf": [
                {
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
                      "properties": {
                        "x": {
                          "type": "number"
                        },
                        "y": {
                          "type": "number"
                        },
                        "z": {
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
                  ]
                },
                {
                  "type": "string"
                }
              ],
              "description": "The centre of a planar face, or a round end of a round face: a point on it [x, y, z], or its name. A planar face's centre moves with the face's outline, not with a hole in it."
            },
            "faces": {
              "allOf": [
                {
                  "items": {
                    "$ref": "#/$defs/WorldPoint"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                }
              ],
              "description": "Two distinct parallel planar faces of one occurrence, a world point on each. Defines the midplane, independent of their order. Do not also give another reference, x or z."
            },
            "frame": {
              "description": "An explicit frame {origin: [x, y, z], z: [x, y, z], x?: [x, y, z]}.",
              "type": "object"
            },
            "occurrence": {
              "description": "The occurrence the origin is on, by id or name. Default: the placement of `body`, else found from the point, or the named face's or sketch's component.",
              "type": [
                "number",
                "string"
              ]
            },
            "on": {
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
                  "properties": {
                    "x": {
                      "type": "number"
                    },
                    "y": {
                      "type": "number"
                    },
                    "z": {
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
              "description": "An edge origin: a point on the face to use."
            },
            "past_chamfer": {
              "default": false,
              "description": "For a circle on a hole's cylindrical wall: reach the flat end over widening internal cones. Default false.",
              "type": "boolean"
            },
            "path": {
              "anyOf": [
                {
                  "$ref": "#/$defs/OccurrencePath"
                },
                {
                  "type": "null"
                }
              ],
              "description": "The placement picked, as occurrence ids from the top of the assembly down to occurrence: says which copy of a sub-assembly placed more than once."
            },
            "plane": {
              "anyOf": [
                {
                  "minLength": 1,
                  "type": "string"
                },
                {
                  "type": "object"
                }
              ],
              "description": "The plane to sit on: \"XY\", \"XZ\" or \"YZ\" (the design's own), \"o:<ids>/origin/<item>\" (a placement's origin plane), a construction plane's name, or a plane definition object."
            },
            "point": {
              "anyOf": [
                {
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
                      "properties": {
                        "x": {
                          "type": "number"
                        },
                        "y": {
                          "type": "number"
                        },
                        "z": {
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
                  ]
                },
                {
                  "minLength": 1,
                  "type": "string"
                }
              ],
              "description": "A point [x, y, z], fixed in the part unless slot_faces names a slot opening (use circle for a hole). Or with sketch a sketch point id (e.g. \"c1.center\", \"p1\", \"origin\"), which follows the sketch."
            },
            "sketch": {
              "description": "A sketch on the component, by id or name, paired with point or curve.",
              "type": [
                "number",
                "string"
              ]
            },
            "slot_faces": {
              "description": "With point, follow the middle of one straight slot. Name the face around the opening, then both round walls.",
              "items": {
                "maxLength": 16384,
                "minLength": 1,
                "type": "string"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "snap": {
              "allOf": [
                {
                  "anyOf": [
                    {
                      "$ref": "#/$defs/BetweenFacesSnap"
                    },
                    {
                      "type": "null"
                    }
                  ]
                }
              ],
              "description": "With `faces`: an optional snap reference on the same occurrence whose resolved point is projected onto the midplane."
            },
            "x": {
              "anyOf": [
                {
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
                      "properties": {
                        "x": {
                          "type": "number"
                        },
                        "y": {
                          "type": "number"
                        },
                        "z": {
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
                  ]
                },
                {
                  "type": "string"
                },
                {
                  "type": "object"
                },
                {
                  "type": "null"
                }
              ],
              "description": "The frame's turn about z: a direction [x, y, z], a face's name or {face: [x, y, z]}. Null is omitted."
            },
            "z": {
              "anyOf": [
                {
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
                      "properties": {
                        "x": {
                          "type": "number"
                        },
                        "y": {
                          "type": "number"
                        },
                        "z": {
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
                  ]
                },
                {
                  "type": "null"
                }
              ],
              "description": "The frame's z axis, a direction [x, y, z], where it is not the face's normal. Null is omitted."
            }
          },
          "type": "object"
        }
      ],
      "description": "A joint origin: the name of a joint origin made with joint.origin, or an object that says where it is, in world coordinates. Give one of face, circle, edge, point, sketch (with point or curve), plane or axis (a point [x, y, z]; for face and circle also a face's name; a plane or axis by name or definition object), faces (two points, one on each of two faces of one part: the plane midway between them, with optional `snap` projected onto that midplane), or a frame {origin, z, x?}."
    },
    "JointValue": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "type": "string"
        }
      ],
      "description": "A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as \"width / 2\" or \"30 deg\"."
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
    "OccurrencePath": {
      "description": "An exact placement path: 1 to 64 occurrence ids from the root down.",
      "items": {
        "maximum": 18446744073709551615,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    },
    "OffsetEdges": {
      "description": "What a grown tool's convex edges become: sharp (the default) extends the grown faces until they meet; round rounds each convex edge with the offset as its radius.",
      "enum": [
        "sharp",
        "round"
      ],
      "type": "string"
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
    "ToolFaces": {
      "description": "The tool faces that move, one entry on each: a point on the face or its name.",
      "items": {
        "$ref": "#/$defs/FaceRef"
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": "array"
    },
    "Touching": {
      "description": "What a join makes of pieces that share no face: separate (the default) makes each piece that touches another only along an edge or at a point a body of its own and keeps pieces that touch nothing in one body; one_body keeps every piece in one body.",
      "enum": [
        "separate",
        "one_body"
      ],
      "type": "string"
    },
    "WorldPoint": {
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
          "properties": {
            "x": {
              "type": "number"
            },
            "y": {
              "type": "number"
            },
            "z": {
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
      "description": "A point [x, y, z] in mm, or {x, y, z}, each number below 1e9 in size."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "tools"
      ]
    },
    {
      "required": [
        "tool_features"
      ]
    }
  ],
  "description": "Combine bodies: join the tool bodies to the target, cut them from it, or keep only the space\nthe target shares with them. Whether each body exists stays the handler's to check.",
  "properties": {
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
      "description": "With `new_component`: the new component's name. Default: the target's name and\n\" Combined\".",
      "type": [
        "string",
        "null"
      ]
    },
    "keep_tools": {
      "default": null,
      "description": "Keep the tool bodies as they are. Default: false (the combine uses them up).",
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
      "description": "Move the result into a new component, made for it. Default: false.",
      "type": [
        "boolean",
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
      "description": "A cut only: how far each tool is grown along its faces' outward normals before it cuts\n(negative: shrunk, for a press fit), so the cut leaves that clearance round it. The tool\nbodies themselves are not changed. Default: 0."
    },
    "offset_edges": {
      "anyOf": [
        {
          "$ref": "#/$defs/OffsetEdges"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `offset`: what the grown tool's convex edges become. Default: sharp."
    },
    "offset_faces": {
      "anyOf": [
        {
          "$ref": "#/$defs/ToolFaces"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `offset`: points on the tool faces that move; the other faces, and tools with none\nof them, cut as they are. Default: every face of every tool."
    },
    "offset_radius": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `offset_edges: round`: the radius of the rounds. Default: the offset's size."
    },
    "operation": {
      "anyOf": [
        {
          "$ref": "#/$defs/CombineOperation"
        },
        {
          "type": "null"
        }
      ],
      "description": "What the tools do to the target. Default: join."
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
    "placement": {
      "description": "Where the one tool goes against the target: 1 to 32 assembly constraints between a\nreference on the target and one on the tool. The boolean uses a copy of the tool moved to\nwhere they put it, worked out again on every rebuild; the tool body stays where it is.\nNeeds exactly one tool. Default: the tool is combined where it is.",
      "items": {
        "$ref": "#/$defs/CombineConstraintParam"
      },
      "maxItems": 32,
      "minItems": 1,
      "type": [
        "array",
        "null"
      ]
    },
    "target": {
      "description": "The body the tools combine with, by name.",
      "type": "string"
    },
    "tool_features": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureRefListNonEmpty"
        },
        {
          "type": "null"
        }
      ],
      "description": "Upstream features whose live created bodies are dynamically combined as tools."
    },
    "tools": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "minItems": 1,
          "type": "array"
        }
      ],
      "description": "The bodies combined with the target, by name: a name, or a list of one or more names (at most 10000)."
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
      "description": "What a join makes of pieces that share no face. Default: separate."
    }
  },
  "required": [
    "target"
  ],
  "title": "CombineParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`solid.combine\` returns: a feature command's reply, with the new component's id when \`new\_component\` moved the result into one.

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
| ` component ` | ` integer \| null ` | No | With \`new\_component\`: the id of the component the result went into. | minimum: ` 0 `; format: ` "uint64" ` |
| ` dof ` | ` integer \| null ` | No | With \`placement\`: how many degrees of freedom the rules leave the tool (0: fully placed). | minimum: ` 0 `; format: ` "uint" ` |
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
  "description": "What `solid.combine` returns: a feature command's reply, with the new component's id when\n`new_component` moved the result into one.",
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
      "description": "With `new_component`: the id of the component the result went into.",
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
    "dof": {
      "description": "With `placement`: how many degrees of freedom the rules leave the tool (0: fully placed).",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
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
  "title": "CombineResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
target: body; tools: [body]; operation?: join|cut|intersect; touching?: separate|one_body (what a join makes of pieces that share no face: separate, the default, makes each piece that touches another only along an edge or at a point a body of its own and keeps pieces that touch nothing in one body; one_body keeps every piece in one body); keep_tools?: bool; offset?: expr (cut only: each tool is grown this far along its faces' outward normals before it cuts, so the cut leaves that clearance round it; negative: shrunk, for a press fit; the tool bodies themselves are not changed; default 0); offset_edges?: sharp|round (with offset: sharp, the default, extends the grown faces until they meet; round rounds each edge between two grown faces, convex for a positive offset and concave for a negative one, so with the offset as the radius the clearance is the same everywhere); offset_faces?: [[x,y,z] points on tool faces] (with offset: only these faces move, the faces round them extended or trimmed to meet them; the other faces, and tools with none of them, cut as they are; default: every face of every tool); offset_radius?: expr (with offset_edges: round: the radius of the rounds, default the offset's size; one too large for the faces round an edge is refused as a fillet's is, naming the largest that fits); new_component?: bool (the result goes into a new component; component_name?); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "combine",
  "id": "solid.combine",
  "label": "Combine",
  "panel": "MODIFY",
  "params": "target: body; tools: [body]; operation?: join|cut|intersect; touching?: separate|one_body (what a join makes of pieces that share no face: separate, the default, makes each piece that touches another only along an edge or at a point a body of its own and keeps pieces that touch nothing in one body; one_body keeps every piece in one body); keep_tools?: bool; offset?: expr (cut only: each tool is grown this far along its faces' outward normals before it cuts, so the cut leaves that clearance round it; negative: shrunk, for a press fit; the tool bodies themselves are not changed; default 0); offset_edges?: sharp|round (with offset: sharp, the default, extends the grown faces until they meet; round rounds each edge between two grown faces, convex for a positive offset and concave for a negative one, so with the offset as the radius the clearance is the same everywhere); offset_faces?: [[x,y,z] points on tool faces] (with offset: only these faces move, the faces round them extended or trimmed to meet them; the other faces, and tools with none of them, cut as they are; default: every face of every tool); offset_radius?: expr (with offset_edges: round: the radius of the rounds, default the offset's size; one too large for the faces round an edge is refused as a fillet's is, naming the largest that fits); new_component?: bool (the result goes into a new component; component_name?); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [
    {
      "group": "Modify",
      "in_menu": true,
      "label": "Combine",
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
| 0.79.0 (current) | unchanged | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | input: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | input: modified, output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
