{
  "referenceBackend": "solidcraft",
  "referenceCategory": "frame",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "frame.member",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/frame.member.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/frame.member.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/frame.member.json)

## Input JSON Schema

Lay structural members along the lines of a frame sketch and between pairs of points: one body per line or pair, from its start to its end, its cross-section square to it. The section is a built-in \`profile\` or the profiles of a \`profile\_sketch\`, one of them. Each member keeps its name when other lines or pairs are added or deleted. Returns the feature and the bodies it made.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchor ` | [` AnchorParam `](#input-json-schema-type-anchorparam) \| ` null ` | No | The profile point that sits on each line. Default: origin. |  |
| ` angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | How far the profile turns about the line, a number of degrees or an expression. Default: 0, which puts its y as near world up as the line allows (a vertical member's x along world X). |  |
| ` body_name ` | [` MemberName `](#input-json-schema-type-membername) \| ` null ` | No | What the members are named after, then numbered: \`Rail\`, \`Rail (2)\`… Default: the standard size's name (\`RSC 203x89\`), the profile's description (\`Rect Tube 40x40x3\`), or the profile sketch's name. |  |
| ` continuous ` | ` boolean \| null ` | No | One member along explicit, ordered tangent lines and circular arcs. Default: false. Requires corner None without overrides, fitting, coping, Flip, gap or point pairs. | default: ` null ` |
| ` coped ` | ` boolean \| null ` | No | Every butt joint cut to the other tube's real shape (its outline, radii kept, hole filled): butts, ends on a tube's middle, crossings, overlaps and fitted ends. Mitres stay mitres; not under \`none\`. Default: false. | default: ` null ` |
| ` corner ` | [` CornerParam `](#input-json-schema-type-cornerparam) \| ` null ` | No | How two members ending at one point are cut: \`none\` (ends square to their lines), \`mitre\`, \`butt\` or \`auto\` (each corner by its angle). Default: none. An older script's \`coped\_butt\` reads as \`butt\` with \`coped\`. |  |
| ` corners ` | [` CornersParam `](#input-json-schema-type-cornersparam) \| ` null ` | No | Corners finished their own way, each named by its members' (2 to 1000) line or pair ids. |  |
| ` exact_regions ` | ` boolean \| null ` | No | With \`profile\_sketch\`: each index or point pick in \`profiles\` is exactly the region it names, where it would otherwise take the whole drawn profile a face's projected outline cuts into regions. Default: false. Not used with \`profile\`. | default: ` null ` |
| ` fit_ends ` | ` boolean \| null ` | No | Free ends are fitted to the tubes of earlier Frame Members. Default: false. | default: ` null ` |
| ` flip ` | ` boolean \| null ` | No | With a butt: the other member runs through. Default: false. | default: ` null ` |
| ` gap ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The weld gap left at every welded end (0 to 1000 mm, a length or an expression): each mitre plane moves half of it back along its member, a butting end stops this far off the member it meets, and every fitted or coped end, a crossing's pieces' included, stands this far off; through members keep their length, and tubes notched where they overlap take none. A corner's own \`gap\` takes precedence. Default: 0. |  |
| ` groups ` | [` MemberGroups `](#input-json-schema-type-membergroups) \| ` null ` | No | Independently placed groups sharing the profile. Multi-group frames currently need sketch lines with corner none and no corner overrides, point pairs or finishing options. |  |
| ` lines ` | [` LineIds `](#input-json-schema-type-lineids) \| ` null ` | No | The lines or arcs to lay members along, by curve id. One member each, unless continuous. Default: every straight line drawn in the sketch that isn't construction, projected or otherwise linked, or of no length. |  |
| ` locate ` | ` array \| null ` | No | The profile point that sits on each line, \[x, y\] in mm from the profile's own origin (a bar's or an angle's bottom-left corner, a channel's web back at mid-height, the centre of other profiles). Takes precedence over \`anchor\`; the member stays attached at that point when the profile's size changes. | default: ` null `; minItems: ` 2 `; maxItems: ` 2 ` |
| ` mirror ` | ` boolean \| null ` | No | The profile mirrored across its y axis, before it turns. Default: false. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` names ` | [` MemberNames `](#input-json-schema-type-membernames) \| ` null ` | No | Names to keep, by line id, as Edit Feature keeps them. A line not listed gets a name from \`body\_name\`. |  |
| ` next_pair ` | [` NextPair `](#input-json-schema-type-nextpair) \| ` null ` | No | The number the next new pair's id takes, which Edit Feature gives back so that a removed pair's id is never given again. Default: one past the highest id given. |  |
| ` offset ` | ` array \| null ` | No | How far the profile is moved from its \`anchor\`, \[a, b\] in mm along its own axes as drawn (mirrored when the member is). It is measured from the anchor again when the profile's size changes. Not together with \`locate\`. | default: ` null `; minItems: ` 2 `; maxItems: ` 2 ` |
| ` pairs ` | [` MemberPairs `](#input-json-schema-type-memberpairs) \| ` null ` | No | Members between two points, one each, after the lines' members; each point is found again whenever the design changes, so the member follows it. Give it, \`sketch\` or both. |  |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, which every feature records; each an existing body or \`\*\`. Members are new bodies, whatever this lists. |  |
| ` profile ` | [` ProfileParam `](#input-json-schema-type-profileparam) | No | The section as a built-in profile. Give it or \`profile\_sketch\`, not both. |  |
| ` profile_custom ` | [` ProfileCustomParam `](#input-json-schema-type-profilecustomparam) | No | The section as embedded exact 2D regions (from the Section Picker or Edit Feature). Give one of \`profile\`, \`profile\_sketch\`, \`profile\_file\` or \`profile\_custom\`. |  |
| ` profile_file ` | [` ProfileFileParam `](#input-json-schema-type-profilefileparam) | No | The section from an external DXF or SolidCraft design/part file. Give one of \`profile\`, \`profile\_sketch\`, \`profile\_file\` or \`profile\_custom\`. |  |
| ` profile_sketch ` | [` SketchRef `](#input-json-schema-type-sketchref) | No | The section as a sketch: its profiles, in the sketch's own x and y around its origin. It can't be the frame sketch. Give one of \`profile\`, \`profile\_sketch\`, \`profile\_file\` or \`profile\_custom\`. |  |
| ` profiles ` | [` Profiles `](#input-json-schema-type-profiles) | No | With \`profile\_sketch\`: which of its profiles are the section, as \`solid.extrude\` takes them. Default: its material, nested loops alternating, so two circles make a tube. Not used with \`profile\`. |  |
| ` sketch ` | [` SketchRef `](#input-json-schema-type-sketchref) | No | The frame sketch, 2D or 3D, by id or name. Give it, \`pairs\` or both. |  |
| ` turns ` | [` MemberTurns `](#input-json-schema-type-memberturns) \| ` null ` | No | Each member's own turn about its line, in degrees, by line or pair id: turned further about the centre of the profile's box, as Rotate Member turns it (it stays where it is), not about the anchor as \`angle\` turns the group; its orientation adds to \`angle\`'s. Its corners, fits and later features meet it turned. Straight members only. A whole turn is none. Default: none. |  |
| ` up ` | [` UpParam `](#input-json-schema-type-upparam) \| ` null ` | No | The world axis that is up for the profile: its y points that way as far as each line allows, and lines along it are vertical members (their x along world X, or world Y when X is up). Default: Z. |  |


### Structure: ` anchor `

- ` anyOf 1 ` — [` AnchorParam `](#input-json-schema-type-anchorparam)
- ` anyOf 2 ` — ` null `

### Structure: ` angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` body_name `

- ` anyOf 1 ` — [` MemberName `](#input-json-schema-type-membername)
- ` anyOf 2 ` — ` null `

### Structure: ` corner `

- ` anyOf 1 ` — [` CornerParam `](#input-json-schema-type-cornerparam)
- ` anyOf 2 ` — ` null `

### Structure: ` corners `

- ` anyOf 1 ` — [` CornersParam `](#input-json-schema-type-cornersparam)
- ` anyOf 2 ` — ` null `

### Structure: ` gap `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` groups `

- ` anyOf 1 ` — [` MemberGroups `](#input-json-schema-type-membergroups)
- ` anyOf 2 ` — ` null `

### Structure: ` lines `

- ` anyOf 1 ` — [` LineIds `](#input-json-schema-type-lineids)
- ` anyOf 2 ` — ` null `

### Structure: ` locate `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` names `

- ` anyOf 1 ` — [` MemberNames `](#input-json-schema-type-membernames)
- ` anyOf 2 ` — ` null `

### Structure: ` next_pair `

- ` anyOf 1 ` — [` NextPair `](#input-json-schema-type-nextpair)
- ` anyOf 2 ` — ` null `

### Structure: ` offset `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` pairs `

- ` anyOf 1 ` — [` MemberPairs `](#input-json-schema-type-memberpairs)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` turns `

- ` anyOf 1 ` — [` MemberTurns `](#input-json-schema-type-memberturns)
- ` anyOf 2 ` — ` null `

### Structure: ` up `

- ` anyOf 1 ` — [` UpParam `](#input-json-schema-type-upparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AnchorParam

` string `

The profile point that is placed: its origin (the default; a built-in profile's centre), \`center\` (its bounding box's centre), \`centroid\`, or a corner or edge middle of its bounding box. enum: ` ["origin", "center", "centroid", "top_left", "top", "top_right", "left", "right", "bottom_left", "bottom", "bottom_right"] `


#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type CornerParam

` string `

How members ending at one point are cut. enum: ` ["auto", "none", "mitre", "butt"] `


#### Input JSON Schema type CornersParam

` array ` of (` not specified ` \| ` not specified `)

Corners, crossings and overlaps finished their own way: the 2 to 1000 members that meet there (lines' or pairs' ids), in order (the first runs through, or stays whole), and the corner type, with its own \`gap\` and \`coped\` (a butt there copes the butting tube; default: the frame's). An older script's \`corner\` reads as \`kind\`, and its \`flip\` is saved as today's order with the first two swapped. maxItems: ` 1000 `

- ` Array item ` — ` not specified ` \| ` not specified `
    - ` coped ` — ` boolean `
    - ` corner ` — ` string `: enum: ` ["auto", "none", "mitre", "butt"] `
    - ` flip ` — ` boolean `
    - ` gap ` — ` string \| number `
    - ` kind ` — ` string `: enum: ` ["auto", "none", "mitre", "butt"] `
    - ` members ` — ` array ` of (` string ` \| ` object `) (required in this object): minItems: ` 2 `; maxItems: ` 1000 `
        - ` Array item ` — ` string ` \| ` object `
            - ` anyOf 1 ` — ` string `
            - ` anyOf 2 ` — ` object `
                - Further nesting: see exact JSON Schema.
    - ` anyOf 1 ` — ` not specified `
    - ` anyOf 2 ` — ` not specified `

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type GeoRef

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` not specified ` \| ` not specified ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` string `

Geometry to build from, the first of these forms that fits: a reference as saved (\{"type": …\}, as timeline.inspect gives one back); a point in mm on a face, edge or vertex of a body (\{"face": \[x, y, z\]\}, \{"edge": …\} or \{"vertex": …\}), kept by its persistent name; a sketch's point or curve (\{"sketch": id or name, "point" or "curve": its id\}); a fixed point \{"point": \[x, y, z\]\}; a plane \{"plane": …\}; an axis \{"axis": X, Y, Z or a construction axis's name\}; a construction point \{"construct\_point": name\}; or a plane's name.

- ` anyOf 1 ` — ` object `
    - ` type ` — ` enum ` (required in this object): enum: ` ["point", "datum", "origin", "vertex", "edge", "face", "plane", "world", "axis", "construct_point", "sketch_point", "sketch_curve", "sketch_plane", "snap"] `
- ` anyOf 2 ` — ` object `
    - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 3 ` — ` object `
    - ` edge ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 4 ` — ` object `
    - ` vertex ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 5 ` — ` not specified ` \| ` not specified `
    - ` sketch ` — [` SketchRef `](#input-json-schema-type-sketchref) (required in this object)
    - ` anyOf 1 ` — ` not specified `
        - ` point ` — ` string ` (required in this object)
    - ` anyOf 2 ` — ` not specified `
        - ` curve ` — ` string ` (required in this object)
- ` anyOf 6 ` — ` object `
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 7 ` — ` object `
    - ` plane ` — [` Plane `](#input-json-schema-type-plane) (required in this object)
- ` anyOf 8 ` — ` object `
    - ` axis ` — ` string ` (required in this object)
- ` anyOf 9 ` — ` object `
    - ` construct_point ` — ` string ` (required in this object)
- ` anyOf 10 ` — ` string `

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type LineIds

` array ` of (` string `)

Curve ids of the frame sketch's lines, each once. minItems: ` 1 `; maxItems: ` 1000 `

- ` Array item ` — ` string `

#### Input JSON Schema type MemberGroupParams

` object `

One group's explicit lines and independent placement, in the feature's shared section.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` lines ` | [` LineIds `](#input-json-schema-type-lineids) | Yes | The frame sketch's line ids, each once; a group must list its lines. |  |
| ` anchor ` | [` AnchorParam `](#input-json-schema-type-anchorparam) \| ` null ` | No | The profile point on each line. Default: origin. |  |
| ` angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | The profile's rotation about each line. Default: zero. |  |
| ` body_name ` | [` MemberName `](#input-json-schema-type-membername) \| ` null ` | No | The base name of this group's members. Default: the profile's description. |  |
| ` locate ` | ` null ` \| ` array ` of (` number `) | No | The profile point on each line, \[x, y\] in mm from the profile's own origin. Takes precedence over \`anchor\`. | default: ` null ` |
| ` mirror ` | ` boolean \| null ` | No | Mirror the section before turning it. Default: false. | default: ` null ` |
| ` offset ` | ` null ` \| ` array ` of (` number `) | No | How far the profile is moved from its \`anchor\`, \[a, b\] in mm along its own axes as drawn; kept when the profile's size changes. Not together with \`locate\`. | default: ` null ` |


#### Input JSON Schema type MemberGroups

` array ` of ([` MemberGroupParams `](#input-json-schema-type-membergroupparams))

minItems: ` 1 `; maxItems: ` 1000 `

- ` Array item ` — [` MemberGroupParams `](#input-json-schema-type-membergroupparams)

#### Input JSON Schema type MemberName

` string `

A name: text that isn't blank, at most 128 characters once trimmed of the whitespace around it. pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `


#### Input JSON Schema type MemberNames

` object `

Names to keep, by line id. A name is text that isn't blank, at most 128 characters once trimmed.


#### Input JSON Schema type MemberPairParam

` object `

One member between two points: from \`a\` to \`b\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` GeoRef `](#input-json-schema-type-georef) | Yes | Where the member starts: a vertex, a sketch point (a 3D sketch node as \`wire:index\`), a construction point, a snap point or the origin. Not a fixed point. |  |
| ` b ` | [` GeoRef `](#input-json-schema-type-georef) | Yes | Where it ends, somewhere else; a point as \`a\` is. |  |
| ` id ` | ` string \| null ` | No | The pair's id (\`pair\<N\>\`, below \`next\_pair\`) as the feature has it, which Edit Feature gives back for each pair it keeps. Default: the next free one. | default: ` null ` |


#### Input JSON Schema type MemberPairs

` array ` of ([` MemberPairParam `](#input-json-schema-type-memberpairparam))

Pairs of points, one member each, from \`a\` to \`b\`. minItems: ` 1 `; maxItems: ` 1000 `

- ` Array item ` — [` MemberPairParam `](#input-json-schema-type-memberpairparam)

#### Input JSON Schema type MemberTurns

` object `

Each member's own turn about its line in degrees, by line or pair id, added to its group's angle.


#### Input JSON Schema type NextPair

` integer `

The number the next new pair's id takes (\`pair\<N\>\`). minimum: ` 0 `; maximum: ` 4294967295 `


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

#### Input JSON Schema type ProfileCustomParam

` object `

Embedded custom section geometry for \`frame.member\` (\`profile\_custom\`), as sent by the Section Picker dialog and Edit Feature.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` regions ` | ` array<any> ` | Yes | Exact 2D section regions in millimetres around the section's origin. |  |
| ` label ` | ` string \| null ` | No | Optional human-readable label for default member naming. | default: ` null ` |
| ` origin ` | ` not specified ` | No | Optional provenance metadata from the source DXF or SolidCraft file. | default: ` null ` |


#### Input JSON Schema type ProfileFileParam

` object `

An external DXF or SolidCraft file section specification for \`frame.member\` (\`profile\_file\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` file_name ` | ` string \| null ` | No | Optional display file name when supplying \`text\`. | default: ` null ` |
| ` format ` | ` string \| null ` | No | Optional explicit file format (\`"dxf"\` or \`"solidcraft"\`). | default: ` null ` |
| ` layers ` | ` array \| null ` | No | For DXF files: optional list of layer names to include. | default: ` null ` |
| ` path ` | ` string \| null ` | No | Path to a DXF or SolidCraft design/part file on disk. Give \`path\` or \`text\`. | default: ` null ` |
| ` regions ` | ` array \| null ` | No | Enclosed area indices to combine into the frame member section (default: all outer material faces). | default: ` null ` |
| ` sketch ` | [` SketchRef `](#input-json-schema-type-sketchref) \| ` null ` | No | For SolidCraft files: sketch id or name inside the file. |  |
| ` text ` | ` string \| null ` | No | Inline DXF or JSON design text. Give \`text\` or \`path\`. | default: ` null ` |
| ` units ` | ` string \| null ` | No | For DXF files: unit mode (\`"file"\`, \`"mm"\`, \`"in"\`, or \`"cm"\`). Default: \`"file"\`. | default: ` null ` |


#### Input JSON Schema type ProfileParam

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

A built-in profile: \{"kind": bar \| round\_bar \| rect\_tube \| round\_tube \| angle \| channel \| i\_beam, …its dimensions\}. Each dimension is a number in the design's units or a length expression over its parameters ("tube\_wall", "2 in"); a channel's \`flange\_slope\` is an angle, a number of degrees or an angle expression. \`frame.profile.list\` gives each kind's dimensions and an example. A dimension that is left out and isn't required takes a default worked out from the profile's size. Or a standard steel size by name, \{"size": "RSC 203x89"\}, alone: it brings its own dimensions (\`frame.profile.list\` lists the sizes).

- ` anyOf 1 ` — ` object `
    - ` corner_radius ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` height ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` kind ` — ` enum ` (required in this object): enum: ` ["bar"] `
    - ` width ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
- ` anyOf 2 ` — ` object `
    - ` diameter ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` kind ` — ` enum ` (required in this object): enum: ` ["round_bar"] `
- ` anyOf 3 ` — ` object `
    - ` height ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` inner_radius ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` kind ` — ` enum ` (required in this object): enum: ` ["rect_tube"] `
    - ` outer_radius ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` wall ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` width ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
- ` anyOf 4 ` — ` object `
    - ` diameter ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` kind ` — ` enum ` (required in this object): enum: ` ["round_tube"] `
    - ` wall ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
- ` anyOf 5 ` — ` object `
    - ` height ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` kind ` — ` enum ` (required in this object): enum: ` ["angle"] `
    - ` root_radius ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` thickness ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` toe_radius ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` width ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
- ` anyOf 6 ` — ` object `
    - ` flange ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` flange_slope ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` height ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` kind ` — ` enum ` (required in this object): enum: ` ["channel"] `
    - ` root_radius ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` toe_radius ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` web ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` width ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
- ` anyOf 7 ` — ` object `
    - ` flange ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` height ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` kind ` — ` enum ` (required in this object): enum: ` ["i_beam"] `
    - ` root_radius ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` web ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` width ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
- ` anyOf 8 ` — ` object `
    - ` kind ` — ` enum `: enum: ` ["bar", "round_bar", "rect_tube", "round_tube", "angle", "channel", "i_beam"] `
    - ` size ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 64 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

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

#### Input JSON Schema type SketchRef

` number \| string `

A sketch's feature id (a number) or its name.


#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type UpParam

` string `

The world axis that is up for a member's profile: Z (the default), or another axis for a part drawn with that axis up. enum: ` ["X", "-X", "Y", "-Y", "Z", "-Z"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "AnchorParam": {
      "description": "The profile point that is placed: its origin (the default; a built-in profile's centre), `center` (its bounding box's centre), `centroid`, or a corner or edge middle of its bounding box.",
      "enum": [
        "origin",
        "center",
        "centroid",
        "top_left",
        "top",
        "top_right",
        "left",
        "right",
        "bottom_left",
        "bottom",
        "bottom_right"
      ],
      "type": "string"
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
    "CornerParam": {
      "description": "How members ending at one point are cut.",
      "enum": [
        "auto",
        "none",
        "mitre",
        "butt"
      ],
      "type": "string"
    },
    "CornersParam": {
      "description": "Corners, crossings and overlaps finished their own way: the 2 to 1000 members that meet there (lines' or pairs' ids), in order (the first runs through, or stays whole), and the corner type, with its own `gap` and `coped` (a butt there copes the butting tube; default: the frame's). An older script's `corner` reads as `kind`, and its `flip` is saved as today's order with the first two swapped.",
      "items": {
        "anyOf": [
          {
            "not": {
              "required": [
                "corner"
              ]
            },
            "required": [
              "kind"
            ]
          },
          {
            "not": {
              "required": [
                "kind"
              ]
            },
            "required": [
              "corner"
            ]
          }
        ],
        "properties": {
          "coped": {
            "type": "boolean"
          },
          "corner": {
            "enum": [
              "auto",
              "none",
              "mitre",
              "butt"
            ],
            "type": "string"
          },
          "flip": {
            "type": "boolean"
          },
          "gap": {
            "type": [
              "string",
              "number"
            ]
          },
          "kind": {
            "enum": [
              "auto",
              "none",
              "mitre",
              "butt"
            ],
            "type": "string"
          },
          "members": {
            "items": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "properties": {
                    "feature": {
                      "type": "string"
                    },
                    "line": {
                      "type": "string"
                    }
                  },
                  "required": [
                    "line"
                  ],
                  "type": "object"
                }
              ]
            },
            "maxItems": 1000,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "members"
        ],
        "type": "object"
      },
      "maxItems": 1000,
      "type": "array"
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
    "GeoRef": {
      "anyOf": [
        {
          "properties": {
            "type": {
              "enum": [
                "point",
                "datum",
                "origin",
                "vertex",
                "edge",
                "face",
                "plane",
                "world",
                "axis",
                "construct_point",
                "sketch_point",
                "sketch_curve",
                "sketch_plane",
                "snap"
              ]
            }
          },
          "required": [
            "type"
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
          "not": {
            "required": [
              "type"
            ]
          },
          "properties": {
            "vertex": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "vertex"
          ],
          "type": "object"
        },
        {
          "anyOf": [
            {
              "properties": {
                "point": {
                  "type": "string"
                }
              },
              "required": [
                "point"
              ]
            },
            {
              "properties": {
                "curve": {
                  "type": "string"
                }
              },
              "required": [
                "curve"
              ]
            }
          ],
          "not": {
            "anyOf": [
              {
                "required": [
                  "type"
                ]
              }
            ]
          },
          "properties": {
            "sketch": {
              "$ref": "#/$defs/SketchRef"
            }
          },
          "required": [
            "sketch"
          ],
          "type": "object"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "type"
                ]
              },
              {
                "required": [
                  "sketch"
                ]
              }
            ]
          },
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
          "not": {
            "anyOf": [
              {
                "required": [
                  "type"
                ]
              },
              {
                "required": [
                  "sketch"
                ]
              }
            ]
          },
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
          "not": {
            "anyOf": [
              {
                "required": [
                  "type"
                ]
              },
              {
                "required": [
                  "sketch"
                ]
              },
              {
                "required": [
                  "plane"
                ]
              }
            ]
          },
          "properties": {
            "axis": {
              "type": "string"
            }
          },
          "required": [
            "axis"
          ],
          "type": "object"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "type"
                ]
              },
              {
                "required": [
                  "sketch"
                ]
              },
              {
                "required": [
                  "plane"
                ]
              }
            ]
          },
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
          "type": "string"
        }
      ],
      "description": "Geometry to build from, the first of these forms that fits: a reference as saved ({\"type\": …}, as timeline.inspect gives one back); a point in mm on a face, edge or vertex of a body ({\"face\": [x, y, z]}, {\"edge\": …} or {\"vertex\": …}), kept by its persistent name; a sketch's point or curve ({\"sketch\": id or name, \"point\" or \"curve\": its id}); a fixed point {\"point\": [x, y, z]}; a plane {\"plane\": …}; an axis {\"axis\": X, Y, Z or a construction axis's name}; a construction point {\"construct_point\": name}; or a plane's name."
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
    "LineIds": {
      "description": "Curve ids of the frame sketch's lines, each once.",
      "items": {
        "type": "string"
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": "array",
      "uniqueItems": true
    },
    "MemberGroupParams": {
      "additionalProperties": false,
      "description": "One group's explicit lines and independent placement, in the feature's shared section.",
      "properties": {
        "anchor": {
          "anyOf": [
            {
              "$ref": "#/$defs/AnchorParam"
            },
            {
              "type": "null"
            }
          ],
          "description": "The profile point on each line. Default: origin."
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
          "description": "The profile's rotation about each line. Default: zero."
        },
        "body_name": {
          "anyOf": [
            {
              "$ref": "#/$defs/MemberName"
            },
            {
              "type": "null"
            }
          ],
          "description": "The base name of this group's members. Default: the profile's description."
        },
        "lines": {
          "$ref": "#/$defs/LineIds",
          "description": "The frame sketch's line ids, each once; a group must list its lines."
        },
        "locate": {
          "anyOf": [
            {
              "type": "null"
            },
            {
              "items": {
                "maximum": 10000.0,
                "minimum": -10000.0,
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            }
          ],
          "default": null,
          "description": "The profile point on each line, [x, y] in mm from the profile's own origin. Takes\nprecedence over `anchor`."
        },
        "mirror": {
          "default": null,
          "description": "Mirror the section before turning it. Default: false.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "offset": {
          "anyOf": [
            {
              "type": "null"
            },
            {
              "items": {
                "maximum": 20000.0,
                "minimum": -20000.0,
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            }
          ],
          "default": null,
          "description": "How far the profile is moved from its `anchor`, [a, b] in mm along its own axes as drawn;\nkept when the profile's size changes. Not together with `locate`."
        }
      },
      "required": [
        "lines"
      ],
      "type": "object"
    },
    "MemberGroups": {
      "items": {
        "$ref": "#/$defs/MemberGroupParams"
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": "array"
    },
    "MemberName": {
      "description": "A name: text that isn't blank, at most 128 characters once trimmed of the whitespace around it.",
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "MemberNames": {
      "additionalProperties": {
        "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
        "type": "string"
      },
      "description": "Names to keep, by line id. A name is text that isn't blank, at most 128 characters once trimmed.",
      "maxProperties": 1000,
      "type": "object"
    },
    "MemberPairParam": {
      "additionalProperties": false,
      "description": "One member between two points: from `a` to `b`.",
      "properties": {
        "a": {
          "$ref": "#/$defs/GeoRef",
          "description": "Where the member starts: a vertex, a sketch point (a 3D sketch node as `wire:index`), a\nconstruction point, a snap point or the origin. Not a fixed point."
        },
        "b": {
          "$ref": "#/$defs/GeoRef",
          "description": "Where it ends, somewhere else; a point as `a` is."
        },
        "id": {
          "default": null,
          "description": "The pair's id (`pair<N>`, below `next_pair`) as the feature has it, which Edit Feature\ngives back for each pair it keeps. Default: the next free one.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "a",
        "b"
      ],
      "type": "object"
    },
    "MemberPairs": {
      "description": "Pairs of points, one member each, from `a` to `b`.",
      "items": {
        "$ref": "#/$defs/MemberPairParam"
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": "array"
    },
    "MemberTurns": {
      "additionalProperties": {
        "maximum": 3600.0,
        "minimum": -3600.0,
        "type": "number"
      },
      "description": "Each member's own turn about its line in degrees, by line or pair id, added to its group's angle.",
      "maxProperties": 1000,
      "type": "object"
    },
    "NextPair": {
      "description": "The number the next new pair's id takes (`pair<N>`).",
      "maximum": 4294967295,
      "minimum": 0,
      "type": "integer"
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
    "ProfileCustomParam": {
      "additionalProperties": false,
      "description": "Embedded custom section geometry for `frame.member` (`profile_custom`), as sent by the Section\nPicker dialog and Edit Feature.",
      "properties": {
        "label": {
          "default": null,
          "description": "Optional human-readable label for default member naming.",
          "type": [
            "string",
            "null"
          ]
        },
        "origin": {
          "default": null,
          "description": "Optional provenance metadata from the source DXF or SolidCraft file."
        },
        "regions": {
          "description": "Exact 2D section regions in millimetres around the section's origin.",
          "items": true,
          "type": "array"
        }
      },
      "required": [
        "regions"
      ],
      "type": "object"
    },
    "ProfileFileParam": {
      "additionalProperties": false,
      "description": "An external DXF or SolidCraft file section specification for `frame.member` (`profile_file`).",
      "properties": {
        "file_name": {
          "default": null,
          "description": "Optional display file name when supplying `text`.",
          "type": [
            "string",
            "null"
          ]
        },
        "format": {
          "default": null,
          "description": "Optional explicit file format (`\"dxf\"` or `\"solidcraft\"`).",
          "type": [
            "string",
            "null"
          ]
        },
        "layers": {
          "default": null,
          "description": "For DXF files: optional list of layer names to include.",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "path": {
          "default": null,
          "description": "Path to a DXF or SolidCraft design/part file on disk. Give `path` or `text`.",
          "type": [
            "string",
            "null"
          ]
        },
        "regions": {
          "default": null,
          "description": "Enclosed area indices to combine into the frame member section (default: all outer material faces).",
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
          "anyOf": [
            {
              "$ref": "#/$defs/SketchRef"
            },
            {
              "type": "null"
            }
          ],
          "description": "For SolidCraft files: sketch id or name inside the file."
        },
        "text": {
          "default": null,
          "description": "Inline DXF or JSON design text. Give `text` or `path`.",
          "type": [
            "string",
            "null"
          ]
        },
        "units": {
          "default": null,
          "description": "For DXF files: unit mode (`\"file\"`, `\"mm\"`, `\"in\"`, or `\"cm\"`). Default: `\"file\"`.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "ProfileParam": {
      "anyOf": [
        {
          "additionalProperties": false,
          "properties": {
            "corner_radius": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "height": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "kind": {
              "enum": [
                "bar"
              ]
            },
            "width": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            }
          },
          "required": [
            "kind",
            "width",
            "height"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "diameter": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "kind": {
              "enum": [
                "round_bar"
              ]
            }
          },
          "required": [
            "kind",
            "diameter"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "height": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "inner_radius": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "kind": {
              "enum": [
                "rect_tube"
              ]
            },
            "outer_radius": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "wall": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "width": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            }
          },
          "required": [
            "kind",
            "width",
            "height",
            "wall"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "diameter": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "kind": {
              "enum": [
                "round_tube"
              ]
            },
            "wall": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            }
          },
          "required": [
            "kind",
            "diameter",
            "wall"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "height": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "kind": {
              "enum": [
                "angle"
              ]
            },
            "root_radius": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "thickness": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "toe_radius": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "width": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            }
          },
          "required": [
            "kind",
            "width",
            "height",
            "thickness"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "flange": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "flange_slope": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "height": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "kind": {
              "enum": [
                "channel"
              ]
            },
            "root_radius": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "toe_radius": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "web": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "width": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            }
          },
          "required": [
            "kind",
            "height",
            "width",
            "web",
            "flange"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "flange": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "height": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "kind": {
              "enum": [
                "i_beam"
              ]
            },
            "root_radius": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "web": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "width": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            }
          },
          "required": [
            "kind",
            "height",
            "width",
            "web",
            "flange"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "enum": [
                "bar",
                "round_bar",
                "rect_tube",
                "round_tube",
                "angle",
                "channel",
                "i_beam"
              ]
            },
            "size": {
              "maxLength": 64,
              "minLength": 1,
              "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
              "type": "string"
            }
          },
          "required": [
            "size"
          ],
          "type": "object"
        }
      ],
      "description": "A built-in profile: {\"kind\": bar | round_bar | rect_tube | round_tube | angle | channel | i_beam, …its dimensions}. Each dimension is a number in the design's units or a length expression over its parameters (\"tube_wall\", \"2 in\"); a channel's `flange_slope` is an angle, a number of degrees or an angle expression. `frame.profile.list` gives each kind's dimensions and an example. A dimension that is left out and isn't required takes a default worked out from the profile's size. Or a standard steel size by name, {\"size\": \"RSC 203x89\"}, alone: it brings its own dimensions (`frame.profile.list` lists the sizes)."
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
    "SketchRef": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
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
    "UpParam": {
      "description": "The world axis that is up for a member's profile: Z (the default), or another axis for a part drawn with that axis up.",
      "enum": [
        "X",
        "-X",
        "Y",
        "-Y",
        "Z",
        "-Z"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "allOf": [
    {
      "anyOf": [
        {
          "required": [
            "sketch"
          ]
        },
        {
          "required": [
            "pairs"
          ]
        }
      ]
    },
    {
      "anyOf": [
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "profile_sketch"
                ]
              },
              {
                "required": [
                  "profile_file"
                ]
              },
              {
                "required": [
                  "profile_custom"
                ]
              }
            ]
          },
          "required": [
            "profile"
          ]
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "profile"
                ]
              },
              {
                "required": [
                  "profile_file"
                ]
              },
              {
                "required": [
                  "profile_custom"
                ]
              }
            ]
          },
          "required": [
            "profile_sketch"
          ]
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "profile"
                ]
              },
              {
                "required": [
                  "profile_sketch"
                ]
              },
              {
                "required": [
                  "profile_custom"
                ]
              }
            ]
          },
          "required": [
            "profile_file"
          ]
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "profile"
                ]
              },
              {
                "required": [
                  "profile_sketch"
                ]
              },
              {
                "required": [
                  "profile_file"
                ]
              }
            ]
          },
          "required": [
            "profile_custom"
          ]
        }
      ]
    },
    {
      "anyOf": [
        {
          "properties": {
            "groups": {
              "type": "null"
            }
          }
        },
        {
          "properties": {
            "anchor": {
              "type": "null"
            },
            "angle": {
              "type": "null"
            },
            "body_name": {
              "type": "null"
            },
            "continuous": {
              "type": "null"
            },
            "lines": {
              "type": "null"
            },
            "locate": {
              "type": "null"
            },
            "mirror": {
              "type": "null"
            },
            "offset": {
              "type": "null"
            }
          },
          "required": [
            "sketch"
          ]
        }
      ]
    },
    {
      "anyOf": [
        {
          "properties": {
            "groups": {
              "maxItems": 1
            }
          }
        },
        {
          "properties": {
            "coped": {
              "enum": [
                false,
                null
              ]
            },
            "corner": {
              "enum": [
                "none",
                null
              ]
            },
            "corners": {
              "maxItems": 0
            },
            "fit_ends": {
              "enum": [
                false,
                null
              ]
            },
            "flip": {
              "enum": [
                false,
                null
              ]
            },
            "gap": {
              "type": "null"
            },
            "pairs": {
              "type": "null"
            }
          }
        }
      ]
    }
  ],
  "description": "Lay structural members along the lines of a frame sketch and between pairs of points: one\nbody per line or pair, from its start to its end, its cross-section square to it. The section\nis a built-in `profile` or the profiles of a `profile_sketch`, one of them. Each member keeps\nits name when other lines or pairs are added or deleted. Returns the feature and the bodies it\nmade.",
  "properties": {
    "anchor": {
      "anyOf": [
        {
          "$ref": "#/$defs/AnchorParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "The profile point that sits on each line. Default: origin."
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
      "description": "How far the profile turns about the line, a number of degrees or an expression. Default:\n0, which puts its y as near world up as the line allows (a vertical member's x along\nworld X)."
    },
    "body_name": {
      "anyOf": [
        {
          "$ref": "#/$defs/MemberName"
        },
        {
          "type": "null"
        }
      ],
      "description": "What the members are named after, then numbered: `Rail`, `Rail (2)`… Default: the\nstandard size's name (`RSC 203x89`), the profile's description (`Rect Tube 40x40x3`), or\nthe profile sketch's name."
    },
    "continuous": {
      "default": null,
      "description": "One member along explicit, ordered tangent lines and circular arcs. Default: false.\nRequires corner None without overrides, fitting, coping, Flip, gap or point pairs.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "coped": {
      "default": null,
      "description": "Every butt joint cut to the other tube's real shape (its outline, radii kept, hole filled):\nbutts, ends on a tube's middle, crossings, overlaps and fitted ends. Mitres stay mitres; not\nunder `none`. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "corner": {
      "anyOf": [
        {
          "$ref": "#/$defs/CornerParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "How two members ending at one point are cut: `none` (ends square to their lines),\n`mitre`, `butt` or `auto` (each corner by its angle). Default: none. An older script's\n`coped_butt` reads as `butt` with `coped`."
    },
    "corners": {
      "anyOf": [
        {
          "$ref": "#/$defs/CornersParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "Corners finished their own way, each named by its members' (2 to 1000) line or pair ids."
    },
    "exact_regions": {
      "default": null,
      "description": "With `profile_sketch`: each index or point pick in `profiles` is exactly the region it\nnames, where it would otherwise take the whole drawn profile a face's projected outline\ncuts into regions. Default: false. Not used with `profile`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "fit_ends": {
      "default": null,
      "description": "Free ends are fitted to the tubes of earlier Frame Members. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "flip": {
      "default": null,
      "description": "With a butt: the other member runs through. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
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
      "description": "The weld gap left at every welded end (0 to 1000 mm, a length or an expression): each mitre plane moves half\nof it back along its member, a butting end stops this far off the member it meets, and every fitted or coped\nend, a crossing's pieces' included, stands this far off; through members keep their length, and tubes notched\nwhere they overlap take none. A corner's own `gap` takes precedence. Default: 0."
    },
    "groups": {
      "anyOf": [
        {
          "$ref": "#/$defs/MemberGroups"
        },
        {
          "type": "null"
        }
      ],
      "description": "Independently placed groups sharing the profile. Multi-group frames currently need\nsketch lines with corner none and no corner overrides, point pairs or finishing options."
    },
    "lines": {
      "anyOf": [
        {
          "$ref": "#/$defs/LineIds"
        },
        {
          "type": "null"
        }
      ],
      "description": "The lines or arcs to lay members along, by curve id. One member each, unless continuous. Default: every straight\nline drawn in the sketch that isn't construction, projected or otherwise linked, or of no\nlength."
    },
    "locate": {
      "default": null,
      "description": "The profile point that sits on each line, [x, y] in mm from the profile's own origin (a\nbar's or an angle's bottom-left corner, a channel's web back at mid-height, the centre of\nother profiles). Takes precedence over `anchor`; the member stays attached at that point\nwhen the profile's size changes.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": [
        "array",
        "null"
      ]
    },
    "mirror": {
      "default": null,
      "description": "The profile mirrored across its y axis, before it turns. Default: false.",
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
    "names": {
      "anyOf": [
        {
          "$ref": "#/$defs/MemberNames"
        },
        {
          "type": "null"
        }
      ],
      "description": "Names to keep, by line id, as Edit Feature keeps them. A line not listed gets a name from\n`body_name`."
    },
    "next_pair": {
      "anyOf": [
        {
          "$ref": "#/$defs/NextPair"
        },
        {
          "type": "null"
        }
      ],
      "description": "The number the next new pair's id takes, which Edit Feature gives back so that a removed\npair's id is never given again. Default: one past the highest id given."
    },
    "offset": {
      "default": null,
      "description": "How far the profile is moved from its `anchor`, [a, b] in mm along its own axes as drawn\n(mirrored when the member is). It is measured from the anchor again when the profile's\nsize changes. Not together with `locate`.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": [
        "array",
        "null"
      ]
    },
    "pairs": {
      "anyOf": [
        {
          "$ref": "#/$defs/MemberPairs"
        },
        {
          "type": "null"
        }
      ],
      "description": "Members between two points, one each, after the lines' members; each point is found\nagain whenever the design changes, so the member follows it. Give it, `sketch` or both."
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
      "description": "The bodies taking part, which every feature records; each an existing body or `*`. Members\nare new bodies, whatever this lists."
    },
    "profile": {
      "$ref": "#/$defs/ProfileParam",
      "description": "The section as a built-in profile. Give it or `profile_sketch`, not both."
    },
    "profile_custom": {
      "$ref": "#/$defs/ProfileCustomParam",
      "description": "The section as embedded exact 2D regions (from the Section Picker or Edit Feature). Give\none of `profile`, `profile_sketch`, `profile_file` or `profile_custom`."
    },
    "profile_file": {
      "$ref": "#/$defs/ProfileFileParam",
      "description": "The section from an external DXF or SolidCraft design/part file. Give one of `profile`,\n`profile_sketch`, `profile_file` or `profile_custom`."
    },
    "profile_sketch": {
      "$ref": "#/$defs/SketchRef",
      "description": "The section as a sketch: its profiles, in the sketch's own x and y around its origin. It\ncan't be the frame sketch. Give one of `profile`, `profile_sketch`, `profile_file` or `profile_custom`."
    },
    "profiles": {
      "$ref": "#/$defs/Profiles",
      "description": "With `profile_sketch`: which of its profiles are the section, as `solid.extrude` takes\nthem. Default: its material, nested loops alternating, so two circles make a tube. Not\nused with `profile`."
    },
    "sketch": {
      "$ref": "#/$defs/SketchRef",
      "description": "The frame sketch, 2D or 3D, by id or name. Give it, `pairs` or both."
    },
    "turns": {
      "anyOf": [
        {
          "$ref": "#/$defs/MemberTurns"
        },
        {
          "type": "null"
        }
      ],
      "description": "Each member's own turn about its line, in degrees, by line or pair id: turned further about the centre of the\nprofile's box, as Rotate Member turns it (it stays where it is), not about the anchor as `angle` turns the\ngroup; its orientation adds to `angle`'s. Its corners, fits and later features meet it turned. Straight\nmembers only. A whole turn is none. Default: none."
    },
    "up": {
      "anyOf": [
        {
          "$ref": "#/$defs/UpParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "The world axis that is up for the profile: its y points that way as far as each line\nallows, and lines along it are vertical members (their x along world X, or world Y when X\nis up). Default: Z."
    }
  },
  "title": "FrameMemberParams",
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
sketch?: the frame sketch (id or name; 2D or 3D); lines?: [curve ids] (one member each; default: every straight line drawn in the sketch: not construction, not projected or otherwise linked, not of no length); pairs?: [{a, b}] (one straight member from point a to point b each, after the lines' members, found again whenever the design changes; a and b are point references: {vertex: [x,y,z]}, {sketch, point} (a 3D sketch node as `wire:index`), {construct_point: name}, a snap point or the origin, as saved ({type, …}) too; typed coordinates are not points here; each pair is named pair1, pair2… and a pair's id is never given again; Edit Feature gives back the pairs it keeps with their `id` and `next_pair`, and an `id` without `next_pair` is refused); give `sketch`, `pairs` or both; continuous?: bool (default false; one member along explicitly selected lines and circular arcs in connected tangent path order, curves reversed as needed, stable member id `$path`; corner None only, without overrides, Fit Ends, Coped, Flip, gap or point pairs); profile: {kind: bar|round_bar|rect_tube|round_tube|angle|channel|i_beam, …its dimensions: each a number in the design's units or a length expression over its parameters ("tube_wall", "2 in"); a channel's flange_slope is an angle (a number of degrees)} (frame.profile.list gives each kind's dimensions and an example; dimensions left out take defaults from the profile's size) | {size: a standard steel size by name, such as "RSC 203x89", "PFC 200x90x30", "RSA 50x50x5", "UA 100x50x8", "SHS 100x100x5", "RHS 200x100x6.3", "CHS 42.4x3.2", "IPE 200", "HEA 200" (or "HE 200 A") or "UPN 200" (frame.profile.list lists them), alone: it brings its dimensions} | profile_sketch: a sketch whose profile is the section, in its own x and y around its origin, with profiles?: picks as solid.extrude takes them (default: its material, nested loops alternating, so two circles make a tube); anchor?: origin|center|centroid|top_left|top|top_right|left|right|bottom_left|bottom|bottom_right (the profile point that sits on each line, default origin); locate?: [x,y] (the profile point that sits on each line, in mm from the profile's own origin: a bar's or an angle's bottom-left corner, a channel's web back at mid-height, the centre of other profiles; takes precedence over `anchor` and keeps the member attached at that point when the profile size changes); offset?: [a,b] (how far the profile is moved from its anchor, in mm along its own axes as drawn; measured from the anchor again when the profile size changes; not with locate); corner?: auto|none|mitre|butt (how members ending at one point are cut; default none); flip?: bool (a butt's other member runs through); fit_ends?: bool (fit free ends to earlier Frame Members' tubes; default false); coped?: bool (cut every butt joint to the other tube's real shape, radii kept: butts, ends on a tube's middle, crossings, overlaps and fitted ends, mitres left as they are; not under none; default false; an older `coped_butt`, the frame's or an override's, reads as butt with coped); corners?: [{members: [2 to 1000 line or pair ids, or {line}], kind: auto|none|mitre|butt, gap?: length expr}] (that corner's, crossing's or overlap's own type, and its own weld gap; the members in order: the first runs through a butt, or stays whole at a crossing or overlap, and of three or more the first two make the corner; an older script's `corner` reads as `kind`, and its `flip` is saved as the order today's rules give with the first two swapped; an overlap takes no gap); gap?: length expr (the weld gap at every welded end, 0…1000 mm, default 0: each mitre plane half of it back, a butting or fitted end, a crossing's pieces' included, that far off the member it meets; through members keep their length, overlaps are notched without it); angle?: angle expr (the profile turned about the line; default 0: its y as near world up as the line allows, a vertical member's x along world X); up?: X|-X|Y|-Y|Z|-Z (the world axis that is up for the profile, default Z; a part drawn with Y up takes Y, so its members need no angle and lines along Y are its vertical members, their x along world X, or world Y when X is up); mirror?: bool (the profile mirrored across its y axis); name?; body_name? (what the members are named after, then numbered: `Rail`, `Rail (2)`…; default the size's name, `RSC 203x89`, the profile's description, `Rect Tube 40x40x3`, or the profile sketch's name); names?: {line or pair id: name} (names to keep, as Edit Feature keeps them); turns?: {line or pair id: degrees} (each straight member's own turn about its line, about the centre of the profile's box as Rotate Member turns it, so it stays where it is; `angle` turns the group about the anchor instead; the orientations add; its corners and fits and later features meet it turned; a number within ±3600, a whole turn is none; refused on an arc or a continuous member other than one straight line: not supported yet, as for Rotate Member). One body per line or pair, from its start to its end; each member keeps its name when other lines or pairs are added or deleted. Returns the feature and the bodies it made
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "frame_member",
  "id": "frame.member",
  "label": "Frame Member",
  "panel": "CREATE",
  "params": "sketch?: the frame sketch (id or name; 2D or 3D); lines?: [curve ids] (one member each; default: every straight line drawn in the sketch: not construction, not projected or otherwise linked, not of no length); pairs?: [{a, b}] (one straight member from point a to point b each, after the lines' members, found again whenever the design changes; a and b are point references: {vertex: [x,y,z]}, {sketch, point} (a 3D sketch node as `wire:index`), {construct_point: name}, a snap point or the origin, as saved ({type, …}) too; typed coordinates are not points here; each pair is named pair1, pair2… and a pair's id is never given again; Edit Feature gives back the pairs it keeps with their `id` and `next_pair`, and an `id` without `next_pair` is refused); give `sketch`, `pairs` or both; continuous?: bool (default false; one member along explicitly selected lines and circular arcs in connected tangent path order, curves reversed as needed, stable member id `$path`; corner None only, without overrides, Fit Ends, Coped, Flip, gap or point pairs); profile: {kind: bar|round_bar|rect_tube|round_tube|angle|channel|i_beam, …its dimensions: each a number in the design's units or a length expression over its parameters (\"tube_wall\", \"2 in\"); a channel's flange_slope is an angle (a number of degrees)} (frame.profile.list gives each kind's dimensions and an example; dimensions left out take defaults from the profile's size) | {size: a standard steel size by name, such as \"RSC 203x89\", \"PFC 200x90x30\", \"RSA 50x50x5\", \"UA 100x50x8\", \"SHS 100x100x5\", \"RHS 200x100x6.3\", \"CHS 42.4x3.2\", \"IPE 200\", \"HEA 200\" (or \"HE 200 A\") or \"UPN 200\" (frame.profile.list lists them), alone: it brings its dimensions} | profile_sketch: a sketch whose profile is the section, in its own x and y around its origin, with profiles?: picks as solid.extrude takes them (default: its material, nested loops alternating, so two circles make a tube); anchor?: origin|center|centroid|top_left|top|top_right|left|right|bottom_left|bottom|bottom_right (the profile point that sits on each line, default origin); locate?: [x,y] (the profile point that sits on each line, in mm from the profile's own origin: a bar's or an angle's bottom-left corner, a channel's web back at mid-height, the centre of other profiles; takes precedence over `anchor` and keeps the member attached at that point when the profile size changes); offset?: [a,b] (how far the profile is moved from its anchor, in mm along its own axes as drawn; measured from the anchor again when the profile size changes; not with locate); corner?: auto|none|mitre|butt (how members ending at one point are cut; default none); flip?: bool (a butt's other member runs through); fit_ends?: bool (fit free ends to earlier Frame Members' tubes; default false); coped?: bool (cut every butt joint to the other tube's real shape, radii kept: butts, ends on a tube's middle, crossings, overlaps and fitted ends, mitres left as they are; not under none; default false; an older `coped_butt`, the frame's or an override's, reads as butt with coped); corners?: [{members: [2 to 1000 line or pair ids, or {line}], kind: auto|none|mitre|butt, gap?: length expr}] (that corner's, crossing's or overlap's own type, and its own weld gap; the members in order: the first runs through a butt, or stays whole at a crossing or overlap, and of three or more the first two make the corner; an older script's `corner` reads as `kind`, and its `flip` is saved as the order today's rules give with the first two swapped; an overlap takes no gap); gap?: length expr (the weld gap at every welded end, 0…1000 mm, default 0: each mitre plane half of it back, a butting or fitted end, a crossing's pieces' included, that far off the member it meets; through members keep their length, overlaps are notched without it); angle?: angle expr (the profile turned about the line; default 0: its y as near world up as the line allows, a vertical member's x along world X); up?: X|-X|Y|-Y|Z|-Z (the world axis that is up for the profile, default Z; a part drawn with Y up takes Y, so its members need no angle and lines along Y are its vertical members, their x along world X, or world Y when X is up); mirror?: bool (the profile mirrored across its y axis); name?; body_name? (what the members are named after, then numbered: `Rail`, `Rail (2)`…; default the size's name, `RSC 203x89`, the profile's description, `Rect Tube 40x40x3`, or the profile sketch's name); names?: {line or pair id: name} (names to keep, as Edit Feature keeps them); turns?: {line or pair id: degrees} (each straight member's own turn about its line, about the centre of the profile's box as Rotate Member turns it, so it stays where it is; `angle` turns the group about the anchor instead; the orientations add; its corners and fits and later features meet it turned; a number within ±3600, a whole turn is none; refused on an arc or a continuous member other than one straight line: not supported yet, as for Rotate Member). One body per line or pair, from its start to its end; each member keeps its name when other lines or pairs are added or deleted. Returns the feature and the bodies it made",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": false,
      "label": "Frame Member",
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
| 0.79.0 (current) | metadata changed | output: modified |
| 0.77.0 | unchanged | input: modified |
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
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | metadata changed | input: modified |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | unchanged | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
