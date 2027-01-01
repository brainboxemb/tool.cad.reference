{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.machinability",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.machinability.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.machinability.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.machinability.json)

## Input JSON Schema

\`inspect.machinability\`: check whether bodies can be milled, and which cutters their inside corners ask for.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Bodies to check, by name (default: every visible solid body). |  |
| ` body ` | ` string \| null ` | No | One body to check (default: every visible solid body). | default: ` null ` |
| ` machine ` | [` Machine `](#input-json-schema-type-machine) \| ` null ` | No | The machine: \`3axis\` (default), \`3plus2\` or \`5axis\`. It only chooses the default \`setups\`. | default: ` null ` |
| ` max_ld_ratio ` | ` number \| null ` | No | The largest cutter reach over diameter, depth / (2 × radius), above 0 and at most 1e6 (default 5): a deeper round is reported. | default: ` null `; format: ` "double" ` |
| ` min_internal_radius_mm ` | ` number \| null ` | No | The smallest inside radius a cutter leaves, in mm from 0 to 1e6 (default 1.5): a concave round under it, and a sharp inside corner (radius 0), are reported. Only corners whose axis runs along a setup count. | default: ` null `; format: ` "double" ` |
| ` min_wall_mm ` | ` number \| null ` | No | The thinnest wall, in mm from 0 to 1e6 (default 1.5). Thin-wall detection is limited to two opposite parallel planar faces with material between them. | default: ` null `; format: ` "double" ` |
| ` setups ` | ` array \| null ` | No | The directions the cutter comes from, \`\[\[dx, dy, dz\], …\]\`, one to 64, each not zero. Default: \`\[\[0, 0, 1\]\]\` for \`3axis\`; the six cardinal directions (+X, -X, +Y, -Y, +Z, -Z) for \`3plus2\` and \`5axis\`. Stage 1 approximates a five-axis machine's reach with those six directions. |  |
| ` tool_diameters_mm ` | ` array \| null ` | No | The shop's cutter diameters in mm, at most 256, each above 0 (default none): each inside radius R is matched to the largest cutter of at most 2 R, and the radii that alone force a smaller cutter than the rest are reported. | default: ` null ` |


### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` machine `

- ` anyOf 1 ` — [` Machine `](#input-json-schema-type-machine)
- ` anyOf 2 ` — ` null `

### Structure: ` setups `

- ` Array item ` — [` Direction3 `](#input-json-schema-type-direction3)

### Structure: ` tool_diameters_mm `

- ` Array item ` — ` number `: format: ` "double" `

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

#### Input JSON Schema type Machine

` string `

The kind of milling machine the check judges for: \`3axis\`, three axes from one side, the cutter coming down along +Z (the default setup is \`\[0, 0, 1\]\`); \`3plus2\`, three axes after indexing the part to the six cardinal directions (±X, ±Y, ±Z); \`5axis\`, five axes, whose reach stage 1 approximates with the same six cardinal directions as \`3plus2\` (a face no cardinal direction reaches is reported). (No doc on the variants: they would make the schema a \`oneOf\` of constants instead of a plain \`enum\`.); enum: ` ["3axis", "3plus2", "5axis"] `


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
    "Machine": {
      "description": "The kind of milling machine the check judges for: `3axis`, three axes from one side, the\ncutter coming down along +Z (the default setup is `[0, 0, 1]`); `3plus2`, three axes after\nindexing the part to the six cardinal directions (±X, ±Y, ±Z); `5axis`, five axes, whose reach\nstage 1 approximates with the same six cardinal directions as `3plus2` (a face no cardinal\ndirection reaches is reported). (No doc on the variants: they would make the schema a `oneOf`\nof constants instead of a plain `enum`.)",
      "enum": [
        "3axis",
        "3plus2",
        "5axis"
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`inspect.machinability`: check whether bodies can be milled, and which cutters their inside\ncorners ask for.",
  "properties": {
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Bodies to check, by name (default: every visible solid body)."
    },
    "body": {
      "default": null,
      "description": "One body to check (default: every visible solid body).",
      "type": [
        "string",
        "null"
      ]
    },
    "machine": {
      "anyOf": [
        {
          "$ref": "#/$defs/Machine"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "The machine: `3axis` (default), `3plus2` or `5axis`. It only chooses the default\n`setups`."
    },
    "max_ld_ratio": {
      "default": null,
      "description": "The largest cutter reach over diameter, depth / (2 × radius), above 0 and at most 1e6\n(default 5): a deeper round is reported.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "min_internal_radius_mm": {
      "default": null,
      "description": "The smallest inside radius a cutter leaves, in mm from 0 to 1e6 (default 1.5): a\nconcave round under it, and a sharp inside corner (radius 0), are reported. Only\ncorners whose axis runs along a setup count.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "min_wall_mm": {
      "default": null,
      "description": "The thinnest wall, in mm from 0 to 1e6 (default 1.5). Thin-wall detection is limited\nto two opposite parallel planar faces with material between them.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "setups": {
      "description": "The directions the cutter comes from, `[[dx, dy, dz], …]`, one to 64, each not zero.\nDefault: `[[0, 0, 1]]` for `3axis`; the six cardinal directions (+X, -X, +Y, -Y, +Z, -Z)\nfor `3plus2` and `5axis`. Stage 1 approximates a five-axis machine's reach with those six\ndirections.",
      "items": {
        "$ref": "#/$defs/Direction3"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "tool_diameters_mm": {
      "default": null,
      "description": "The shop's cutter diameters in mm, at most 256, each above 0 (default none): each\ninside radius R is matched to the largest cutter of at most 2 R, and the radii that\nalone force a smaller cutter than the rest are reported.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "title": "MachinabilityParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

\`inspect.machinability\`'s reply.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies_checked ` | ` array ` of (` string `) | Yes | The bodies checked. |  |
| ` internal_radii ` | ` array ` of ([` RadiusGroup `](#output-json-schema-type-radiusgroup)) | Yes | The inside radii by size, smallest first. |  |
| ` issues ` | ` array ` of ([` Issue `](#output-json-schema-type-issue)) | Yes | The findings, bodies in order, each body's sharp corners, then its rounds, undercuts, thin walls and narrow gaps. |  |
| ` machine ` | [` Machine `](#output-json-schema-type-machine) | Yes | The machine judged for. |  |
| ` narrow_gaps_checked ` | ` boolean ` | Yes | Whether the narrow-gap pass ran to the end (false: too many planar faces, none reported). |  |
| ` setups_used ` | ` array ` of (` array ` of (` number `)) | Yes | The setups used, as unit directions the cutter comes from. |  |
| ` shadows_checked ` | ` boolean ` | Yes | Whether faces were tested for shadows by their setups. False for a body with too many faces, or one with a face a ray cannot be tested against (a blend round, a torus, a spline): faces are then judged by orientation alone, and an extra setup clears no inside corner or radius. |  |
| ` summary ` | [` Summary `](#output-json-schema-type-summary) | Yes | The findings counted. |  |
| ` thin_walls_checked ` | ` boolean ` | Yes | Whether the thin-wall pass ran to the end (false: too many planar faces, none reported). |  |
| ` tool_rationalization ` | [` ToolRationalization `](#output-json-schema-type-toolrationalization) | Yes | The cutters the radii ask for. |  |
| ` unjudged_faces ` | ` array ` of ([` UnjudgedFace `](#output-json-schema-type-unjudgedface)) | Yes | The faces the undercut test did not judge, bodies in order: only planes and cylinders are judged, so a cone, sphere, torus or spline face is listed here and never reported as an undercut, whatever \`summary.machinable\_in\_setups\` says. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | Cautions about what the check could not see. With no body named, one line names the shown mesh and surface bodies it left out (the first ten, then a count). One line when \`unjudged\_faces\` is not empty. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` bodies_checked `

- ` Array item ` — ` string `

### Structure: ` internal_radii `

- ` Array item ` — [` RadiusGroup `](#output-json-schema-type-radiusgroup)

### Structure: ` issues `

- ` Array item ` — [` Issue `](#output-json-schema-type-issue)

### Structure: ` setups_used `

- ` Array item ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` unjudged_faces `

- ` Array item ` — [` UnjudgedFace `](#output-json-schema-type-unjudgedface)

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FaceRef

` object `

A face of a body, by its record index (the index \`body\_topology\` and the picks use).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's name. |  |
| ` face ` | ` integer ` | Yes | The face's index in the body. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Issue

` object `

One finding.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's name. |  |
| ` kind ` | [` IssueKind `](#output-json-schema-type-issuekind) | Yes | What it is. |  |
| ` location ` | ` array ` of (` number `) | Yes | A point on the face or edge. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` message ` | ` string ` | Yes | What it means, in words. |  |
| ` severity ` | [` Severity `](#output-json-schema-type-severity) | Yes | How much it matters. |  |
| ` edge ` | ` integer \| null ` | No | The edge, for a sharp corner. | minimum: ` 0 `; format: ` "uint" ` |
| ` face ` | ` integer \| null ` | No | The face, for a finding about a face. | minimum: ` 0 `; format: ` "uint" ` |
| ` faces ` | ` array \| null ` | No | Both faces, for a finding between two faces (such as a narrow gap). | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` limit ` | ` number \| null ` | No | The limit it was held to: in mm, or the ratio for a high ratio, or the smallest shop cutter for a missing tool. | format: ` "double" ` |
| ` measured_mm ` | ` number \| null ` | No | The measured size in mm: the radius, the depth for a high ratio, the wall's thickness, the gap's width, 0 for a sharp corner, the largest cutter the radius allows for a missing tool. | format: ` "double" ` |
| ` ratio ` | ` number \| null ` | No | Depth over diameter, for a high ratio. | format: ` "double" ` |
| ` setup_index ` | ` integer \| null ` | No | The setup the corner runs along, by its index in \`setups\_used\`. | minimum: ` 0 `; format: ` "uint" ` |


#### Output JSON Schema type IssueKind

` "sharp_internal_corner" ` \| ` "small_internal_radius" ` \| ` "high_ld_ratio" ` \| ` "undercut" ` \| ` "thin_wall" ` \| ` "narrow_gap" ` \| ` "no_matching_tool" `

What a finding is.

- ` oneOf 1 ` — ` "sharp_internal_corner" `: An inside corner with no radius along a setup: no round cutter cuts it.
- ` oneOf 2 ` — ` "small_internal_radius" `: An inside radius under the limit.
- ` oneOf 3 ` — ` "high_ld_ratio" `: An inside radius deeper than the cutter's reach over diameter allows.
- ` oneOf 4 ` — ` "undercut" `: A face no setup reaches.
- ` oneOf 5 ` — ` "thin_wall" `: A wall thinner than the limit.
- ` oneOf 6 ` — ` "narrow_gap" `: Two planar walls facing each other along a setup, closer than the cutter diameter.
- ` oneOf 7 ` — ` "no_matching_tool" `: An inside radius smaller than half the smallest shop cutter.

#### Output JSON Schema type Machine

` string `

The kind of milling machine the check judges for: \`3axis\`, three axes from one side, the cutter coming down along +Z (the default setup is \`\[0, 0, 1\]\`); \`3plus2\`, three axes after indexing the part to the six cardinal directions (±X, ±Y, ±Z); \`5axis\`, five axes, whose reach stage 1 approximates with the same six cardinal directions as \`3plus2\` (a face no cardinal direction reaches is reported). (No doc on the variants: they would make the schema a \`oneOf\` of constants instead of a plain \`enum\`.); enum: ` ["3axis", "3plus2", "5axis"] `


#### Output JSON Schema type OrphanRadius

` object `

A radius that alone forces the smallest cutter.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes | How many rounds have it. | minimum: ` 0 `; format: ` "uint" ` |
| ` faces ` | ` array ` of ([` FaceRef `](#output-json-schema-type-faceref)) | Yes | The rounds. |  |
| ` forced_tool_mm ` | ` number ` | Yes | The cutter its radius forces, in mm. | format: ` "double" ` |
| ` next_larger_tool_mm ` | ` number ` | Yes | The next larger cutter in the shop's list, in mm. | format: ` "double" ` |
| ` radius_mm ` | ` number ` | Yes | The radius in mm. | format: ` "double" ` |
| ` suggested_radius_mm ` | ` number ` | Yes | The radius that lets the next larger cutter in: half its diameter, in mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RadiusGroup

` object `

The inside radii of one size.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes | How many rounds have it. | minimum: ` 0 `; format: ` "uint" ` |
| ` faces ` | ` array ` of ([` FaceRef `](#output-json-schema-type-faceref)) | Yes | The rounds. |  |
| ` max_depth_mm ` | ` number ` | Yes | The deepest of them along their axes, in mm. | format: ` "double" ` |
| ` max_ld_ratio ` | ` number ` | Yes | The deepest one's depth over diameter. | format: ` "double" ` |
| ` min_tool_diameter_mm ` | ` number ` | Yes | The largest cutter diameter this radius allows, 2 × the radius, in mm: a cutter of this diameter or smaller fits. | format: ` "double" ` |
| ` radius_mm ` | ` number ` | Yes | The radius in mm, to a thousandth. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` matched_tool_mm ` | ` number \| null ` | No | The largest shop cutter that fits, when \`tool\_diameters\_mm\` was given and one does. | format: ` "double" ` |


#### Output JSON Schema type Severity

` "error" ` \| ` "warning" `

How much a finding matters.

- ` oneOf 1 ` — ` "error" `: The part cannot be milled as it is.
- ` oneOf 2 ` — ` "warning" `: The part can be milled, at a cost.

#### Output JSON Schema type Summary

` object `

The findings counted.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` errors ` | ` integer ` | Yes | The errors among them. | minimum: ` 0 `; format: ` "uint" ` |
| ` high_ld ` | ` integer ` | Yes | \`high\_ld\_ratio\` findings. | minimum: ` 0 `; format: ` "uint" ` |
| ` machinable_in_setups ` | ` boolean ` | Yes | Whether every judged face is reached from at least one setup (no undercut). Only planes and cylinders are judged: see \`unjudged\_faces\`. |  |
| ` narrow_gaps ` | ` integer ` | Yes | \`narrow\_gap\` findings. | minimum: ` 0 `; format: ` "uint" ` |
| ` no_matching_tools ` | ` integer ` | Yes | \`no\_matching\_tool\` findings. | minimum: ` 0 `; format: ` "uint" ` |
| ` sharp_internal_corners ` | ` integer ` | Yes | \`sharp\_internal\_corner\` findings. | minimum: ` 0 `; format: ` "uint" ` |
| ` small_radii ` | ` integer ` | Yes | \`small\_internal\_radius\` findings. | minimum: ` 0 `; format: ` "uint" ` |
| ` thin_walls ` | ` integer ` | Yes | \`thin\_wall\` findings. | minimum: ` 0 `; format: ` "uint" ` |
| ` total_issues ` | ` integer ` | Yes | All findings. | minimum: ` 0 `; format: ` "uint" ` |
| ` undercuts ` | ` integer ` | Yes | \`undercut\` findings. | minimum: ` 0 `; format: ` "uint" ` |
| ` unjudged_faces ` | ` integer ` | Yes | The faces not judged for undercuts (the length of \`unjudged\_faces\`). | minimum: ` 0 `; format: ` "uint" ` |
| ` warnings ` | ` integer ` | Yes | The warnings among them. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ToolRationalization

` object `

The cutters the radii ask for.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` orphan_radii ` | ` array ` of ([` OrphanRadius `](#output-json-schema-type-orphanradius)) | Yes | The radii that alone force the smallest cutter. A radius is an orphan when the cutters the radii ask for are two or more, the smallest is asked for by at most two rounds and by fewer rounds than each other cutter: its rounds are the ones to open up. |  |
| ` required_tools_mm ` | ` array ` of (` number `) | Yes | The distinct shop cutters the radii are matched to, smallest first. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type UnjudgedFace

` object `

A face the undercut test did not judge: only planes and cylinders are judged, so a face on any other surface is neither reached nor an undercut.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's name. |  |
| ` face ` | ` integer ` | Yes | The face's index in the body. | minimum: ` 0 `; format: ` "uint" ` |
| ` surface ` | ` string ` | Yes | The kind of its surface: \`cone\`, \`sphere\`, \`torus\`, \`spline\`, \`revolution\`, \`blend\` or \`sweep\` (\`plane\` or \`cylinder\` for one with no shell side or boundary to read). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` location ` | ` array \| null ` | No | A point on the face's boundary, near its middle (left out for a face with no boundary). | minItems: ` 3 `; maxItems: ` 3 ` |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FaceRef": {
      "description": "A face of a body, by its record index (the index `body_topology` and the picks use).",
      "properties": {
        "body": {
          "description": "The body's name.",
          "type": "string"
        },
        "face": {
          "description": "The face's index in the body.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "body",
        "face"
      ],
      "type": "object"
    },
    "Issue": {
      "description": "One finding.",
      "properties": {
        "body": {
          "description": "The body's name.",
          "type": "string"
        },
        "edge": {
          "description": "The edge, for a sharp corner.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "face": {
          "description": "The face, for a finding about a face.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "faces": {
          "description": "Both faces, for a finding between two faces (such as a narrow gap).",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "$ref": "#/$defs/IssueKind",
          "description": "What it is."
        },
        "limit": {
          "description": "The limit it was held to: in mm, or the ratio for a high ratio, or the smallest shop\ncutter for a missing tool.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "location": {
          "description": "A point on the face or edge.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "measured_mm": {
          "description": "The measured size in mm: the radius, the depth for a high ratio, the wall's thickness,\nthe gap's width, 0 for a sharp corner, the largest cutter the radius allows for a missing\ntool.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "message": {
          "description": "What it means, in words.",
          "type": "string"
        },
        "ratio": {
          "description": "Depth over diameter, for a high ratio.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "setup_index": {
          "description": "The setup the corner runs along, by its index in `setups_used`.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "severity": {
          "$ref": "#/$defs/Severity",
          "description": "How much it matters."
        }
      },
      "required": [
        "kind",
        "severity",
        "body",
        "location",
        "message"
      ],
      "type": "object"
    },
    "IssueKind": {
      "description": "What a finding is.",
      "oneOf": [
        {
          "const": "sharp_internal_corner",
          "description": "An inside corner with no radius along a setup: no round cutter cuts it.",
          "type": "string"
        },
        {
          "const": "small_internal_radius",
          "description": "An inside radius under the limit.",
          "type": "string"
        },
        {
          "const": "high_ld_ratio",
          "description": "An inside radius deeper than the cutter's reach over diameter allows.",
          "type": "string"
        },
        {
          "const": "undercut",
          "description": "A face no setup reaches.",
          "type": "string"
        },
        {
          "const": "thin_wall",
          "description": "A wall thinner than the limit.",
          "type": "string"
        },
        {
          "const": "narrow_gap",
          "description": "Two planar walls facing each other along a setup, closer than the cutter diameter.",
          "type": "string"
        },
        {
          "const": "no_matching_tool",
          "description": "An inside radius smaller than half the smallest shop cutter.",
          "type": "string"
        }
      ]
    },
    "Machine": {
      "description": "The kind of milling machine the check judges for: `3axis`, three axes from one side, the\ncutter coming down along +Z (the default setup is `[0, 0, 1]`); `3plus2`, three axes after\nindexing the part to the six cardinal directions (±X, ±Y, ±Z); `5axis`, five axes, whose reach\nstage 1 approximates with the same six cardinal directions as `3plus2` (a face no cardinal\ndirection reaches is reported). (No doc on the variants: they would make the schema a `oneOf`\nof constants instead of a plain `enum`.)",
      "enum": [
        "3axis",
        "3plus2",
        "5axis"
      ],
      "type": "string"
    },
    "OrphanRadius": {
      "description": "A radius that alone forces the smallest cutter.",
      "properties": {
        "count": {
          "description": "How many rounds have it.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "faces": {
          "description": "The rounds.",
          "items": {
            "$ref": "#/$defs/FaceRef"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "forced_tool_mm": {
          "description": "The cutter its radius forces, in mm.",
          "format": "double",
          "type": "number"
        },
        "next_larger_tool_mm": {
          "description": "The next larger cutter in the shop's list, in mm.",
          "format": "double",
          "type": "number"
        },
        "radius_mm": {
          "description": "The radius in mm.",
          "format": "double",
          "type": "number"
        },
        "suggested_radius_mm": {
          "description": "The radius that lets the next larger cutter in: half its diameter, in mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "radius_mm",
        "count",
        "forced_tool_mm",
        "next_larger_tool_mm",
        "suggested_radius_mm",
        "faces"
      ],
      "type": "object"
    },
    "RadiusGroup": {
      "description": "The inside radii of one size.",
      "properties": {
        "count": {
          "description": "How many rounds have it.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "faces": {
          "description": "The rounds.",
          "items": {
            "$ref": "#/$defs/FaceRef"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "matched_tool_mm": {
          "description": "The largest shop cutter that fits, when `tool_diameters_mm` was given and one does.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "max_depth_mm": {
          "description": "The deepest of them along their axes, in mm.",
          "format": "double",
          "type": "number"
        },
        "max_ld_ratio": {
          "description": "The deepest one's depth over diameter.",
          "format": "double",
          "type": "number"
        },
        "min_tool_diameter_mm": {
          "description": "The largest cutter diameter this radius allows, 2 × the radius, in mm: a cutter of this\ndiameter or smaller fits.",
          "format": "double",
          "type": "number"
        },
        "radius_mm": {
          "description": "The radius in mm, to a thousandth.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "radius_mm",
        "count",
        "max_depth_mm",
        "max_ld_ratio",
        "min_tool_diameter_mm",
        "faces"
      ],
      "type": "object"
    },
    "Severity": {
      "description": "How much a finding matters.",
      "oneOf": [
        {
          "const": "error",
          "description": "The part cannot be milled as it is.",
          "type": "string"
        },
        {
          "const": "warning",
          "description": "The part can be milled, at a cost.",
          "type": "string"
        }
      ]
    },
    "Summary": {
      "description": "The findings counted.",
      "properties": {
        "errors": {
          "description": "The errors among them.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "high_ld": {
          "description": "`high_ld_ratio` findings.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "machinable_in_setups": {
          "description": "Whether every judged face is reached from at least one setup (no undercut). Only planes\nand cylinders are judged: see `unjudged_faces`.",
          "type": "boolean"
        },
        "narrow_gaps": {
          "description": "`narrow_gap` findings.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "no_matching_tools": {
          "description": "`no_matching_tool` findings.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "sharp_internal_corners": {
          "description": "`sharp_internal_corner` findings.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "small_radii": {
          "description": "`small_internal_radius` findings.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "thin_walls": {
          "description": "`thin_wall` findings.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "total_issues": {
          "description": "All findings.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "undercuts": {
          "description": "`undercut` findings.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "unjudged_faces": {
          "description": "The faces not judged for undercuts (the length of `unjudged_faces`).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "warnings": {
          "description": "The warnings among them.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "total_issues",
        "errors",
        "warnings",
        "sharp_internal_corners",
        "small_radii",
        "high_ld",
        "undercuts",
        "thin_walls",
        "narrow_gaps",
        "no_matching_tools",
        "machinable_in_setups",
        "unjudged_faces"
      ],
      "type": "object"
    },
    "ToolRationalization": {
      "description": "The cutters the radii ask for.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "orphan_radii": {
          "description": "The radii that alone force the smallest cutter. A radius is an orphan when the cutters\nthe radii ask for are two or more, the smallest is asked for by at most two rounds and by\nfewer rounds than each other cutter: its rounds are the ones to open up.",
          "items": {
            "$ref": "#/$defs/OrphanRadius"
          },
          "type": "array"
        },
        "required_tools_mm": {
          "description": "The distinct shop cutters the radii are matched to, smallest first.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        }
      },
      "required": [
        "required_tools_mm",
        "orphan_radii"
      ],
      "type": "object"
    },
    "UnjudgedFace": {
      "description": "A face the undercut test did not judge: only planes and cylinders are judged, so a face on\nany other surface is neither reached nor an undercut.",
      "properties": {
        "body": {
          "description": "The body's name.",
          "type": "string"
        },
        "face": {
          "description": "The face's index in the body.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "location": {
          "description": "A point on the face's boundary, near its middle (left out for a face with no boundary).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "surface": {
          "description": "The kind of its surface: `cone`, `sphere`, `torus`, `spline`, `revolution`, `blend` or\n`sweep` (`plane` or `cylinder` for one with no shell side or boundary to read).",
          "type": "string"
        }
      },
      "required": [
        "body",
        "face",
        "surface"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "`inspect.machinability`'s reply.",
  "properties": {
    "bodies_checked": {
      "description": "The bodies checked.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "internal_radii": {
      "description": "The inside radii by size, smallest first.",
      "items": {
        "$ref": "#/$defs/RadiusGroup"
      },
      "type": "array"
    },
    "issues": {
      "description": "The findings, bodies in order, each body's sharp corners, then its rounds, undercuts,\nthin walls and narrow gaps.",
      "items": {
        "$ref": "#/$defs/Issue"
      },
      "type": "array"
    },
    "machine": {
      "$ref": "#/$defs/Machine",
      "description": "The machine judged for."
    },
    "narrow_gaps_checked": {
      "description": "Whether the narrow-gap pass ran to the end (false: too many planar faces, none reported).",
      "type": "boolean"
    },
    "setups_used": {
      "description": "The setups used, as unit directions the cutter comes from.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": "array"
    },
    "shadows_checked": {
      "description": "Whether faces were tested for shadows by their setups. False for a body with too many\nfaces, or one with a face a ray cannot be tested against (a blend round, a torus, a\nspline): faces are then judged by orientation alone, and an extra setup clears no\ninside corner or radius.",
      "type": "boolean"
    },
    "summary": {
      "$ref": "#/$defs/Summary",
      "description": "The findings counted."
    },
    "thin_walls_checked": {
      "description": "Whether the thin-wall pass ran to the end (false: too many planar faces, none reported).",
      "type": "boolean"
    },
    "tool_rationalization": {
      "$ref": "#/$defs/ToolRationalization",
      "description": "The cutters the radii ask for."
    },
    "unjudged_faces": {
      "description": "The faces the undercut test did not judge, bodies in order: only planes and cylinders are\njudged, so a cone, sphere, torus or spline face is listed here and never reported as an\nundercut, whatever `summary.machinable_in_setups` says.",
      "items": {
        "$ref": "#/$defs/UnjudgedFace"
      },
      "type": "array"
    },
    "warnings": {
      "description": "Cautions about what the check could not see. With no body named, one line names the shown\nmesh and surface bodies it left out (the first ten, then a count). One line when\n`unjudged_faces` is not empty.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "machine",
    "setups_used",
    "bodies_checked",
    "shadows_checked",
    "thin_walls_checked",
    "narrow_gaps_checked",
    "issues",
    "internal_radii",
    "tool_rationalization",
    "unjudged_faces",
    "warnings",
    "summary"
  ],
  "title": "Machinability",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body?: name; bodies?: [names] (default: every visible solid body); machine?: 3axis | 3plus2 | 5axis (default 3axis; only chooses the default setups); setups?: [[dx,dy,dz]] directions the cutter comes from, 1…64 (default [[0,0,1]] for 3axis; the six cardinal directions ±X ±Y ±Z for 3plus2 and 5axis, which stage 1 uses to approximate a five-axis machine's reach); min_internal_radius_mm?: smallest inside radius, default 1.5 (only corners whose axis runs along a setup count; a sharp inside corner is radius 0); max_ld_ratio?: largest depth / (2 × radius), default 5; min_wall_mm?: thinnest wall, default 1.5 (only opposite parallel planar faces are judged); tool_diameters_mm?: [mm] the shop's cutters, each inside radius R takes the largest of at most 2 R → machine, setups_used, bodies_checked, issues: [{kind: sharp_internal_corner | small_internal_radius | high_ld_ratio | undercut | thin_wall | narrow_gap | no_matching_tool, severity: error | warning, body, face?, faces?, edge?, location: [x,y,z], measured_mm?, ratio?, limit?, setup_index?, message}], internal_radii: [{radius_mm, count, max_depth_mm, max_ld_ratio, min_tool_diameter_mm (2 × radius), matched_tool_mm?, faces: [{body, face}]}], tool_rationalization: {required_tools_mm, orphan_radii: [{radius_mm, count, forced_tool_mm, next_larger_tool_mm, suggested_radius_mm, faces}]} (the smallest cutter, asked for by at most two rounds and fewer than each other cutter), summary: {total_issues, errors, warnings, sharp_internal_corners, small_radii, high_ld, undercuts, thin_walls, narrow_gaps, no_matching_tools, machinable_in_setups (no undercut among the judged faces), unjudged_faces}, shadows_checked, thin_walls_checked, narrow_gaps_checked. An inside corner or radius is reported only when no other setup is proven to reach it: clearing by an extra setup needs the shadow test (shadows_checked true; it is false when a face is a blend round, torus or spline, or the body has very many faces, and then every inside corner along a setup is reported). Only planes and cylinders are judged for undercuts: a face is an undercut when no setup reaches it (facing the cutter, and not shaded). Faces on any other surface (cone, sphere, torus, spline, revolution, blend, sweep) are never judged: they are listed in unjudged_faces: [{body, face, surface, location?}] (summary.unjudged_faces counts them) with a line in warnings, and machinable_in_setups says nothing about them. Rounds kept as blend definitions (curved-edge rounds) are not seen
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "inspect.machinability",
  "label": "Check Machinability",
  "panel": "",
  "params": "body?: name; bodies?: [names] (default: every visible solid body); machine?: 3axis | 3plus2 | 5axis (default 3axis; only chooses the default setups); setups?: [[dx,dy,dz]] directions the cutter comes from, 1…64 (default [[0,0,1]] for 3axis; the six cardinal directions ±X ±Y ±Z for 3plus2 and 5axis, which stage 1 uses to approximate a five-axis machine's reach); min_internal_radius_mm?: smallest inside radius, default 1.5 (only corners whose axis runs along a setup count; a sharp inside corner is radius 0); max_ld_ratio?: largest depth / (2 × radius), default 5; min_wall_mm?: thinnest wall, default 1.5 (only opposite parallel planar faces are judged); tool_diameters_mm?: [mm] the shop's cutters, each inside radius R takes the largest of at most 2 R → machine, setups_used, bodies_checked, issues: [{kind: sharp_internal_corner | small_internal_radius | high_ld_ratio | undercut | thin_wall | narrow_gap | no_matching_tool, severity: error | warning, body, face?, faces?, edge?, location: [x,y,z], measured_mm?, ratio?, limit?, setup_index?, message}], internal_radii: [{radius_mm, count, max_depth_mm, max_ld_ratio, min_tool_diameter_mm (2 × radius), matched_tool_mm?, faces: [{body, face}]}], tool_rationalization: {required_tools_mm, orphan_radii: [{radius_mm, count, forced_tool_mm, next_larger_tool_mm, suggested_radius_mm, faces}]} (the smallest cutter, asked for by at most two rounds and fewer than each other cutter), summary: {total_issues, errors, warnings, sharp_internal_corners, small_radii, high_ld, undercuts, thin_walls, narrow_gaps, no_matching_tools, machinable_in_setups (no undercut among the judged faces), unjudged_faces}, shadows_checked, thin_walls_checked, narrow_gaps_checked. An inside corner or radius is reported only when no other setup is proven to reach it: clearing by an extra setup needs the shadow test (shadows_checked true; it is false when a face is a blend round, torus or spline, or the body has very many faces, and then every inside corner along a setup is reported). Only planes and cylinders are judged for undercuts: a face is an undercut when no setup reaches it (facing the cutter, and not shaded). Faces on any other surface (cone, sphere, torus, spline, revolution, blend, sweep) are never judged: they are listed in unjudged_faces: [{body, face, surface, location?}] (summary.unjudged_faces counts them) with a line in warnings, and machinable_in_setups says nothing about them. Rounds kept as blend definitions (curved-edge rounds) are not seen",
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | output: modified |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | output: modified |
| 0.54.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
