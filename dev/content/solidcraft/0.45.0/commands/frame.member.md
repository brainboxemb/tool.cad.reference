{
  "referenceBackend": "solidcraft",
  "referenceCategory": "frame",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "frame.member",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/frame.member.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/frame.member.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/frame.member.json)

## Input JSON Schema

Lay structural members along the lines of a frame sketch: one body per line, from its start to its end, its cross-section square to the line. The section is a built-in \`profile\` or the profiles of a \`profile\_sketch\`, one of them. Each member keeps its name when other lines are added or deleted. Returns the feature and the bodies it made.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sketch ` | [` SketchRef `](#input-json-schema-type-sketchref) | Yes | The frame sketch, 2D or 3D, by id or name. |  |
| ` anchor ` | [` AnchorParam `](#input-json-schema-type-anchorparam) \| ` null ` | No | The profile point that sits on each line. Default: origin. |  |
| ` angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | How far the profile turns about the line, a number of degrees or an expression. Default: 0, which puts its y as near world up as the line allows (a vertical member's x along world X). |  |
| ` body_name ` | [` MemberName `](#input-json-schema-type-membername) \| ` null ` | No | What the members are named after, then numbered: \`Rail\`, \`Rail (2)\`… Default: the standard size's name (\`RSC 203x89\`), the profile's description (\`Rect Tube 40x40x3\`), or the profile sketch's name. |  |
| ` exact_regions ` | ` boolean \| null ` | No | With \`profile\_sketch\`: each index or point pick in \`profiles\` is exactly the region it names, where it would otherwise take the whole drawn profile a face's projected outline cuts into regions. Default: false. Not used with \`profile\`. | default: ` null ` |
| ` lines ` | [` LineIds `](#input-json-schema-type-lineids) \| ` null ` | No | The lines to lay members along, by curve id, one member each. Default: every straight line drawn in the sketch that isn't construction, projected or otherwise linked, or of no length. |  |
| ` locate ` | ` array \| null ` | No | The profile point that sits on each line, \[x, y\] in mm from the profile's own origin (a bar's or an angle's bottom-left corner, a channel's web back at mid-height, the centre of other profiles). Takes precedence over \`anchor\`; the member stays attached at that point when the profile's size changes. | default: ` null `; minItems: ` 2 `; maxItems: ` 2 ` |
| ` mirror ` | ` boolean \| null ` | No | The profile mirrored across its y axis, before it turns. Default: false. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` names ` | [` MemberNames `](#input-json-schema-type-membernames) \| ` null ` | No | Names to keep, by line id, as Edit Feature keeps them. A line not listed gets a name from \`body\_name\`. |  |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, which every feature records; each an existing body or \`\*\`. Members are new bodies, whatever this lists. |  |
| ` profile ` | [` ProfileParam `](#input-json-schema-type-profileparam) | No | The section as a built-in profile. Give it or \`profile\_sketch\`, not both. |  |
| ` profile_sketch ` | [` SketchRef `](#input-json-schema-type-sketchref) | No | The section as a sketch: its profiles, in the sketch's own x and y around its origin. It can't be the frame sketch. Give it or \`profile\`, not both. |  |
| ` profiles ` | [` Profiles `](#input-json-schema-type-profiles) | No | With \`profile\_sketch\`: which of its profiles are the section, as \`solid.extrude\` takes them. Default: its material, nested loops alternating, so two circles make a tube. Not used with \`profile\`. |  |


### Structure: ` anchor `

- ` anyOf 1 ` — [` AnchorParam `](#input-json-schema-type-anchorparam)
- ` anyOf 2 ` — ` null `

### Structure: ` angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` body_name `

- ` anyOf 1 ` — [` MemberName `](#input-json-schema-type-membername)
- ` anyOf 2 ` — ` null `

### Structure: ` lines `

- ` anyOf 1 ` — [` LineIds `](#input-json-schema-type-lineids)
- ` anyOf 2 ` — ` null `

### Structure: ` locate `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` names `

- ` anyOf 1 ` — [` MemberNames `](#input-json-schema-type-membernames)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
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

#### Input JSON Schema type LineIds

` array ` of (` string `)

Curve ids of the frame sketch's lines, each once. minItems: ` 1 `; maxItems: ` 1000 `

- ` Array item ` — ` string `

#### Input JSON Schema type MemberName

` string `

A name: text that isn't blank, at most 128 characters once trimmed of the whitespace around it. pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `


#### Input JSON Schema type MemberNames

` object `

Names to keep, by line id. A name is text that isn't blank, at most 128 characters once trimmed.


#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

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

` string ` \| ` integer ` \| ` array ` of (` integer `) \| ` array ` of (` object `) \| ` array ` of (` array ` of (` string `) \| ` object ` \| ` object `) \| ` object ` \| ` object ` \| ` object `

Which sketch profiles to use: "all" (the default, any case), an index, or a list of indices, of \{"point": \[x, y\]\} inside a profile, or of curve selections (a list of curve ids, \{"curves": \[ids\]\} or \{"loops": \[...\]\}). Picks by index or point are stored by the curves around the profile.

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
- ` anyOf 6 ` — ` object ` \| ` object ` \| ` object `: Internal selections written by the app.
    - ` anyOf 1 ` — ` object `
        - ` type ` — ` enum ` (required in this object): enum: ` ["whole_boundaries"] `
    - ` anyOf 2 ` — ` object `
        - ` offset_boundaries ` — ` array ` of (` string `) (required in this object): minItems: ` 1 `; maxItems: ` 128 `
            - ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `
    - ` anyOf 3 ` — ` object `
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
              "not": {
                "properties": {
                  "type": {
                    "enum": [
                      "whole_boundaries"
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
      "description": "Which sketch profiles to use: \"all\" (the default, any case), an index, or a list of indices, of {\"point\": [x, y]} inside a profile, or of curve selections (a list of curve ids, {\"curves\": [ids]} or {\"loops\": [...]}). Picks by index or point are stored by the curves around the profile."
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
  "anyOf": [
    {
      "not": {
        "required": [
          "profile_sketch"
        ]
      },
      "required": [
        "profile"
      ]
    },
    {
      "not": {
        "required": [
          "profile"
        ]
      },
      "required": [
        "profile_sketch"
      ]
    }
  ],
  "description": "Lay structural members along the lines of a frame sketch: one body per line, from its start\nto its end, its cross-section square to the line. The section is a built-in `profile` or the\nprofiles of a `profile_sketch`, one of them. Each member keeps its name when other lines are\nadded or deleted. Returns the feature and the bodies it made.",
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
    "exact_regions": {
      "default": null,
      "description": "With `profile_sketch`: each index or point pick in `profiles` is exactly the region it\nnames, where it would otherwise take the whole drawn profile a face's projected outline\ncuts into regions. Default: false. Not used with `profile`.",
      "type": [
        "boolean",
        "null"
      ]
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
      "description": "The lines to lay members along, by curve id, one member each. Default: every straight\nline drawn in the sketch that isn't construction, projected or otherwise linked, or of no\nlength."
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
    "profile_sketch": {
      "$ref": "#/$defs/SketchRef",
      "description": "The section as a sketch: its profiles, in the sketch's own x and y around its origin. It\ncan't be the frame sketch. Give it or `profile`, not both."
    },
    "profiles": {
      "$ref": "#/$defs/Profiles",
      "description": "With `profile_sketch`: which of its profiles are the section, as `solid.extrude` takes\nthem. Default: its material, nested loops alternating, so two circles make a tube. Not\nused with `profile`."
    },
    "sketch": {
      "$ref": "#/$defs/SketchRef",
      "description": "The frame sketch, 2D or 3D, by id or name."
    }
  },
  "required": [
    "sketch"
  ],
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
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds. | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a Boolean that needed a retry, a reference found again elsewhere), or \`null\`. |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` changed_bodies `

- ` Array item ` — ` string `

### Structure: ` created_bodies `

- ` Array item ` — ` string `

### Structure: ` notice `

- ` anyOf 1 ` — [` FeatureNotice `](#output-json-schema-type-featurenotice)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` removed_bodies `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
| ` message ` | ` string ` | Yes | The text to show. |  |


#### Output JSON Schema type NoticeAction

` object `

A command a notice offers to run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string ` | Yes | The command's id. |  |
| ` label ` | ` string ` | Yes | The action's label. |  |
| ` params ` | ` not specified ` | Yes | Its parameters. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FeatureNotice": {
      "description": "Something a feature's result tells the user without stopping them, with an action to take.",
      "properties": {
        "action": {
          "$ref": "#/$defs/NoticeAction",
          "description": "The command that changes the feature as the notice offers."
        },
        "contact": {
          "description": "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold).",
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
    "NoticeAction": {
      "description": "A command a notice offers to run.",
      "properties": {
        "command": {
          "description": "The command's id.",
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
    "changed_bodies": {
      "description": "Bodies that were there before and now have other geometry.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "created_bodies": {
      "description": "The bodies the feature made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "feature": {
      "description": "The new feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "ms": {
      "description": "How long the feature took to evaluate, in milliseconds.",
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
    "removed_bodies": {
      "description": "Bodies that are gone.",
      "items": {
        "type": "string"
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
sketch: the frame sketch (id or name; 2D or 3D); lines?: [curve ids] (one member each; default: every straight line drawn in the sketch: not construction, not projected or otherwise linked, not of no length); profile: {kind: bar|round_bar|rect_tube|round_tube|angle|channel|i_beam, …its dimensions: each a number in the design's units or a length expression over its parameters ("tube_wall", "2 in"); a channel's flange_slope is an angle (a number of degrees)} (frame.profile.list gives each kind's dimensions and an example; dimensions left out take defaults from the profile's size) | {size: a standard steel size by name, such as "RSC 203x89", "PFC 200x90x30", "RSA 50x50x5", "SHS 100x100x5", "RHS 200x100x6.3" or "CHS 42.4x3.2" (frame.profile.list lists them), alone: it brings its dimensions} | profile_sketch: a sketch whose profile is the section, in its own x and y around its origin, with profiles?: picks as solid.extrude takes them (default: its material, nested loops alternating, so two circles make a tube); anchor?: origin|center|centroid|top_left|top|top_right|left|right|bottom_left|bottom|bottom_right (the profile point that sits on each line, default origin); locate?: [x,y] (the profile point that sits on each line, in mm from the profile's own origin: a bar's or an angle's bottom-left corner, a channel's web back at mid-height, the centre of other profiles; takes precedence over `anchor` and keeps the member attached at that point when the profile size changes); angle?: angle expr (the profile turned about the line; default 0: its y as near world up as the line allows, a vertical member's x along world X); mirror?: bool (the profile mirrored across its y axis); name?; body_name? (what the members are named after, then numbered: `Rail`, `Rail (2)`…; default the size's name, `RSC 203x89`, the profile's description, `Rect Tube 40x40x3`, or the profile sketch's name); names?: {line id: name} (names to keep, as Edit Feature keeps them). One body per line, from its start to its end; each member keeps its name when other lines are added or deleted. Returns the feature and the bodies it made
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "frame_member",
  "id": "frame.member",
  "label": "Frame Member",
  "panel": "CREATE",
  "params": "sketch: the frame sketch (id or name; 2D or 3D); lines?: [curve ids] (one member each; default: every straight line drawn in the sketch: not construction, not projected or otherwise linked, not of no length); profile: {kind: bar|round_bar|rect_tube|round_tube|angle|channel|i_beam, …its dimensions: each a number in the design's units or a length expression over its parameters (\"tube_wall\", \"2 in\"); a channel's flange_slope is an angle (a number of degrees)} (frame.profile.list gives each kind's dimensions and an example; dimensions left out take defaults from the profile's size) | {size: a standard steel size by name, such as \"RSC 203x89\", \"PFC 200x90x30\", \"RSA 50x50x5\", \"SHS 100x100x5\", \"RHS 200x100x6.3\" or \"CHS 42.4x3.2\" (frame.profile.list lists them), alone: it brings its dimensions} | profile_sketch: a sketch whose profile is the section, in its own x and y around its origin, with profiles?: picks as solid.extrude takes them (default: its material, nested loops alternating, so two circles make a tube); anchor?: origin|center|centroid|top_left|top|top_right|left|right|bottom_left|bottom|bottom_right (the profile point that sits on each line, default origin); locate?: [x,y] (the profile point that sits on each line, in mm from the profile's own origin: a bar's or an angle's bottom-left corner, a channel's web back at mid-height, the centre of other profiles; takes precedence over `anchor` and keeps the member attached at that point when the profile size changes); angle?: angle expr (the profile turned about the line; default 0: its y as near world up as the line allows, a vertical member's x along world X); mirror?: bool (the profile mirrored across its y axis); name?; body_name? (what the members are named after, then numbered: `Rail`, `Rail (2)`…; default the size's name, `RSC 203x89`, the profile's description, `Rect Tube 40x40x3`, or the profile sketch's name); names?: {line id: name} (names to keep, as Edit Feature keeps them). One body per line, from its start to its end; each member keeps its name when other lines are added or deleted. Returns the feature and the bodies it made",
  "shortcut": null,
  "tab": "WELDMENTS"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/frame.member.md) | metadata changed | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/frame.member.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/frame.member.md) | unchanged | input: modified, output: modified |
| [0.54.1](../../0.54.1/commands/frame.member.md) | unchanged | input: modified |
| [0.53.0](../../0.53.0/commands/frame.member.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/frame.member.md) | unchanged | input: modified |
| [0.50.0](../../0.50.0/commands/frame.member.md) | metadata changed | input: modified |
| [0.49.0](../../0.49.0/commands/frame.member.md) | metadata changed | input: modified |
| [0.48.1](../../0.48.1/commands/frame.member.md) | metadata changed | input: modified, output: modified |
| 0.45.0 (current) | unchanged | input: modified |
| [0.43.0](../../0.43.0/commands/frame.member.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/frame.member.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
