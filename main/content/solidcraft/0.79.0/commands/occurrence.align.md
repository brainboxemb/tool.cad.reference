{
  "referenceBackend": "solidcraft",
  "referenceCategory": "occurrence",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "occurrence.align",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/occurrence.align.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/occurrence.align.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/occurrence.align.json)

## Input JSON Schema

Align one or more component occurrence placements in world coordinates without modifying shared component geometry.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) | No | Extra turn about the target frame's Z direction in degrees or as an expression. |  |
| ` capture ` | ` boolean ` | No | Capture the aligned position immediately (default: \`true\`); \`false\` leaves it pending. |  |
| ` coaxial ` | ` boolean ` | No | Line up two round sides (circle\_center snaps) on the target's axis only, keeping the place along it (default: \`false\`, the picked rims meet). |  |
| ` flip ` | ` boolean ` | No | Flip face/plane normal alignment so normals point the same way instead of meeting opposite. |  |
| ` from ` | [` AlignPick `](#input-json-schema-type-alignpick) | No | Source point (\`\[x, y, z\]\`, \`"origin"\`, or \`\{snap, at\}\`). |  |
| ` from_face ` | [` Point3 `](#input-json-schema-type-point3) | No | Point on a planar source face in world coordinates (turns to meet \`to\_face\` or \`to\_plane\`). |  |
| ` from_frame ` | [` JointOriginArg `](#input-json-schema-type-jointoriginarg) | No | Match a pair of joint origins in world coordinates with \`match\_axes\`. |  |
| ` from_plane ` | [` AlignPlane `](#input-json-schema-type-alignplane) | No | Source plane (\`XY\`, \`XZ\`, \`YZ\`, a construction plane, or \`\{origin, normal\}\`). |  |
| ` match_axes ` | ` array ` of (` boolean `) | No | Local movements in source X/Y/Z order, translation then rotation. | minItems: ` 6 `; maxItems: ` 6 ` |
| ` move_grounded ` | ` boolean ` | No | Allow aligning a grounded occurrence while keeping it grounded (default: \`false\`). |  |
| ` occurrence ` | [` IdOrName `](#input-json-schema-type-idorname) | No | A single occurrence to align, by id or name (optionally disambiguated by \`path\`). |  |
| ` occurrences ` | [` OccurrenceList `](#input-json-schema-type-occurrencelist) | No | One or more occurrences to align together, by id or name. |  |
| ` path ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) | No | Exact placement path \`\[occ\_id, ...\]\` of a single occurrence. |  |
| ` paths ` | [` OccurrencePaths `](#input-json-schema-type-occurrencepaths) | No | Exact placement paths \`\[\[occ\_id, ...\], ...\]\` of one or more occurrences to align together. |  |
| ` to ` | [` AlignPick `](#input-json-schema-type-alignpick) | No | Destination point (\`\[x, y, z\]\`, \`"origin"\`, or \`\{snap, at\}\`). |  |
| ` to_face ` | [` Point3 `](#input-json-schema-type-point3) | No | Point on a planar destination face in world coordinates. |  |
| ` to_frame ` | [` JointOriginArg `](#input-json-schema-type-jointoriginarg) | No | Destination joint origin when matching frames. |  |
| ` to_plane ` | [` AlignPlane `](#input-json-schema-type-alignplane) | No | Destination plane (\`XY\`, \`XZ\`, \`YZ\`, a construction plane, or \`\{origin, normal\}\`). |  |


### Structure: ` match_axes `

- ` Array item ` — ` boolean `

### Referenced types

#### Input JSON Schema type AlignPick

[` Point3 `](#input-json-schema-type-point3) \| ` string ` \| ` object `

A world point \[x, y, z\], "origin", or a snap point \{"snap": "vertex"\|"edge\_mid"\|"face\_center"\|"circle\_center", "at": \[x, y, z\]\}.

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` string `: pattern: ` "^[Oo][Rr][Ii][Gg][Ii][Nn]$" `
- ` anyOf 3 ` — ` object `
    - ` at ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
    - ` snap ` — ` string `: enum: ` ["vertex", "edge_mid", "face_center", "circle_center"] `

#### Input JSON Schema type AlignPlane

` string ` \| ` integer ` \| ` object ` \| ` object `

XY, XZ, YZ, a construction plane name or feature id, or an explicit plane \{origin?, normal\} / \{origin?, x\_dir, y\_dir\}.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
- ` anyOf 3 ` — ` object `
    - ` normal ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
    - ` origin ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3)
