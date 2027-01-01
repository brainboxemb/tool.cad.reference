{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "solid.pattern.rectangular",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/solid.pattern.rectangular.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/solid.pattern.rectangular.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/solid.pattern.rectangular.json)

## Input JSON Schema

Copy features, bodies, components or picked faces in a row, or a grid with a second direction. Give one of \`features\`, \`bodies\`, \`components\` or \`faces\`. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dir1 ` | [` PatternDir `](#input-json-schema-type-patterndir) | Yes | The first direction. |  |
| ` alignment ` | ` string ` | No | Where the original sits along the first direction. Default: right, the original at the start. | enum: ` ["left", "center", "right"] ` |
| ` alignment2 ` | ` string ` | No | Where the original sits along the second direction. Default: right. | enum: ` ["left", "center", "right"] ` |
| ` bodies ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | The bodies to copy, by name. Used when \`components\` is left out or empty. |  |
| ` body ` | ` string \| null ` | No | The body \`faces\` are on. Default: the one body the points lie on. |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_name_start ` | ` integer \| null ` | No | First copy index for \{i\}, default 1. | minimum: ` 0 `; format: ` "uint64" ` |
| ` body_name_template ` | ` string \| null ` | No | Copy name template: \{i\} is the copy index, \{j\} the body within a feature copy. Multiple new bodies per feature copy require \{j\}. Originals keep their names. |  |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` components ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | The components to place more of, by id or name, each from its first placement. The reply then lists the new occurrences. Not with \`occurrences\`. |  |
| ` copy_at_end1 ` | ` boolean \| null ` | No | \`spacing\_extent\`: one more copy exactly at the extent's end when the spacing doesn't divide it, so only the last gap is shorter. Default false. | default: ` null ` |
| ` copy_at_end2 ` | ` boolean \| null ` | No | As \`copy\_at\_end1\`, along the second direction. | default: ` null ` |
| ` count1 ` | [` NumberExpr `](#input-json-schema-type-numberexpr) | No | How many along the first direction, the original included: a whole number or an expression that gives one. Not needed with \`spacing\_extent\`. |  |
| ` count2 ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | How many along the second direction, the original included. |  |
| ` dir2 ` | [` PatternDir `](#input-json-schema-type-patterndir) \| ` null ` | No | A second direction, for a grid. Default: none, a single row. |  |
| ` distance1 ` | [` PatternDistanceParam `](#input-json-schema-type-patterndistanceparam) \| ` null ` | No | What sets the first direction's copies: \`count\_spacing\` (the default: \`count1\` and \`spacing1\`), \`count\_extent\` (\`count1\` and \`extent1\`; the spacing is the extent divided by one less than the count) or \`spacing\_extent\` (\`spacing1\` and \`extent1\`; as many copies as fit, none past the extent's end), \`count\_list\` (\`count1\` and \`spacing\_list1\`), or \`count\_total\` (\`count1\` and \`extent1\`, including seed width; body or feature seeds). |  |
| ` distance2 ` | [` PatternDistanceParam `](#input-json-schema-type-patterndistanceparam) \| ` null ` | No | What sets the second direction's copies, as \`distance1\`. |  |
| ` extent1 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The distance from the first copy to the last along the first direction, greater than zero, for \`count\_extent\` and \`spacing\_extent\`; occupied length for \`count\_total\`. |  |
| ` extent2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The extent along the second direction. |  |
| ` faces ` | [` FaceRefs `](#input-json-schema-type-facerefs) \| ` null ` | No | The faces of a pocket, hole or boss of one body, by a point on each or their names: what they close in is copied, and each copy cut from or joined to that body. Where the picked faces alone do not close, the rest of the pocket or boss is taken too and the reply warns. Not with \`features\`, \`bodies\`, \`components\`, \`occurrences\` or \`join\`. |  |
| ` features ` | [` NameOrIdList `](#input-json-schema-type-nameoridlist) \| ` null ` | No | The features to copy, by name or id. Used when \`bodies\` and \`components\` are left out or empty. |  |
| ` join ` | ` boolean \| null ` | No | Join the bodies copied from and their copies where they touch or overlap, so a part patterned from one piece is one body at any count; copies that touch nothing stay bodies of their own (#21625). Default: false, every copy a body of its own. |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` occurrences ` | ` array \| null ` | No | Exact component placement paths from the root to place again. A new pattern whose paths are each a root-level placement (two of one component too), or all inside one subassembly's first placement, none a copy a pattern places, is a pattern of those components (a timeline feature whose copies follow the placements picked), unless the active component is placed moved or turned. Otherwise they are all placed once, as free placements, and the reply warns. Not with \`components\`. | default: ` null ` |
| ` offset1 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | No | Nonnegative length to leave before \`reference1\`. Defaults to zero. |  |
| ` offset2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | No | Nonnegative length to leave before \`reference2\`. Defaults to zero. |  |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` reference1 ` | [` GeoRef `](#input-json-schema-type-georef) | No | First direction's final position from a straight edge, planar face or plane. Also give \`count1\`. |  |
| ` reference2 ` | [` GeoRef `](#input-json-schema-type-georef) | No | Second direction's final position from geometry. Also give \`dir2\` and \`count2\`. |  |
| ` reversed ` | ` boolean ` | No | Flip the first direction; for an even count centred, selects the extra side. |  |
| ` reversed2 ` | ` boolean ` | No | Flip the second direction. |  |
| ` skip ` | ` array ` of (` integer ` \| ` array ` of (` array<not specified> `)) | No | One-based copy numbers to leave out. The original (1) always remains. | maxItems: ` 10000 ` |
| ` skip_members ` | ` array ` of (` array<not specified> `) | No | Individually omitted copies as \[instance, source feature name or ID, zero-based member\]. The original is 1 and cannot be skipped; the first copy is 2. For bodies the source is 0. Saved placement steps and stable member identities can be sent back unchanged. | maxItems: ` 100000 ` |
| ` spacing1 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | No | The step between neighbours along the first direction. Not needed with \`count\_extent\`. |  |
| ` spacing2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The step between neighbours along the second direction. |  |
| ` spacing_list1 ` | ` array \| null ` | No | \`count\_list\`: the gaps between neighbours along the first direction, each greater than zero, used in turn and from the start again: \`\[10, 20, 30\]\` with a count of 5 puts the copies at 10, 30, 60 and 70. Centred, the list runs out from the original on both sides. |  |
| ` spacing_list2 ` | ` array \| null ` | No | As \`spacing\_list1\`, along the second direction. |  |


### Structure: ` bodies `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` components `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` count2 `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` dir2 `

- ` anyOf 1 ` — [` PatternDir `](#input-json-schema-type-patterndir)
- ` anyOf 2 ` — ` null `

### Structure: ` distance1 `

- ` anyOf 1 ` — [` PatternDistanceParam `](#input-json-schema-type-patterndistanceparam)
- ` anyOf 2 ` — ` null `

### Structure: ` distance2 `

- ` anyOf 1 ` — [` PatternDistanceParam `](#input-json-schema-type-patterndistanceparam)
- ` anyOf 2 ` — ` null `

### Structure: ` extent1 `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` extent2 `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` faces `

- ` anyOf 1 ` — [` FaceRefs `](#input-json-schema-type-facerefs)
- ` anyOf 2 ` — ` null `

### Structure: ` features `

- ` anyOf 1 ` — [` NameOrIdList `](#input-json-schema-type-nameoridlist)
- ` anyOf 2 ` — ` null `

### Structure: ` occurrences `

- ` Array item ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` skip `

- ` Array item ` — ` integer ` \| ` array ` of (` array<not specified> `)
    - ` anyOf 1 ` — ` integer `: minimum: ` 2 `; maximum: ` 10000 `
    - ` anyOf 2 ` — ` array ` of (` array<not specified> `): minItems: ` 1 `; maxItems: ` 9 `
        - ` Array item ` — ` array<not specified> `: minItems: ` 3 `; maxItems: ` 3 `
            - ` Item 1 ` — ` integer `: minimum: ` 1 `
            - ` Item 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 9999 `
            - ` Item 3 ` — ` integer `: minimum: ` 0 `; maximum: ` 9999 `
        - ` Item 1 ` — ` array<not specified> `: minItems: ` 3 `; maxItems: ` 3 `
            - ` Item 1 ` — ` enum `: enum: ` [0] `
            - ` Item 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 9999 `
            - ` Item 3 ` — ` integer `: minimum: ` 0 `; maximum: ` 9999 `

### Structure: ` skip_members `

- ` Array item ` — ` array<not specified> `: minItems: ` 3 `; maxItems: ` 3 `
    - ` Item 1 ` — ` integer ` \| ` array ` of (` array<not specified> `)
        - ` anyOf 1 ` — ` integer `: minimum: ` 2 `; maximum: ` 10000 `
        - ` anyOf 2 ` — ` array ` of (` array<not specified> `): minItems: ` 1 `; maxItems: ` 9 `
            - ` Array item ` — ` array<not specified> `: minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` Item 1 ` — ` array<not specified> `: minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
    - ` Item 2 ` — ` integer ` \| ` string `
        - ` anyOf 1 ` — ` integer `: minimum: ` 0 `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `
    - ` Item 3 ` — ` integer ` \| ` object ` \| ` object ` \| ` object ` \| ` object `
        - ` anyOf 1 ` — ` integer `: minimum: ` 0 `; maximum: ` 99999 `
        - ` anyOf 2 ` — ` object `
            - ` type ` — ` enum ` (required in this object): enum: ` ["single"] `
        - ` anyOf 3 ` — ` object `
            - ` point ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 4096 `
            - ` sketch ` — ` integer ` (required in this object): minimum: ` 0 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["sketch_point"] `
        - ` anyOf 4 ` — ` object `
            - ` curves ` — ` array ` of (` string `) (required in this object): minItems: ` 1 `; maxItems: ` 10000 `
                - Further nesting: see exact JSON Schema.
            - ` sketch ` — ` integer ` (required in this object): minimum: ` 0 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["profile"] `
        - ` anyOf 5 ` — ` object `
            - ` body ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 4096 `
            - ` path ` — ` array ` of (` integer `) (required in this object): maxItems: ` 64 `
                - Further nesting: see exact JSON Schema.
            - ` type ` — ` enum ` (required in this object): enum: ` ["body"] `

### Structure: ` spacing2 `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` spacing_list1 `

- ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)

### Structure: ` spacing_list2 `

- ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)

### Referenced types

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type FaceRef

[` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` string `

A face: a point in mm on it (\[x, y, z\], \{"x", "y", "z"\} or \{"point": \[x, y, z\]\}), or its name as model.faces lists it (at most 512 bytes of UTF-8).

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` object `
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 3 ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `

#### Input JSON Schema type FaceRefs

` array ` of ([` FaceRef `](#input-json-schema-type-faceref))

The faces, 1 to 4096. minItems: ` 1 `; maxItems: ` 4096 `

- ` Array item ` — [` FaceRef `](#input-json-schema-type-faceref)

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

#### Input JSON Schema type NameList

` string ` \| ` array ` of (` string `)

A name, or a list of names (at most 10000).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type NameOrIdList

` string ` \| ` array ` of (` string ` \| ` integer `)

A name, or a list of names and ids (at most 10000). A number is an id.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string ` \| ` integer `): maxItems: ` 10000 `
    - ` Array item ` — ` string ` \| ` integer `
        - ` anyOf 1 ` — ` string `
        - ` anyOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type NumberExpr

` number ` \| ` string `

A number with no unit, or an expression such as "k / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type PatternDir

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. The vector's length does not change the step.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type PatternDistanceParam

` string `

A rectangular pattern direction's distance type, as \`features::pattern\_direction\` reads it. enum: ` ["count_spacing", "count_extent", "count_total", "spacing_extent", "count_list"] `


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

#### Input JSON Schema type SketchRef

` number \| string `

A sketch's feature id (a number) or its name.


#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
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
    "FaceRefs": {
      "description": "The faces, 1 to 4096.",
      "items": {
        "$ref": "#/$defs/FaceRef"
      },
      "maxItems": 4096,
      "minItems": 1,
      "type": "array"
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
    "NameList": {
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
      "description": "A name, or a list of names (at most 10000)."
    },
    "NameOrIdList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "anyOf": [
              {
                "type": "string"
              },
              {
                "minimum": 0,
                "type": "integer"
              }
            ]
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names and ids (at most 10000). A number is an id."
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
    "PatternDir": {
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
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. The vector's length does not change the step."
    },
    "PatternDistanceParam": {
      "description": "A rectangular pattern direction's distance type, as `features::pattern_direction` reads it.",
      "enum": [
        "count_spacing",
        "count_extent",
        "count_total",
        "spacing_extent",
        "count_list"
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copy features, bodies, components or picked faces in a row, or a grid with a second direction.\nGive one of `features`, `bodies`, `components` or `faces`. One undo step.",
  "properties": {
    "alignment": {
      "description": "Where the original sits along the first direction. Default: right,\nthe original at the start.",
      "enum": [
        "left",
        "center",
        "right"
      ],
      "type": "string"
    },
    "alignment2": {
      "description": "Where the original sits along the second direction. Default: right.",
      "enum": [
        "left",
        "center",
        "right"
      ],
      "type": "string"
    },
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies to copy, by name. Used when `components` is left out or empty."
    },
    "body": {
      "description": "The body `faces` are on. Default: the one body the points lie on.",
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
    "body_name_start": {
      "description": "First copy index for {i}, default 1.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "body_name_template": {
      "description": "Copy name template: {i} is the copy index, {j} the body within a feature copy.\nMultiple new bodies per feature copy require {j}. Originals keep their names.",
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
    "components": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The components to place more of, by id or name, each from its first placement. The reply\nthen lists the new occurrences. Not with `occurrences`."
    },
    "copy_at_end1": {
      "default": null,
      "description": "`spacing_extent`: one more copy exactly at the extent's end when the spacing doesn't divide\nit, so only the last gap is shorter. Default false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "copy_at_end2": {
      "default": null,
      "description": "As `copy_at_end1`, along the second direction.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "count1": {
      "$ref": "#/$defs/NumberExpr",
      "description": "How many along the first direction, the original included: a whole number or an\nexpression that gives one. Not needed with `spacing_extent`."
    },
    "count2": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How many along the second direction, the original included."
    },
    "dir1": {
      "$ref": "#/$defs/PatternDir",
      "description": "The first direction."
    },
    "dir2": {
      "anyOf": [
        {
          "$ref": "#/$defs/PatternDir"
        },
        {
          "type": "null"
        }
      ],
      "description": "A second direction, for a grid. Default: none, a single row."
    },
    "distance1": {
      "anyOf": [
        {
          "$ref": "#/$defs/PatternDistanceParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "What sets the first direction's copies: `count_spacing` (the default: `count1` and\n`spacing1`), `count_extent` (`count1` and `extent1`; the spacing is the extent divided by\none less than the count) or `spacing_extent` (`spacing1` and `extent1`; as many copies as\nfit, none past the extent's end), `count_list` (`count1` and `spacing_list1`), or\n`count_total` (`count1` and `extent1`, including seed width; body or feature seeds)."
    },
    "distance2": {
      "anyOf": [
        {
          "$ref": "#/$defs/PatternDistanceParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "What sets the second direction's copies, as `distance1`."
    },
    "extent1": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The distance from the first copy to the last along the first direction, greater than\nzero, for `count_extent` and `spacing_extent`; occupied length for `count_total`."
    },
    "extent2": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The extent along the second direction."
    },
    "faces": {
      "anyOf": [
        {
          "$ref": "#/$defs/FaceRefs"
        },
        {
          "type": "null"
        }
      ],
      "description": "The faces of a pocket, hole or boss of one body, by a point on each or their names: what\nthey close in is copied, and each copy cut from or joined to that body. Where the picked\nfaces alone do not close, the rest of the pocket or boss is taken too and the reply warns.\nNot with `features`, `bodies`, `components`, `occurrences` or `join`."
    },
    "features": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameOrIdList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The features to copy, by name or id. Used when `bodies` and `components` are left out or empty."
    },
    "join": {
      "description": "Join the bodies copied from and their copies where they touch or overlap, so a part\npatterned from one piece is one body at any count; copies that touch nothing stay bodies of\ntheir own (#21625). Default: false, every copy a body of its own.",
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
    "occurrences": {
      "default": null,
      "description": "Exact component placement paths from the root to place again. A new pattern whose paths are\neach a root-level placement (two of one component too), or all inside one subassembly's first\nplacement, none a copy a pattern places, is a pattern of those components (a timeline feature whose copies follow the placements picked),\nunless the active component is placed moved or turned. Otherwise they are all placed once,\nas free placements, and the reply warns. Not with `components`.",
      "items": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "offset1": {
      "$ref": "#/$defs/LengthExpr",
      "description": "Nonnegative length to leave before `reference1`. Defaults to zero."
    },
    "offset2": {
      "$ref": "#/$defs/LengthExpr",
      "description": "Nonnegative length to leave before `reference2`. Defaults to zero."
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
    "reference1": {
      "$ref": "#/$defs/GeoRef",
      "description": "First direction's final position from a straight edge, planar face or plane. Also give `count1`."
    },
    "reference2": {
      "$ref": "#/$defs/GeoRef",
      "description": "Second direction's final position from geometry. Also give `dir2` and `count2`."
    },
    "reversed": {
      "description": "Flip the first direction; for an even count centred, selects the extra side.",
      "type": "boolean"
    },
    "reversed2": {
      "description": "Flip the second direction.",
      "type": "boolean"
    },
    "skip": {
      "description": "One-based copy numbers to leave out. The original (1) always remains.",
      "items": {
        "anyOf": [
          {
            "maximum": 10000,
            "minimum": 2,
            "type": "integer"
          },
          {
            "items": {
              "maxItems": 3,
              "minItems": 3,
              "not": {
                "prefixItems": [
                  {},
                  {
                    "enum": [
                      0
                    ]
                  },
                  {
                    "enum": [
                      0
                    ]
                  }
                ]
              },
              "prefixItems": [
                {
                  "minimum": 1,
                  "type": "integer"
                },
                {
                  "maximum": 9999,
                  "minimum": 0,
                  "type": "integer"
                },
                {
                  "maximum": 9999,
                  "minimum": 0,
                  "type": "integer"
                }
              ],
              "type": "array"
            },
            "maxItems": 9,
            "minItems": 1,
            "prefixItems": [
              {
                "maxItems": 3,
                "minItems": 3,
                "not": {
                  "prefixItems": [
                    {},
                    {
                      "enum": [
                        0
                      ]
                    },
                    {
                      "enum": [
                        0
                      ]
                    }
                  ]
                },
                "prefixItems": [
                  {
                    "enum": [
                      0
                    ]
                  },
                  {
                    "maximum": 9999,
                    "minimum": 0,
                    "type": "integer"
                  },
                  {
                    "maximum": 9999,
                    "minimum": 0,
                    "type": "integer"
                  }
                ],
                "type": "array"
              }
            ],
            "type": "array"
          }
        ]
      },
      "maxItems": 10000,
      "type": "array"
    },
    "skip_members": {
      "description": "Individually omitted copies as [instance, source feature name or ID, zero-based member].\nThe original is 1 and cannot be skipped; the first copy is 2. For bodies the source is 0.\nSaved placement steps and stable member identities can be sent back unchanged.",
      "items": {
        "maxItems": 3,
        "minItems": 3,
        "prefixItems": [
          {
            "anyOf": [
              {
                "maximum": 10000,
                "minimum": 2,
                "type": "integer"
              },
              {
                "items": {
                  "maxItems": 3,
                  "minItems": 3,
                  "not": {
                    "prefixItems": [
                      {},
                      {
                        "enum": [
                          0
                        ]
                      },
                      {
                        "enum": [
                          0
                        ]
                      }
                    ]
                  },
                  "prefixItems": [
                    {
                      "minimum": 1,
                      "type": "integer"
                    },
                    {
                      "maximum": 9999,
                      "minimum": 0,
                      "type": "integer"
                    },
                    {
                      "maximum": 9999,
                      "minimum": 0,
                      "type": "integer"
                    }
                  ],
                  "type": "array"
                },
                "maxItems": 9,
                "minItems": 1,
                "prefixItems": [
                  {
                    "maxItems": 3,
                    "minItems": 3,
                    "not": {
                      "prefixItems": [
                        {},
                        {
                          "enum": [
                            0
                          ]
                        },
                        {
                          "enum": [
                            0
                          ]
                        }
                      ]
                    },
                    "prefixItems": [
                      {
                        "enum": [
                          0
                        ]
                      },
                      {
                        "maximum": 9999,
                        "minimum": 0,
                        "type": "integer"
                      },
                      {
                        "maximum": 9999,
                        "minimum": 0,
                        "type": "integer"
                      }
                    ],
                    "type": "array"
                  }
                ],
                "type": "array"
              }
            ]
          },
          {
            "anyOf": [
              {
                "minimum": 0,
                "type": "integer"
              },
              {
                "maxLength": 4096,
                "minLength": 1,
                "type": "string"
              }
            ]
          },
          {
            "anyOf": [
              {
                "maximum": 99999,
                "minimum": 0,
                "type": "integer"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "type": {
                    "enum": [
                      "single"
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
                  "point": {
                    "maxLength": 4096,
                    "minLength": 1,
                    "type": "string"
                  },
                  "sketch": {
                    "minimum": 0,
                    "type": "integer"
                  },
                  "type": {
                    "enum": [
                      "sketch_point"
                    ]
                  }
                },
                "required": [
                  "sketch",
                  "point",
                  "type"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "curves": {
                    "items": {
                      "maxLength": 4096,
                      "minLength": 1,
                      "type": "string"
                    },
                    "maxItems": 10000,
                    "minItems": 1,
                    "type": "array"
                  },
                  "sketch": {
                    "minimum": 0,
                    "type": "integer"
                  },
                  "type": {
                    "enum": [
                      "profile"
                    ]
                  }
                },
                "required": [
                  "sketch",
                  "curves",
                  "type"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "body": {
                    "maxLength": 4096,
                    "minLength": 1,
                    "type": "string"
                  },
                  "path": {
                    "items": {
                      "minimum": 0,
                      "type": "integer"
                    },
                    "maxItems": 64,
                    "type": "array"
                  },
                  "type": {
                    "enum": [
                      "body"
                    ]
                  }
                },
                "required": [
                  "body",
                  "path",
                  "type"
                ],
                "type": "object"
              }
            ]
          }
        ],
        "type": "array"
      },
      "maxItems": 100000,
      "type": "array"
    },
    "spacing1": {
      "$ref": "#/$defs/LengthExpr",
      "description": "The step between neighbours along the first direction. Not needed with `count_extent`."
    },
    "spacing2": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The step between neighbours along the second direction."
    },
    "spacing_list1": {
      "description": "`count_list`: the gaps between neighbours along the first direction, each greater than\nzero, used in turn and from the start again: `[10, 20, 30]` with a count of 5 puts the\ncopies at 10, 30, 60 and 70. Centred, the list runs out from the original on both sides.",
      "items": {
        "$ref": "#/$defs/LengthExpr"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "spacing_list2": {
      "description": "As `spacing_list1`, along the second direction.",
      "items": {
        "$ref": "#/$defs/LengthExpr"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "required": [
    "dir1"
  ],
  "title": "PatternRectangularParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the patterns return: \`solid.pattern.rectangular\`, \`solid.pattern.circular\` and \`solid.pattern.path\` all finish through \`features::finish\_pattern\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

This schema is composed with ` anyOf `. Each object variant is shown separately; the exact JSON Schema below remains authoritative.

### anyOf variant 1

With \`features\` or \`bodies\`.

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
| ` body_name_start ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` body_name_template ` | ` string \| null ` | No |  |  |
| ` broken ` | ` array \| null ` | No | A fillet or chamfer made with \`after\` and \`allow\_errors: true\`: the later features it broke; empty when it broke none. Left out otherwise. |  |
| ` component ` | ` integer \| null ` | No | The component a feature made with \`operation: new\_component\`. Left out otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` error ` | ` string \| null ` | No | Why the feature fails to build, when it was kept in its failed state (\`Session::set\_keep\_failed\_features\`, #34504). Left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message: a hole's start moved to the first face, or a cut or intersect split a body into pieces (each with its volume; the first keeps the body's name, #29302). |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` picks ` | ` array ` of ([` PickedEdge `](#output-json-schema-type-pickededge)) | No | A new fillet's or chamfer's edge picks, in the order given: the edge each one took and how far the pick was from it. A pick farther off than a five-hundredth of its body's size (at least 0.001 mm) is also named in \`warning\`. Left out by every other feature. |  |
| ` sides ` | ` array ` of ([` BoundarySide `](#output-json-schema-type-boundaryside)) | No | A boundary surface's sides with g1 or g2, \`u\` before \`v\`: how the surface meets the faces beside each. Left out by every other feature, and where no side has either. |  |


### anyOf variant 2

/// With \`components\` or \`occurrences\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrences ` | ` array ` of (` integer `) | Yes | The new occurrences' ids. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` independent ` | ` array ` of ([` IndependentPlacement `](#output-json-schema-type-independentplacement)) | No | Each part a Combine had used up a body of, tools not kept: its free copies place a copy of it of its own instead, as \`occurrence.copy\` does. Left out when there is none. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warning ` | ` string \| null ` | No | Why the copies were placed once, as free placements, with no pattern feature. |  |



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


#### Output JSON Schema type IndependentPlacement

` object `

A part placed again after a Combine used up one of its bodies, tools not kept. Placed again, the part would lose that body at every placement, and the Combine refuses that. So the new placements place a copy of the part of its own, made as Paste New makes it: the part as it is shown, without that body, unlinked from it. The Combine keeps the placement it used.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body it used up. |  |
| ` combine ` | ` string ` | Yes | The Combine that used up a body of \`part\`. |  |
| ` component ` | ` integer ` | Yes | The copy, by component id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` copy ` | ` string ` | Yes | The copy of its own that the new placements place, unlinked from \`part\`. |  |
| ` part ` | ` string ` | Yes | The part placed again. |  |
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
    "IndependentPlacement": {
      "description": "A part placed again after a Combine used up one of its bodies, tools not kept. Placed again,\nthe part would lose that body at every placement, and the Combine refuses that. So the new\nplacements place a copy of the part of its own, made as Paste New makes it: the part as it is\nshown, without that body, unlinked from it. The Combine keeps the placement it used.",
      "properties": {
        "body": {
          "description": "The body it used up.",
          "type": "string"
        },
        "combine": {
          "description": "The Combine that used up a body of `part`.",
          "type": "string"
        },
        "component": {
          "description": "The copy, by component id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "copy": {
          "description": "The copy of its own that the new placements place, unlinked from `part`.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "part": {
          "description": "The part placed again.",
          "type": "string"
        }
      },
      "required": [
        "part",
        "copy",
        "component",
        "combine",
        "body"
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
  "anyOf": [
    {
      "description": "With `features` or `bodies`.",
      "properties": {
        "bodies": {
          "description": "Every body after the feature.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "body_name_start": {
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "body_name_template": {
          "type": [
            "string",
            "null"
          ]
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
      "type": "object"
    },
    {
      "description": "/// With `components` or `occurrences`.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "independent": {
          "description": "Each part a Combine had used up a body of, tools not kept: its free copies place a copy\nof it of its own instead, as `occurrence.copy` does. Left out when there is none.",
          "items": {
            "$ref": "#/$defs/IndependentPlacement"
          },
          "type": "array"
        },
        "occurrences": {
          "description": "The new occurrences' ids.",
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
        "warning": {
          "description": "Why the copies were placed once, as free placements, with no pattern feature.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "occurrences"
      ],
      "type": "object"
    }
  ],
  "description": "What the patterns return: `solid.pattern.rectangular`, `solid.pattern.circular` and\n`solid.pattern.path` all finish through `features::finish_pattern`.",
  "title": "PatternResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
features: [names or ids] | bodies: [names] | components: [names] | faces: [[x,y,z] | face names] (body?: the faces of a pocket, hole or boss, which is copied and cut from or joined to their body); body_name_start?: integer >= 0 (default 1); body_name_template?: string template (body or feature copies, join false; {i} starts at body_name_start (default 1); {j} required for multiple new bodies per feature copy; original unchanged); dir1: [x,y,z]; count1; spacing1; dir2?, count2?, spacing2?; distance1?, distance2?: count_spacing|count_extent|count_total|spacing_extent|count_list (what sets each direction; default count_spacing; count_total: count<k> and extent<k>, occupied length including seed width; count_extent: count<k> and extent<k>, the distance from the first copy to the last, spacing = extent / (count - 1); spacing_extent: spacing<k> and extent<k>, as many copies as fit, none past the extent's end; count_list: count<k> and spacing_list<k>); extent1?, extent2?: expr (greater than zero; count_total includes seed width); reference1?, reference2?: To Object for features and bodies (straight edge, planar face or plane) with quantity; offset1?, offset2?: length back from the reference along the direction (default zero); copy_at_end1?, copy_at_end2?: bool (spacing_extent: one more copy exactly at the extent's end when the spacing doesn't divide it, so only the last gap is shorter); spacing_list1?, spacing_list2?: [expr] (count_list: the gaps between neighbours, each greater than zero, used in turn and from the start again: [10, 20, 30] with count 5 puts copies at 10, 30, 60 and 70; centred, out from the original on both sides); alignment?, alignment2?: left|center|right (default right; counts include the original); reversed?, reversed2?: bool (Flip); join?: bool (join the bodies copied from and their copies where they touch or overlap; copies that touch nothing stay bodies of their own; default false); skip?: [instance numbers] omits whole placements; skip_members?: [[instance, feature name or ID, zero-based member]] omits individual openings (features and bodies only; 1 is the original and always stays, 2 is the first copy; numbers advance along direction 2 before direction 1). Saved placement steps and stable member identities can be sent back unchanged; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "pattern_rect",
  "id": "solid.pattern.rectangular",
  "label": "Rectangular Pattern",
  "panel": "CREATE",
  "params": "features: [names or ids] | bodies: [names] | components: [names] | faces: [[x,y,z] | face names] (body?: the faces of a pocket, hole or boss, which is copied and cut from or joined to their body); body_name_start?: integer >= 0 (default 1); body_name_template?: string template (body or feature copies, join false; {i} starts at body_name_start (default 1); {j} required for multiple new bodies per feature copy; original unchanged); dir1: [x,y,z]; count1; spacing1; dir2?, count2?, spacing2?; distance1?, distance2?: count_spacing|count_extent|count_total|spacing_extent|count_list (what sets each direction; default count_spacing; count_total: count<k> and extent<k>, occupied length including seed width; count_extent: count<k> and extent<k>, the distance from the first copy to the last, spacing = extent / (count - 1); spacing_extent: spacing<k> and extent<k>, as many copies as fit, none past the extent's end; count_list: count<k> and spacing_list<k>); extent1?, extent2?: expr (greater than zero; count_total includes seed width); reference1?, reference2?: To Object for features and bodies (straight edge, planar face or plane) with quantity; offset1?, offset2?: length back from the reference along the direction (default zero); copy_at_end1?, copy_at_end2?: bool (spacing_extent: one more copy exactly at the extent's end when the spacing doesn't divide it, so only the last gap is shorter); spacing_list1?, spacing_list2?: [expr] (count_list: the gaps between neighbours, each greater than zero, used in turn and from the start again: [10, 20, 30] with count 5 puts copies at 10, 30, 60 and 70; centred, out from the original on both sides); alignment?, alignment2?: left|center|right (default right; counts include the original); reversed?, reversed2?: bool (Flip); join?: bool (join the bodies copied from and their copies where they touch or overlap; copies that touch nothing stay bodies of their own; default false); skip?: [instance numbers] omits whole placements; skip_members?: [[instance, feature name or ID, zero-based member]] omits individual openings (features and bodies only; 1 is the original and always stays, 2 is the first copy; numbers advance along direction 2 before direction 1). Saved placement steps and stable member identities can be sent back unchanged; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [
    {
      "group": "Arrange",
      "in_menu": false,
      "label": "Pattern",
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
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | input: modified, output: modified |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | metadata changed | input: modified, output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | unchanged | input: introduced, output: introduced |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
