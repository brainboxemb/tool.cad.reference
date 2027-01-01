{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "joint.create",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/joint.create.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/joint.create.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/joint.create.json)

## Input JSON Schema

Add a joint between two occurrences, mated at two joint origins, and re-solve. A relation type (parallel, perpendicular, angle, point\_on\_plane, point\_on\_line, line\_on\_plane) ties only some directions or points and is made where the parts are. An expression given for \`offset\`, \`angle\` or a value is kept with the joint and worked out again whenever the design changes. The joint starts at its values inside its limits, and a part moved to a limit is said so in \`warnings\`. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` JointOriginArg `](#input-json-schema-type-jointoriginarg) | Yes | Side a: a joint origin, as an object in world coordinates or a joint origin's name. The two sides must be on different occurrences. |  |
| ` b ` | [` JointOriginArg `](#input-json-schema-type-jointoriginarg) | Yes | Side b: a joint origin, as \`a\`. |  |
| ` type ` | [` JointType `](#input-json-schema-type-jointtype) | Yes | The joint's type. |  |
| ` a_alignment ` | [` SecondaryAlignment `](#input-json-schema-type-secondaryalignment) \| ` null ` | No | Optional persistent secondary reference on side a. |  |
| ` angle ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | The turn about that distance, in degrees or an expression; for an angle relation, its tilt from mated. It is fixed: the joint's values start from there and don't include it. Default: none, or a half turn where that turns b less, so faces that already meet stay as they are. |  |
| ` b_alignment ` | [` SecondaryAlignment `](#input-json-schema-type-secondaryalignment) \| ` null ` | No | Optional persistent secondary reference on side b. |  |
| ` capture ` | ` boolean \| null ` | No | When the joint moves a part, capture the new position at once: a Capture Position marker at the timeline's insertion point records the move, and the timeline before it keeps the parts where they stood, so features made earlier are not moved off them (#26617). Default: false; the Joint tool sends true unless its Capture position option is cleared. | default: ` null ` |
| ` flip ` | ` boolean \| null ` | No | Whether b's z lies along a's instead of against it. Default: false (the origins are mated, b's z against a's as two faces meet); true keeps two origins given at one point with the same z and x as they are. A point origin without x takes its x from z, so give x on both, or use joint.as\_built, to keep a turned part where it is. | default: ` null ` |
| ` limits ` | [` JointLimits `](#input-json-schema-type-jointlimits) \| ` null ` | No | The limits of each value: \[min, max\] pairs, with null for a value without limits. Default: none. |  |
| ` name ` | ` string \| null ` | No | The joint's name. Default: its type, \`Joint\` and the first number no joint's name has. Blank text gives the default. | default: ` null ` |
| ` offset ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | The distance from a's frame to b's along z, in mm or an expression. Default: 0. |  |
| ` offset_x ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | The lateral offset along a's frame x, in mm or an expression the joint follows. Default: 0. |  |
| ` offset_y ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | The lateral offset along a's frame y, in mm or an expression the joint follows. Default: 0. |  |
| ` quiet ` | ` boolean \| null ` | No | Leave out \`dof\` and \`fixed\` in the reply. Default: false. | default: ` null ` |
| ` reverse ` | ` boolean \| null ` | No | For a revolute joint, whether larger values turn b clockwise about a's z instead of anticlockwise; its limits and drives go along. Default: false. | default: ` null ` |
| ` value ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | One value, for the joint's first coordinate, when \`values\` is not a list. Ignored (and not checked) when \`values\` is a list. |  |
| ` values ` | [` JointValues `](#input-json-schema-type-jointvalues) \| ` null ` | No | The joint's values to start at: one per coordinate (angles in degrees, distances in mm, or expressions the joint then follows). Default: 0 for each, or for a relation or a joint that closes a loop, where the parts are. Wins over \`value\`. |  |


### Structure: ` a_alignment `

- ` anyOf 1 ` — [` SecondaryAlignment `](#input-json-schema-type-secondaryalignment)
- ` anyOf 2 ` — ` null `

### Structure: ` b_alignment `

- ` anyOf 1 ` — [` SecondaryAlignment `](#input-json-schema-type-secondaryalignment)
- ` anyOf 2 ` — ` null `

### Structure: ` limits `

- ` anyOf 1 ` — [` JointLimits `](#input-json-schema-type-jointlimits)
- ` anyOf 2 ` — ` null `

### Structure: ` values `

- ` anyOf 1 ` — [` JointValues `](#input-json-schema-type-jointvalues)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type BetweenFacesSnap

` string ` \| ` object `

A snap reference on the same occurrence whose resolved point is projected onto the midplane between \`faces\`: a named joint origin or an origin object (face, circle, edge, point, sketch, plane, axis or frame), not another \`faces\`.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type JointLimits

` array ` of (` null ` \| ` array<not specified> `)

The limits of each value in order: \[min, max\] (degrees or mm, or expressions), or null for a value without limits. Not more pairs than the joint has values.

- ` Array item ` — ` null ` \| ` array<not specified> `
    - ` anyOf 1 ` — ` null `
    - ` anyOf 2 ` — ` array<not specified> `
        - ` Item 1 ` — [` JointValue `](#input-json-schema-type-jointvalue)
        - ` Item 2 ` — [` JointValue `](#input-json-schema-type-jointvalue)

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

#### Input JSON Schema type JointType

` string `

A joint's type: rigid, revolute (turns), slider (slides), cylindrical (both), pin\_slot, planar or ball; or a relation that ties only some directions or points, made where the parts are: parallel, perpendicular, angle, point\_on\_plane, point\_on\_line or line\_on\_plane. Case, spaces, \`\_\` and \`-\` are ignored, and rotate, slide, square, point\_on\_face, point\_on\_axis and line\_on\_face are also taken.


#### Input JSON Schema type JointValue

` number ` \| ` string `

A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as "width / 2" or "30 deg".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type JointValues

` array ` of ([` JointValue `](#input-json-schema-type-jointvalue))

A list of values, one for each of the joint's coordinates in order (the angle first for a cylindrical joint). Angles in degrees, distances in mm, or expressions.

- ` Array item ` — [` JointValue `](#input-json-schema-type-jointvalue)

#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

An exact placement path: 1 to 64 occurrence ids from the root down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

#### Input JSON Schema type SecondaryAlignment

` null ` \| ` object ` \| ` object `



- ` anyOf 1 ` — ` null `
- ` anyOf 2 ` — ` object `
    - ` face ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
    - ` occurrence ` — ` integer ` \| ` string `
        - ` anyOf 1 ` — ` integer `: minimum: ` 0 `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `
    - ` reverse ` — ` boolean `
- ` anyOf 3 ` — ` object `
    - ` occurrence ` — ` integer ` \| ` string `
        - ` anyOf 1 ` — ` integer `: minimum: ` 0 `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `
    - ` reference ` — ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` (required in this object)
        - ` anyOf 1 ` — ` object `
            - ` name ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["edge"] `
        - ` anyOf 2 ` — ` object `
            - ` name ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["cylinder"] `
        - ` anyOf 3 ` — ` object `
            - ` end ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
            - ` name ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["circle_center"] `
        - ` anyOf 4 ` — ` object `
            - ` feature ` — ` integer ` (required in this object): minimum: ` 1 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["construction"] `
        - ` anyOf 5 ` — ` object `
            - ` feature ` — ` integer ` (required in this object): minimum: ` 1 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["construction_plane"] `
        - ` anyOf 6 ` — ` object `
            - ` curve ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
            - ` sketch ` — ` integer ` (required in this object): minimum: ` 1 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["sketch_line"] `
        - ` anyOf 7 ` — ` object `
            - ` axis ` — ` enum ` (required in this object): enum: ` ["X", "Y", "Z"] `
            - ` type ` — ` enum ` (required in this object): enum: ` ["origin_axis"] `
        - ` anyOf 8 ` — ` object `
            - ` plane ` — ` enum ` (required in this object): enum: ` ["XY", "XZ", "YZ"] `
            - ` type ` — ` enum ` (required in this object): enum: ` ["origin_plane"] `
    - ` reverse ` — ` boolean `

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
    "JointLimits": {
      "description": "The limits of each value in order: [min, max] (degrees or mm, or expressions), or null for a value without limits. Not more pairs than the joint has values.",
      "items": {
        "anyOf": [
          {
            "type": "null"
          },
          {
            "prefixItems": [
              {
                "$ref": "#/$defs/JointValue"
              },
              {
                "$ref": "#/$defs/JointValue"
              }
            ],
            "type": "array"
          }
        ]
      },
      "type": "array"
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
    "JointType": {
      "description": "A joint's type: rigid, revolute (turns), slider (slides), cylindrical (both), pin_slot, planar or ball; or a relation that ties only some directions or points, made where the parts are: parallel, perpendicular, angle, point_on_plane, point_on_line or line_on_plane. Case, spaces, `_` and `-` are ignored, and rotate, slide, square, point_on_face, point_on_axis and line_on_face are also taken.",
      "examples": [
        "rigid",
        "revolute",
        "slider",
        "cylindrical",
        "pin_slot",
        "planar",
        "ball",
        "parallel",
        "perpendicular",
        "angle",
        "point_on_plane",
        "point_on_line",
        "line_on_plane",
        "rotate",
        "slide",
        "square",
        "point_on_face",
        "point_on_axis",
        "line_on_face"
      ],
      "type": "string"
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
    "JointValues": {
      "description": "A list of values, one for each of the joint's coordinates in order (the angle first for a cylindrical joint). Angles in degrees, distances in mm, or expressions.",
      "items": {
        "$ref": "#/$defs/JointValue"
      },
      "type": "array"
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
    "SecondaryAlignment": {
      "anyOf": [
        {
          "type": "null"
        },
        {
          "additionalProperties": false,
          "properties": {
            "face": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            },
            "occurrence": {
              "anyOf": [
                {
                  "minimum": 0,
                  "type": "integer"
                },
                {
                  "minLength": 1,
                  "type": "string"
                }
              ]
            },
            "reverse": {
              "type": "boolean"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "occurrence": {
              "anyOf": [
                {
                  "minimum": 0,
                  "type": "integer"
                },
                {
                  "minLength": 1,
                  "type": "string"
                }
              ]
            },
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
        }
      ]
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
  "description": "Add a joint between two occurrences, mated at two joint origins, and re-solve. A relation type\n(parallel, perpendicular, angle, point_on_plane, point_on_line, line_on_plane) ties only some\ndirections or points and is made where the parts are. An expression given for `offset`,\n`angle` or a value is kept with the joint and worked out again whenever the design changes. The\njoint starts at its values inside its limits, and a part moved to a limit is said so in\n`warnings`. One undo step.",
  "properties": {
    "a": {
      "$ref": "#/$defs/JointOriginArg",
      "description": "Side a: a joint origin, as an object in world coordinates or a joint origin's name. The\ntwo sides must be on different occurrences."
    },
    "a_alignment": {
      "anyOf": [
        {
          "$ref": "#/$defs/SecondaryAlignment"
        },
        {
          "type": "null"
        }
      ],
      "description": "Optional persistent secondary reference on side a."
    },
    "angle": {
      "$ref": "#/$defs/JointValue",
      "description": "The turn about that distance, in degrees or an expression; for an angle relation, its tilt\nfrom mated. It is fixed: the joint's values start from there and don't include it.\nDefault: none, or a half turn where that turns b less, so faces that already meet stay as\nthey are."
    },
    "b": {
      "$ref": "#/$defs/JointOriginArg",
      "description": "Side b: a joint origin, as `a`."
    },
    "b_alignment": {
      "anyOf": [
        {
          "$ref": "#/$defs/SecondaryAlignment"
        },
        {
          "type": "null"
        }
      ],
      "description": "Optional persistent secondary reference on side b."
    },
    "capture": {
      "default": null,
      "description": "When the joint moves a part, capture the new position at once: a Capture Position marker\nat the timeline's insertion point records the move, and the timeline before it keeps the\nparts where they stood, so features made earlier are not moved off them (#26617).\nDefault: false; the Joint tool sends true unless its Capture position option is cleared.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "flip": {
      "default": null,
      "description": "Whether b's z lies along a's instead of against it. Default: false (the origins are mated,\nb's z against a's as two faces meet); true keeps two origins given at one point with the\nsame z and x as they are. A point origin without x takes its x from z, so give x on both,\nor use joint.as_built, to keep a turned part where it is.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "limits": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointLimits"
        },
        {
          "type": "null"
        }
      ],
      "description": "The limits of each value: [min, max] pairs, with null for a value without limits. Default:\nnone."
    },
    "name": {
      "default": null,
      "description": "The joint's name. Default: its type, `Joint` and the first number no joint's name has.\nBlank text gives the default.",
      "type": [
        "string",
        "null"
      ]
    },
    "offset": {
      "$ref": "#/$defs/JointValue",
      "description": "The distance from a's frame to b's along z, in mm or an expression. Default: 0."
    },
    "offset_x": {
      "$ref": "#/$defs/JointValue",
      "description": "The lateral offset along a's frame x, in mm or an expression the joint follows. Default: 0."
    },
    "offset_y": {
      "$ref": "#/$defs/JointValue",
      "description": "The lateral offset along a's frame y, in mm or an expression the joint follows. Default: 0."
    },
    "quiet": {
      "default": null,
      "description": "Leave out `dof` and `fixed` in the reply. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "reverse": {
      "default": null,
      "description": "For a revolute joint, whether larger values turn b clockwise about a's z instead of\nanticlockwise; its limits and drives go along. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "type": {
      "$ref": "#/$defs/JointType",
      "description": "The joint's type."
    },
    "value": {
      "$ref": "#/$defs/JointValue",
      "description": "One value, for the joint's first coordinate, when `values` is not a list. Ignored (and not\nchecked) when `values` is a list."
    },
    "values": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointValues"
        },
        {
          "type": "null"
        }
      ],
      "description": "The joint's values to start at: one per coordinate (angles in degrees, distances in mm, or\nexpressions the joint then follows). Default: 0 for each, or for a relation or a joint that\ncloses a loop, where the parts are. Wins over `value`."
    }
  },
  "required": [
    "type",
    "a",
    "b"
  ],
  "title": "CreateJointParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.create\` and \`joint.as\_built\` return: the solve after the joint is added.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` conflicts ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that disagree with the placement found through others. |  |
| ` errors ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that could not be applied (a lost origin, an expression that no longer works). |  |
| ` joint ` | ` integer ` | Yes | The new joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` dof ` | ` array \| null ` | No | Each occurrence's remaining degrees of freedom (6 free, 0 fixed). Left out with \`quiet\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fixed ` | ` array \| null ` | No | The occurrences fixed in place (grounded, or the root), by id. Left out with \`quiet\`. |  |
| ` marker ` | ` integer \| null ` | No | The Capture Position marker that recorded the move the joint made, which the joint holds from. Left out when the joint moved nothing or \`capture\` was false. | minimum: ` 0 `; format: ` "uint64" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of (` string `) | No | A value that starts inside its limits, not where it was given: the part moved there as it was joined; or a joint between two grounded parts that don't meet where it puts them, which moves neither (#12867); or a joint between two parts that an import's rigid group holds together, which moves neither until \`component.unlock\` releases them (#40329); or a \`face\` point on the border between faces: which one was taken, and the others there. Left out when there is none. |  |


### Structure: ` conflicts `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

### Structure: ` dof `

- ` Array item ` — [` OccurrenceDof `](#output-json-schema-type-occurrencedof)

### Structure: ` errors `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

### Structure: ` fixed `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ConflictJoint

` object `

A joint of a conflicting loop.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ConflictKind

` "both_parts_held" ` \| ` "over_constrained_loop" ` \| ` "loop_cannot_stay_closed" `

What a conflict is.

- ` oneOf 1 ` — ` "both_parts_held" `: The joint joins two held parts (grounded, or the root): nothing can move to close it.
- ` oneOf 2 ` — ` "over_constrained_loop" `: The joint closes a loop of joints that places its parts elsewhere: the loop is over-constrained.
- ` oneOf 3 ` — ` "loop_cannot_stay_closed" `: The loop meets at the values but would have to come apart on the way to them.

#### Output JSON Schema type ConflictOccurrence

` object `

An occurrence of a conflicting loop.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The occurrence, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name (\`root\` for the root). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ConflictOrigin

` object `

An origin of a conflicting loop's joint, with the persistent names it holds.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint the origin belongs to, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` occurrence ` | ` integer ` | Yes | The occurrence the origin is on, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` occurrence_name ` | ` string ` | Yes | That occurrence's name. |  |
| ` references ` | ` array ` of (` string `) | Yes | The faces and edges the origin is made on, by persistent name with the feature that made each: \`Feature (F3:top)\`. |  |
| ` side ` | ` string ` | Yes | The joint's side: \`a\` or \`b\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointProblem

` object `

A joint the solve reports: its id, name and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The joint's name. |  |
| ` why ` | ` string ` | Yes | Why it conflicts or could not be applied. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` joints ` | ` array ` of ([` ConflictJoint `](#output-json-schema-type-conflictjoint)) | No | For a conflict: the joints of the loop it closes, around it, the conflicting joint last. |  |
| ` kind ` | [` ConflictKind `](#output-json-schema-type-conflictkind) \| ` null ` | No | For a conflict: what kind it is. Left out for an error, and in quiet replies. |  |
| ` message ` | ` string \| null ` | No | For a conflict: the joint's loop in words with the names of its joints and occurrences, and why it conflicts (\`why\` as before). Left out for an error, and in quiet replies. |  |
| ` occurrences ` | ` array ` of ([` ConflictOccurrence `](#output-json-schema-type-conflictoccurrence)) | No | For a conflict: the occurrences of that loop, around it. |  |
| ` origins ` | ` array ` of ([` ConflictOrigin `](#output-json-schema-type-conflictorigin)) | No | For a conflict: the origins of the loop's joints that hold persistent face or edge names, with the feature that made each. Left out when they hold none. |  |


#### Output JSON Schema type OccurrenceDof

` object `

The degrees of freedom one occurrence keeps (6 free, 0 fixed).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | Its remaining degrees of freedom. | minimum: ` 0 `; format: ` "uint" ` |
| ` occurrence ` | ` integer ` | Yes | The occurrence, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ConflictJoint": {
      "description": "A joint of a conflicting loop.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name"
      ],
      "type": "object"
    },
    "ConflictKind": {
      "description": "What a conflict is.",
      "oneOf": [
        {
          "const": "both_parts_held",
          "description": "The joint joins two held parts (grounded, or the root): nothing can move to close it.",
          "type": "string"
        },
        {
          "const": "over_constrained_loop",
          "description": "The joint closes a loop of joints that places its parts elsewhere: the loop is over-constrained.",
          "type": "string"
        },
        {
          "const": "loop_cannot_stay_closed",
          "description": "The loop meets at the values but would have to come apart on the way to them.",
          "type": "string"
        }
      ]
    },
    "ConflictOccurrence": {
      "description": "An occurrence of a conflicting loop.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The occurrence, by id (0 is the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name (`root` for the root).",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name"
      ],
      "type": "object"
    },
    "ConflictOrigin": {
      "description": "An origin of a conflicting loop's joint, with the persistent names it holds.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint the origin belongs to, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "occurrence": {
          "description": "The occurrence the origin is on, by id (0 is the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "occurrence_name": {
          "description": "That occurrence's name.",
          "type": "string"
        },
        "references": {
          "description": "The faces and edges the origin is made on, by persistent name with the feature that made\neach: `Feature (F3:top)`.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "side": {
          "description": "The joint's side: `a` or `b`.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "side",
        "occurrence",
        "occurrence_name",
        "references"
      ],
      "type": "object"
    },
    "JointProblem": {
      "description": "A joint the solve reports: its id, name and why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "joints": {
          "description": "For a conflict: the joints of the loop it closes, around it, the conflicting joint last.",
          "items": {
            "$ref": "#/$defs/ConflictJoint"
          },
          "type": "array"
        },
        "kind": {
          "anyOf": [
            {
              "$ref": "#/$defs/ConflictKind"
            },
            {
              "type": "null"
            }
          ],
          "description": "For a conflict: what kind it is. Left out for an error, and in quiet replies."
        },
        "message": {
          "description": "For a conflict: the joint's loop in words with the names of its joints and occurrences, and\nwhy it conflicts (`why` as before). Left out for an error, and in quiet replies.",
          "type": [
            "string",
            "null"
          ]
        },
        "name": {
          "description": "The joint's name.",
          "type": "string"
        },
        "occurrences": {
          "description": "For a conflict: the occurrences of that loop, around it.",
          "items": {
            "$ref": "#/$defs/ConflictOccurrence"
          },
          "type": "array"
        },
        "origins": {
          "description": "For a conflict: the origins of the loop's joints that hold persistent face or edge names,\nwith the feature that made each. Left out when they hold none.",
          "items": {
            "$ref": "#/$defs/ConflictOrigin"
          },
          "type": "array"
        },
        "why": {
          "description": "Why it conflicts or could not be applied.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "name",
        "why"
      ],
      "type": "object"
    },
    "OccurrenceDof": {
      "description": "The degrees of freedom one occurrence keeps (6 free, 0 fixed).",
      "properties": {
        "dof": {
          "description": "Its remaining degrees of freedom.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence": {
          "description": "The occurrence, by id (0 is the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "occurrence",
        "dof"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `joint.create` and `joint.as_built` return: the solve after the joint is added.",
  "properties": {
    "conflicts": {
      "description": "The joints that disagree with the placement found through others.",
      "items": {
        "$ref": "#/$defs/JointProblem"
      },
      "type": "array"
    },
    "dof": {
      "description": "Each occurrence's remaining degrees of freedom (6 free, 0 fixed). Left out with `quiet`.",
      "items": {
        "$ref": "#/$defs/OccurrenceDof"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "errors": {
      "description": "The joints that could not be applied (a lost origin, an expression that no longer works).",
      "items": {
        "$ref": "#/$defs/JointProblem"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fixed": {
      "description": "The occurrences fixed in place (grounded, or the root), by id. Left out with `quiet`.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "joint": {
      "description": "The new joint, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "marker": {
      "description": "The Capture Position marker that recorded the move the joint made, which the joint holds\nfrom. Left out when the joint moved nothing or `capture` was false.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "name": {
      "description": "Its name.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "warnings": {
      "description": "A value that starts inside its limits, not where it was given: the part moved there as it\nwas joined; or a joint between two grounded parts that don't meet where it puts them, which\nmoves neither (#12867); or a joint between two parts that an import's rigid group holds\ntogether, which moves neither until `component.unlock` releases them (#40329); or a `face`\npoint on the border between faces: which one was taken, and the others there. Left out when\nthere is none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "conflicts",
    "errors",
    "joint",
    "name"
  ],
  "title": "JointAddedResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
type: rigid|revolute|slider|cylindrical|pin_slot|planar|ball, or a relation: parallel|perpendicular|angle|point_on_plane|point_on_line|line_on_plane (ties only some directions or points, made where the parts are; several between two parts add up); a, b: joint origins ({occurrence, face|circle|edge|point: [x,y,z] in world, faces: [[x,y,z],[x,y,z]] (two parallel planar faces of one part: the plane midway between them, with optional snap?: a reference on the same occurrence projected onto that midplane), or face|circle: "<face name>", sketch: id|name with point|curve, plane: "XY"|"o:<ids>/origin/<item>"|"<name>", axis: "Z"|"o:<ids>/origin/<item>"|"<name>"; z? for a point, end?, x? as joint.origin; for a screw or a pin in a hole give circle on both, which follows the hole; a point stays fixed in its part unless slot_faces names a slot opening, and an edge on a round edge is on the rim} | origin name); values?: [angles in deg or expressions, distances]; limits?: [[min, max] | null…]; flip?: bool (default false: the origins are mated, b's z against a's as two faces meet - two plane or axis datums mate aligned, each part keeping its side of the datum, and flip mates them; true: b's z along a's, so two origins given at one point with the same z and x stay as they are; a point origin without x takes its x from z, so give x on both, or use joint.as_built, to keep a turned part where it is); reverse?: bool (default false; a revolute joint only: larger values turn b clockwise about a's z instead of anticlockwise, with its limits, drives and motion along); offset_x?, offset_y?: lateral mm in a's frame or an expression the joint follows; offset?: mm or an expression; angle?: deg or an expression (an angle relation's tilt from mated; for other joints a fixed turn about the joint's axis that `values` start from and don't include, and the default is none, or a half turn where that turns b less, so faces that already meet stay as they are); name?; quiet?: bool (leave out dof and fixed). An expression for offset, angle or a value is kept with the joint and worked out again whenever the design changes, so the joint follows the parameters it names; a joint whose expression no longer works out (a parameter deleted) is left out of the solve with the reason in its errors
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "joint",
  "id": "joint.create",
  "label": "Joint",
  "panel": "ASSEMBLE",
  "params": "type: rigid|revolute|slider|cylindrical|pin_slot|planar|ball, or a relation: parallel|perpendicular|angle|point_on_plane|point_on_line|line_on_plane (ties only some directions or points, made where the parts are; several between two parts add up); a, b: joint origins ({occurrence, face|circle|edge|point: [x,y,z] in world, faces: [[x,y,z],[x,y,z]] (two parallel planar faces of one part: the plane midway between them, with optional snap?: a reference on the same occurrence projected onto that midplane), or face|circle: \"<face name>\", sketch: id|name with point|curve, plane: \"XY\"|\"o:<ids>/origin/<item>\"|\"<name>\", axis: \"Z\"|\"o:<ids>/origin/<item>\"|\"<name>\"; z? for a point, end?, x? as joint.origin; for a screw or a pin in a hole give circle on both, which follows the hole; a point stays fixed in its part unless slot_faces names a slot opening, and an edge on a round edge is on the rim} | origin name); values?: [angles in deg or expressions, distances]; limits?: [[min, max] | null…]; flip?: bool (default false: the origins are mated, b's z against a's as two faces meet - two plane or axis datums mate aligned, each part keeping its side of the datum, and flip mates them; true: b's z along a's, so two origins given at one point with the same z and x stay as they are; a point origin without x takes its x from z, so give x on both, or use joint.as_built, to keep a turned part where it is); reverse?: bool (default false; a revolute joint only: larger values turn b clockwise about a's z instead of anticlockwise, with its limits, drives and motion along); offset_x?, offset_y?: lateral mm in a's frame or an expression the joint follows; offset?: mm or an expression; angle?: deg or an expression (an angle relation's tilt from mated; for other joints a fixed turn about the joint's axis that `values` start from and don't include, and the default is none, or a half turn where that turns b less, so faces that already meet stay as they are); name?; quiet?: bool (leave out dof and fixed). An expression for offset, angle or a value is kept with the joint and worked out again whenever the design changes, so the joint follows the parameters it names; a joint whose expression no longer works out (a parameter deleted) is left out of the solve with the reason in its errors",
  "ribbon": [
    {
      "group": "Joints",
      "in_menu": false,
      "label": "Joint",
      "tab": "Assemble"
    },
    {
      "group": "Joints",
      "in_menu": false,
      "label": "Joint",
      "tab": "Assemble Mode"
    }
  ],
  "shortcut": "J",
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
| 0.75.0 | metadata changed | input: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | input: modified, output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | output: modified |
| 0.52.0 | metadata changed | input: modified, output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | metadata changed | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