- ` anyOf 4 ` — ` object `
    - ` origin ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3)
    - ` x_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
    - ` y_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type BetweenFacesSnap

` string ` \| ` object `

A snap reference on the same occurrence whose resolved point is projected onto the midplane between \`faces\`: a named joint origin or an origin object (face, circle, edge, point, sketch, plane, axis or frame), not another \`faces\`.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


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

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type OccurrenceList

[` IdOrName `](#input-json-schema-type-idorname) \| ` array ` of ([` IdOrName `](#input-json-schema-type-idorname))

An occurrence id/name, or 1 to 64 occurrence ids/names.

- ` anyOf 1 ` — [` IdOrName `](#input-json-schema-type-idorname)
- ` anyOf 2 ` — ` array ` of ([` IdOrName `](#input-json-schema-type-idorname)): minItems: ` 1 `; maxItems: ` 64 `
    - ` Array item ` — [` IdOrName `](#input-json-schema-type-idorname)

#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

An exact placement path: 1 to 64 occurrence ids from the root down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

#### Input JSON Schema type OccurrencePaths

` array ` of ([` OccurrencePath `](#input-json-schema-type-occurrencepath))

1 to 64 exact occurrence placement paths. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — [` OccurrencePath `](#input-json-schema-type-occurrencepath)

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
    "AlignPick": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "pattern": "^[Oo][Rr][Ii][Gg][Ii][Nn]$",
          "type": "string"
        },
        {
          "properties": {
            "at": {
              "$ref": "#/$defs/Point3"
            },
            "snap": {
              "enum": [
                "vertex",
                "edge_mid",
                "face_center",
                "circle_center"
              ],
              "type": "string"
            }
          },
          "required": [
            "at"
          ],
          "type": "object"
        }
      ],
      "description": "A world point [x, y, z], \"origin\", or a snap point {\"snap\": \"vertex\"|\"edge_mid\"|\"face_center\"|\"circle_center\", \"at\": [x, y, z]}."
    },
    "AlignPlane": {
      "anyOf": [
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        },
        {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        {
          "properties": {
            "normal": {
              "$ref": "#/$defs/Direction3"
            },
            "origin": {
              "$ref": "#/$defs/PointExpr3"
            }
          },
          "required": [
            "normal"
          ],
          "type": "object"
        },
        {
          "properties": {
            "origin": {
              "$ref": "#/$defs/PointExpr3"
            },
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
          ],
          "type": "object"
        }
      ],
      "description": "XY, XZ, YZ, a construction plane name or feature id, or an explicit plane {origin?, normal} / {origin?, x_dir, y_dir}."
    },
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
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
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
    "OccurrenceList": {
      "anyOf": [
        {
          "$ref": "#/$defs/IdOrName"
        },
        {
          "items": {
            "$ref": "#/$defs/IdOrName"
          },
          "maxItems": 64,
          "minItems": 1,
          "type": "array"
        }
      ],
      "description": "An occurrence id/name, or 1 to 64 occurrence ids/names."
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
    "OccurrencePaths": {
      "description": "1 to 64 exact occurrence placement paths.",
      "items": {
        "$ref": "#/$defs/OccurrencePath"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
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
  "description": "Align one or more component occurrence placements in world coordinates without modifying\nshared component geometry.",
  "properties": {
    "angle": {
      "$ref": "#/$defs/AngleExpr",
      "description": "Extra turn about the target frame's Z direction in degrees or as an expression."
    },
    "capture": {
      "description": "Capture the aligned position immediately (default: `true`); `false` leaves it pending.",
      "type": "boolean"
    },
    "coaxial": {
      "description": "Line up two round sides (circle_center snaps) on the target's axis only, keeping the place\nalong it (default: `false`, the picked rims meet).",
      "type": "boolean"
    },
    "flip": {
      "description": "Flip face/plane normal alignment so normals point the same way instead of meeting opposite.",
      "type": "boolean"
    },
    "from": {
      "$ref": "#/$defs/AlignPick",
      "description": "Source point (`[x, y, z]`, `\"origin\"`, or `{snap, at}`)."
    },
    "from_face": {
      "$ref": "#/$defs/Point3",
      "description": "Point on a planar source face in world coordinates (turns to meet `to_face` or `to_plane`)."
    },
    "from_frame": {
      "$ref": "#/$defs/JointOriginArg",
      "description": "Match a pair of joint origins in world coordinates with `match_axes`."
    },
    "from_plane": {
      "$ref": "#/$defs/AlignPlane",
      "description": "Source plane (`XY`, `XZ`, `YZ`, a construction plane, or `{origin, normal}`)."
    },
    "match_axes": {
      "description": "Local movements in source X/Y/Z order, translation then rotation.",
      "items": {
        "type": "boolean"
      },
      "maxItems": 6,
      "minItems": 6,
      "type": "array"
    },
    "move_grounded": {
      "description": "Allow aligning a grounded occurrence while keeping it grounded (default: `false`).",
      "type": "boolean"
    },
    "occurrence": {
      "$ref": "#/$defs/IdOrName",
      "description": "A single occurrence to align, by id or name (optionally disambiguated by `path`)."
    },
    "occurrences": {
      "$ref": "#/$defs/OccurrenceList",
      "description": "One or more occurrences to align together, by id or name."
    },
    "path": {
      "$ref": "#/$defs/OccurrencePath",
      "description": "Exact placement path `[occ_id, ...]` of a single occurrence."
    },
    "paths": {
      "$ref": "#/$defs/OccurrencePaths",
      "description": "Exact placement paths `[[occ_id, ...], ...]` of one or more occurrences to align together."
    },
    "to": {
      "$ref": "#/$defs/AlignPick",
      "description": "Destination point (`[x, y, z]`, `\"origin\"`, or `{snap, at}`)."
    },
    "to_face": {
      "$ref": "#/$defs/Point3",
      "description": "Point on a planar destination face in world coordinates."
    },
    "to_frame": {
      "$ref": "#/$defs/JointOriginArg",
      "description": "Destination joint origin when matching frames."
    },
    "to_plane": {
      "$ref": "#/$defs/AlignPlane",
      "description": "Destination plane (`XY`, `XZ`, `YZ`, a construction plane, or `{origin, normal}`)."
    }
  },
  "title": "OccurrenceAlignParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Result of \`occurrence.align\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrences ` | ` array ` of (` integer `) | Yes | Occurrence ids whose placements were updated, in order. |  |
| ` paths ` | ` array ` of (` array ` of (` integer `)) | Yes | Exact placement paths aligned, in order. |  |
| ` pending ` | ` boolean ` | Yes | True when \`capture: false\` kept the aligned positions as pending moves. |  |
| ` world_transform ` | ` array ` of (` array ` of (` number `)) | Yes | World-space rigid transform asked for (column-major 4×4 matrix). With \`reverted\`, joints put some placement back, so not all of it happened. | minItems: ` 4 `; maxItems: ` 4 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` reverted ` | ` boolean ` | No | Present, and \`true\`, when joints hold a placement to something fixed and put it back. |  |
| ` shared ` | ` array ` of (` array ` of (` integer `)) | No | Aligned paths that sit inside a component placed more than once: they moved in every placement of it. Left out when there are none. |  |
| ` warning ` | ` string \| null ` | No | With \`reverted\`: the joint that holds it and what to change instead. |  |


### Structure: ` occurrences `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` paths `

- ` Array item ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` shared `

- ` Array item ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` world_transform `

- ` Array item ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
    - ` Array item ` — ` number `: format: ` "double" `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Result of `occurrence.align`.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "occurrences": {
      "description": "Occurrence ids whose placements were updated, in order.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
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
    "paths": {
      "description": "Exact placement paths aligned, in order.",
      "items": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": "array"
    },
    "pending": {
      "description": "True when `capture: false` kept the aligned positions as pending moves.",
      "type": "boolean"
    },
    "reverted": {
      "description": "Present, and `true`, when joints hold a placement to something fixed and put it back.",
      "type": "boolean"
    },
    "shared": {
      "description": "Aligned paths that sit inside a component placed more than once: they moved in every\nplacement of it. Left out when there are none.",
      "items": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": "array"
    },
    "warning": {
      "description": "With `reverted`: the joint that holds it and what to change instead.",
      "type": [
        "string",
        "null"
      ]
    },
    "world_transform": {
      "description": "World-space rigid transform asked for (column-major 4×4 matrix). With `reverted`, joints\nput some placement back, so not all of it happened.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": "array"
      },
      "maxItems": 4,
      "minItems": 4,
      "type": "array"
    }
  },
  "required": [
    "occurrences",
    "paths",
    "world_transform",
    "pending"
  ],
  "title": "OccurrenceAlignResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrence?, occurrences?, path?, paths?: placements to move together; from | from_face | from_plane; to | to_face | to_plane; or from_frame and to_frame (joint origins) with match_axes: [tx, ty, tz, rx, ry, rz] (six booleans for movement and rotation in source axes), angle?: extra turn in degrees; flip?: bool; coaxial?: bool (two circle_center sides: onto the target's axis, keeping the place along it); capture?: bool (default true); move_grounded?: bool (default false). Moves only the chosen occurrence placements in world coordinates without changing shared component geometry; a placement inside a component placed more than once moves in every placement of it, and the reply's `shared` lists those paths; when joints hold a placement to something fixed and put it back, the reply adds reverted: true and a warning naming the joint
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "align",
  "id": "occurrence.align",
  "label": "Align Occurrence",
  "panel": "",
  "params": "occurrence?, occurrences?, path?, paths?: placements to move together; from | from_face | from_plane; to | to_face | to_plane; or from_frame and to_frame (joint origins) with match_axes: [tx, ty, tz, rx, ry, rz] (six booleans for movement and rotation in source axes), angle?: extra turn in degrees; flip?: bool; coaxial?: bool (two circle_center sides: onto the target's axis, keeping the place along it); capture?: bool (default true); move_grounded?: bool (default false). Moves only the chosen occurrence placements in world coordinates without changing shared component geometry; a placement inside a component placed more than once moves in every placement of it, and the reply's `shared` lists those paths; when joints hold a placement to something fixed and put it back, the reply adds reverted: true and a warning naming the joint",
  "ribbon": [
    {
      "group": "Position",
      "in_menu": false,
      "label": "Align",
      "tab": "Assemble Mode"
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
| 0.79.0 (current) | unchanged | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | input: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | input: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
