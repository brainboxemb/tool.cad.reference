{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.compare",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.compare.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.compare.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.compare.json)

## Input JSON Schema

Compare two bodies laid over each other, in world placement: measure both, sample each surface's distance to the other, and find, measure and (with \`color\`) colour the places where only one of them has material. It works from the two surfaces, without a boolean of the bodies, so near-identical bodies compare too.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string \| null ` | No | The first body, by name. Give both \`a\` and \`b\`, or neither: then the two selected bodies, or the design's only two. | default: ` null ` |
| ` b ` | ` string \| null ` | No | The second body, by name. | default: ` null ` |
| ` color ` | ` boolean ` \| ` object ` \| ` null ` | No |  |  |
| ` max_points ` | ` number \| null ` | No | About the most samples per body: 10 000 to 50 million (default 2 million, 8 million for a mesh body). On a B-rep it counts the samples that stand for an area; those of the faces' edges come on top. | default: ` null `; minimum: ` 10000.0 `; maximum: ` 50000000.0 ` |
| ` max_regions ` | ` number \| null ` | No | The most regions measured: 1 to 1000 (default 50); more are counted in \`unlisted\_regions\`. | default: ` null `; minimum: ` 1.0 `; maximum: ` 1000.0 ` |
| ` measure_regions ` | ` boolean \| null ` | No | Measure each region's volume, centre and box exactly, on the cuts a − b and b − a (default true). false skips the cuts: the regions and deviations, found from the surfaces, are given and the regions' volumes are not measured. Each cut is stopped after 30 s or at its work budget, for bodies whose surfaces lie almost on each other. | default: ` null ` |
| ` spacing ` | ` number \| null ` | No | The largest piece of a face sampled as one point, in mm: 0.01 to 1000 (default 0.5), coarser for a body that would need more than \`max\_points\` samples. | default: ` null `; minimum: ` 0.01 `; maximum: ` 1000.0 ` |
| ` tolerance ` | ` number \| null ` | No | Surfaces closer than this agree, in mm: 0.001 to 10 (default 0.01). | default: ` null `; minimum: ` 0.001 `; maximum: ` 10.0 ` |


### Structure: ` color `

- ` anyOf 1 ` — ` boolean ` \| ` object `: Colour the faces that hold a region: true for red where only \`a\` has material and green where only \`b\` has, or \{only\_in\_a?, only\_in\_b?\} to choose either colour ("#rrggbb" or \[r, g, b\], 0 to 255). false colours nothing.
    - ` anyOf 1 ` — ` boolean `
    - ` anyOf 2 ` — ` object `
        - ` only_in_a ` — ` string ` \| ` array ` of (` number `) \| ` null `
            - ` anyOf 1 ` — ` string `: "#rrggbb": six hex digits, the # optional. pattern: ` "^\\s*#?[0-9a-fA-F]{6}\\s*$" `
            - ` anyOf 2 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 3 ` — ` null `
        - ` only_in_b ` — ` string ` \| ` array ` of (` number `) \| ` null `
            - ` anyOf 1 ` — ` string `: "#rrggbb": six hex digits, the # optional. pattern: ` "^\\s*#?[0-9a-fA-F]{6}\\s*$" `
            - ` anyOf 2 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 3 ` — ` null `
- ` anyOf 2 ` — ` null `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Compare two bodies laid over each other, in world placement: measure both, sample each\nsurface's distance to the other, and find, measure and (with `color`) colour the places where\nonly one of them has material. It works from the two surfaces, without a boolean of the\nbodies, so near-identical bodies compare too.",
  "properties": {
    "a": {
      "default": null,
      "description": "The first body, by name. Give both `a` and `b`, or neither: then the two selected bodies,\nor the design's only two.",
      "type": [
        "string",
        "null"
      ]
    },
    "b": {
      "default": null,
      "description": "The second body, by name.",
      "type": [
        "string",
        "null"
      ]
    },
    "color": {
      "anyOf": [
        {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "additionalProperties": false,
              "properties": {
                "only_in_a": {
                  "anyOf": [
                    {
                      "description": "\"#rrggbb\": six hex digits, the # optional.",
                      "pattern": "^\\s*#?[0-9a-fA-F]{6}\\s*$",
                      "type": "string"
                    },
                    {
                      "items": {
                        "maximum": 255,
                        "minimum": 0,
                        "type": "number"
                      },
                      "maxItems": 3,
                      "minItems": 3,
                      "type": "array"
                    },
                    {
                      "type": "null"
                    }
                  ]
                },
                "only_in_b": {
                  "anyOf": [
                    {
                      "description": "\"#rrggbb\": six hex digits, the # optional.",
                      "pattern": "^\\s*#?[0-9a-fA-F]{6}\\s*$",
                      "type": "string"
                    },
                    {
                      "items": {
                        "maximum": 255,
                        "minimum": 0,
                        "type": "number"
                      },
                      "maxItems": 3,
                      "minItems": 3,
                      "type": "array"
                    },
                    {
                      "type": "null"
                    }
                  ]
                }
              },
              "type": "object"
            }
          ],
          "description": "Colour the faces that hold a region: true for red where only `a` has material and green where only `b` has, or {only_in_a?, only_in_b?} to choose either colour (\"#rrggbb\" or [r, g, b], 0 to 255). false colours nothing."
        },
        {
          "type": "null"
        }
      ]
    },
    "max_points": {
      "default": null,
      "description": "About the most samples per body: 10 000 to 50 million (default 2 million, 8 million for a\nmesh body). On a B-rep it counts the samples that stand for an area; those of the faces'\nedges come on top.",
      "maximum": 50000000.0,
      "minimum": 10000.0,
      "type": [
        "number",
        "null"
      ]
    },
    "max_regions": {
      "default": null,
      "description": "The most regions measured: 1 to 1000 (default 50); more are counted in `unlisted_regions`.",
      "maximum": 1000.0,
      "minimum": 1.0,
      "type": [
        "number",
        "null"
      ]
    },
    "measure_regions": {
      "default": null,
      "description": "Measure each region's volume, centre and box exactly, on the cuts a − b and b − a (default\ntrue). false skips the cuts: the regions and deviations, found from the surfaces, are given\nand the regions' volumes are not measured. Each cut is stopped after 30 s or at its work\nbudget, for bodies whose surfaces lie almost on each other.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "spacing": {
      "default": null,
      "description": "The largest piece of a face sampled as one point, in mm: 0.01 to 1000 (default 0.5),\ncoarser for a body that would need more than `max_points` samples.",
      "maximum": 1000.0,
      "minimum": 0.01,
      "type": [
        "number",
        "null"
      ]
    },
    "tolerance": {
      "default": null,
      "description": "Surfaces closer than this agree, in mm: 0.001 to 10 (default 0.01).",
      "maximum": 10.0,
      "minimum": 0.001,
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "CompareParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.compare\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` object ` | Yes | \`a\`'s measures, as \`inspect.measure\` gives a body's. |  |
| ` b ` | ` object ` | Yes | \`b\`'s measures, as \`inspect.measure\` gives a body's. |  |
| ` deviation ` | [` Deviations `](#output-json-schema-type-deviations) | Yes | How far each surface is from the other. |  |
| ` difference ` | [` Difference `](#output-json-schema-type-difference) | Yes | \`b\` less \`a\`. |  |
| ` identical ` | ` boolean ` | Yes | Whether no region differs by more than the tolerance. |  |
| ` only_in_a ` | [` SideTotal `](#output-json-schema-type-sidetotal) | Yes | The regions with material only in \`a\`, and their volume together. |  |
| ` only_in_b ` | [` SideTotal `](#output-json-schema-type-sidetotal) | Yes | The regions with material only in \`b\`, and their volume together. |  |
| ` regions ` | ` array ` of ([` Region `](#output-json-schema-type-region)) | Yes | The regions where only one body has material, largest first. |  |
| ` sampling ` | [` Sampling `](#output-json-schema-type-sampling) | Yes | How the surfaces were sampled. |  |
| ` tolerance_mm ` | ` number ` | Yes | The tolerance used (mm). | format: ` "double" ` |
| ` unlisted_regions ` | ` integer ` | Yes | Regions beyond \`max\_regions\`, counted but not measured. | minimum: ` 0 `; format: ` "uint" ` |
| ` verdict ` | ` string ` | Yes | The comparison in a sentence. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What makes the comparison less certain: a body with faces that couldn't be read (the comparison reads its surface without them), points that couldn't be measured or whose side the kernel couldn't tell, a cut that couldn't be made or was stopped (after 30 s or at its work budget), a body that encloses no volume. |  |
| ` colored_faces ` | ` integer \| null ` | No | With \`color\`: how many faces were coloured. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` regions `

- ` Array item ` — [` Region `](#output-json-schema-type-region)

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Bounds

` object `

A box, by its corners.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CompareSide

` string `

Which body alone has a region's material. enum: ` ["only_in_a", "only_in_b"] `


#### Output JSON Schema type Deviation

` object `

One surface's distance to the other, over its samples.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_beyond_mm2 ` | ` number ` | Yes | The area further than the tolerance (mm²). | format: ` "double" ` |
| ` area_mm2 ` | ` number ` | Yes | The area sampled (mm²): the sum of what the samples stand for, an estimate of the surface's area (\`area\_mm2\` of \`a\` and \`b\` is the measured one). | format: ` "double" ` |
| ` at ` | ` array ` of (` number `) | Yes | Where the largest is. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` max_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` mean_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` points ` | ` integer ` | Yes | How many samples. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Deviations

` object `

How far each surface is from the other.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a_to_b ` | [` Deviation `](#output-json-schema-type-deviation) | Yes | From \`a\`'s surface to \`b\`'s. |  |
| ` b_to_a ` | [` Deviation `](#output-json-schema-type-deviation) | Yes | From \`b\`'s surface to \`a\`'s. |  |
| ` max_mm ` | ` number ` | Yes | The larger of the two maxima (mm). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Difference

` object `

\`b\` less \`a\`; \`null\` where either has no such measure.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` bbox_max ` | ` array \| null ` | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` bbox_min ` | ` array \| null ` | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` center_of_mass ` | ` array \| null ` | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` center_of_mass_distance_mm ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` volume_mm3 ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` volume_percent ` | ` number \| null ` | Yes | The volume difference as a share of \`a\`'s (%). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MeasuredBy

` "boolean" ` \| ` "sampled" ` \| ` "not measured" `

How a region was measured.

- ` oneOf 1 ` — ` "boolean" `: Exactly, on the pieces of the cut that lie there.
- ` oneOf 2 ` — ` "sampled" `: Estimated from line sampling through the region's box (when the exact cut failed, ran past its work budget, or timed out).
- ` oneOf 3 ` — ` "not measured" `: Not at all: see \`not\_measured\`.

#### Output JSON Schema type Region

` object `

A region where only one body has material.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_a_mm2 ` | ` number ` | Yes |  | format: ` "double" ` |
| ` area_b_mm2 ` | ` number ` | Yes |  | format: ` "double" ` |
| ` area_mm2 ` | ` number ` | Yes | Its surface on both bodies (mm²), estimated from the samples in it. | format: ` "double" ` |
| ` at ` | ` array ` of (` number `) | Yes | Where that is. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` bbox ` | [` Bounds `](#output-json-schema-type-bounds) | Yes | The measured pieces' box, or the box the region was found in when it isn't measured. |  |
| ` center ` | ` array \| null ` | Yes | Its centre of volume, measured or sampled with the volume; \`null\` when it isn't measured. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` faces_a ` | ` array ` of (` integer `) | Yes | The faces of \`a\` it lies on, by index, as \`model.faces\` lists them. |  |
| ` faces_b ` | ` array ` of (` integer `) | Yes | The faces of \`b\` it lies on. |  |
| ` index ` | ` integer ` | Yes | Its number, from 1, largest first. | minimum: ` 0 `; format: ` "uint" ` |
| ` material_of ` | ` string ` | Yes | The body that has the material. |  |
| ` max_deviation_mm ` | ` number ` | Yes | How far the surfaces are apart there at most (mm). | format: ` "double" ` |
| ` measured_by ` | [` MeasuredBy `](#output-json-schema-type-measuredby) | Yes | \`boolean\` when measured on the cut, \`sampled\` when estimated along lines through the region after a cut failure/limit, else \`not measured\`. |  |
| ` not_measured ` | ` string \| null ` | Yes | Why it isn't measured (the cut was cancelled or wasn't asked for; a body encloses no volume; no piece fell here; or sampling found no volume after a cut failure); \`null\` when it is. |  |
| ` resolution ` | [` Resolution `](#output-json-schema-type-resolution) | Yes | The lines through it its volume was sampled along (none, \`lines: 0\`, where the exact cut measured it on two B-reps). |  |
| ` side ` | [` CompareSide `](#output-json-schema-type-compareside) | Yes |  |  |
| ` volume_mm3 ` | ` number \| null ` | Yes | Its volume (mm³), measured exactly on the pieces of the cut on its side (a − b or b − a) that lie there, or estimated by sampling (\`measured\_by: "sampled"\`) if that cut failed, ran past its work budget, or timed out; \`null\` when it isn't measured. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Resolution

` object `

The lines through a region its volume was sampled along.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` along ` | ` string ` | Yes | The axis they run along: \`X\`, \`Y\` or \`Z\`. |  |
| ` line_spacing_mm ` | ` array ` of (` number `) | Yes | Their spacing across the other two axes (mm). | minItems: ` 2 `; maxItems: ` 2 ` |
| ` lines ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` skipped_lines ` | ` integer ` | Yes | Lines that crossed a gap in a surface, or that a body's faces could not be crossed along, and were left out. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Sampling

` object `

How the surfaces were sampled.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` points_a ` | ` integer ` | Yes | How many points of each surface were read: of a B-rep's exact faces, or of a mesh body's own triangles. | minimum: ` 0 `; format: ` "uint" ` |
| ` points_b ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` spacing_mm ` | ` number ` | Yes | The sample spacing used (mm). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SideTotal

` object `

The regions on one side, and their volume together.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` regions ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` volume_mm3 ` | ` number \| null ` | Yes | Their volume together (mm³); \`null\` when one of them isn't measured. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Bounds": {
      "description": "A box, by its corners.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "min": {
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
        "min",
        "max"
      ],
      "type": "object"
    },
    "CompareSide": {
      "description": "Which body alone has a region's material.",
      "enum": [
        "only_in_a",
        "only_in_b"
      ],
      "type": "string"
    },
    "Deviation": {
      "description": "One surface's distance to the other, over its samples.",
      "properties": {
        "area_beyond_mm2": {
          "description": "The area further than the tolerance (mm²).",
          "format": "double",
          "type": "number"
        },
        "area_mm2": {
          "description": "The area sampled (mm²): the sum of what the samples stand for, an estimate of the surface's\narea (`area_mm2` of `a` and `b` is the measured one).",
          "format": "double",
          "type": "number"
        },
        "at": {
          "description": "Where the largest is.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max_mm": {
          "format": "double",
          "type": "number"
        },
        "mean_mm": {
          "format": "double",
          "type": "number"
        },
        "points": {
          "description": "How many samples.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "max_mm",
        "mean_mm",
        "at",
        "area_beyond_mm2",
        "area_mm2",
        "points"
      ],
      "type": "object"
    },
    "Deviations": {
      "description": "How far each surface is from the other.",
      "properties": {
        "a_to_b": {
          "$ref": "#/$defs/Deviation",
          "description": "From `a`'s surface to `b`'s."
        },
        "b_to_a": {
          "$ref": "#/$defs/Deviation",
          "description": "From `b`'s surface to `a`'s."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max_mm": {
          "description": "The larger of the two maxima (mm).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "a_to_b",
        "b_to_a",
        "max_mm"
      ],
      "type": "object"
    },
    "Difference": {
      "description": "`b` less `a`; `null` where either has no such measure.",
      "properties": {
        "area_mm2": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "bbox_max": {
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
        "bbox_min": {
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
        "center_of_mass": {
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
        "center_of_mass_distance_mm": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "volume_mm3": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "volume_percent": {
          "description": "The volume difference as a share of `a`'s (%).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "volume_mm3",
        "volume_percent",
        "area_mm2",
        "center_of_mass",
        "center_of_mass_distance_mm",
        "bbox_min",
        "bbox_max"
      ],
      "type": "object"
    },
    "MeasuredBy": {
      "description": "How a region was measured.",
      "oneOf": [
        {
          "const": "boolean",
          "description": "Exactly, on the pieces of the cut that lie there.",
          "type": "string"
        },
        {
          "const": "sampled",
          "description": "Estimated from line sampling through the region's box (when the exact cut failed, ran past\nits work budget, or timed out).",
          "type": "string"
        },
        {
          "const": "not measured",
          "description": "Not at all: see `not_measured`.",
          "type": "string"
        }
      ]
    },
    "Region": {
      "description": "A region where only one body has material.",
      "properties": {
        "area_a_mm2": {
          "format": "double",
          "type": "number"
        },
        "area_b_mm2": {
          "format": "double",
          "type": "number"
        },
        "area_mm2": {
          "description": "Its surface on both bodies (mm²), estimated from the samples in it.",
          "format": "double",
          "type": "number"
        },
        "at": {
          "description": "Where that is.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "bbox": {
          "$ref": "#/$defs/Bounds",
          "description": "The measured pieces' box, or the box the region was found in when it isn't measured."
        },
        "center": {
          "description": "Its centre of volume, measured or sampled with the volume; `null` when it isn't measured.",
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
        "faces_a": {
          "description": "The faces of `a` it lies on, by index, as `model.faces` lists them.",
          "items": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "faces_b": {
          "description": "The faces of `b` it lies on.",
          "items": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "Its number, from 1, largest first.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "material_of": {
          "description": "The body that has the material.",
          "type": "string"
        },
        "max_deviation_mm": {
          "description": "How far the surfaces are apart there at most (mm).",
          "format": "double",
          "type": "number"
        },
        "measured_by": {
          "$ref": "#/$defs/MeasuredBy",
          "description": "`boolean` when measured on the cut, `sampled` when estimated along lines through the\nregion after a cut failure/limit, else `not measured`."
        },
        "not_measured": {
          "description": "Why it isn't measured (the cut was cancelled or wasn't asked for; a body encloses no volume;\nno piece fell here; or sampling found no volume after a cut failure); `null` when it is.",
          "type": [
            "string",
            "null"
          ]
        },
        "resolution": {
          "$ref": "#/$defs/Resolution",
          "description": "The lines through it its volume was sampled along (none, `lines: 0`, where the exact cut\nmeasured it on two B-reps)."
        },
        "side": {
          "$ref": "#/$defs/CompareSide"
        },
        "volume_mm3": {
          "description": "Its volume (mm³), measured exactly on the pieces of the cut on its side (a − b or b − a)\nthat lie there, or estimated by sampling (`measured_by: \"sampled\"`) if that cut failed,\nran past its work budget, or timed out; `null` when it isn't measured.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "index",
        "side",
        "material_of",
        "volume_mm3",
        "measured_by",
        "not_measured",
        "area_mm2",
        "area_a_mm2",
        "area_b_mm2",
        "max_deviation_mm",
        "at",
        "center",
        "bbox",
        "faces_a",
        "faces_b",
        "resolution"
      ],
      "type": "object"
    },
    "Resolution": {
      "description": "The lines through a region its volume was sampled along.",
      "properties": {
        "along": {
          "description": "The axis they run along: `X`, `Y` or `Z`.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "line_spacing_mm": {
          "description": "Their spacing across the other two axes (mm).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "lines": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "skipped_lines": {
          "description": "Lines that crossed a gap in a surface, or that a body's faces could not be crossed along,\nand were left out.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "along",
        "line_spacing_mm",
        "lines",
        "skipped_lines"
      ],
      "type": "object"
    },
    "Sampling": {
      "description": "How the surfaces were sampled.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "points_a": {
          "description": "How many points of each surface were read: of a B-rep's exact faces, or of a mesh body's\nown triangles.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "points_b": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "spacing_mm": {
          "description": "The sample spacing used (mm).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "spacing_mm",
        "points_a",
        "points_b"
      ],
      "type": "object"
    },
    "SideTotal": {
      "description": "The regions on one side, and their volume together.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "regions": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "volume_mm3": {
          "description": "Their volume together (mm³); `null` when one of them isn't measured.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "regions",
        "volume_mm3"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.compare` returns.",
  "properties": {
    "a": {
      "additionalProperties": true,
      "description": "`a`'s measures, as `inspect.measure` gives a body's.",
      "type": "object"
    },
    "b": {
      "additionalProperties": true,
      "description": "`b`'s measures, as `inspect.measure` gives a body's.",
      "type": "object"
    },
    "colored_faces": {
      "description": "With `color`: how many faces were coloured.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "deviation": {
      "$ref": "#/$defs/Deviations",
      "description": "How far each surface is from the other."
    },
    "difference": {
      "$ref": "#/$defs/Difference",
      "description": "`b` less `a`."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "identical": {
      "description": "Whether no region differs by more than the tolerance.",
      "type": "boolean"
    },
    "only_in_a": {
      "$ref": "#/$defs/SideTotal",
      "description": "The regions with material only in `a`, and their volume together."
    },
    "only_in_b": {
      "$ref": "#/$defs/SideTotal",
      "description": "The regions with material only in `b`, and their volume together."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "regions": {
      "description": "The regions where only one body has material, largest first.",
      "items": {
        "$ref": "#/$defs/Region"
      },
      "type": "array"
    },
    "sampling": {
      "$ref": "#/$defs/Sampling",
      "description": "How the surfaces were sampled."
    },
    "tolerance_mm": {
      "description": "The tolerance used (mm).",
      "format": "double",
      "type": "number"
    },
    "unlisted_regions": {
      "description": "Regions beyond `max_regions`, counted but not measured.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "verdict": {
      "description": "The comparison in a sentence.",
      "type": "string"
    },
    "warnings": {
      "description": "What makes the comparison less certain: a body with faces that couldn't be read (the\ncomparison reads its surface without them), points that couldn't be measured or whose side the\nkernel couldn't tell, a cut that couldn't be made or was stopped (after 30 s or at its work\nbudget), a body that encloses no volume.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "a",
    "b",
    "difference",
    "tolerance_mm",
    "deviation",
    "identical",
    "verdict",
    "regions",
    "only_in_a",
    "only_in_b",
    "unlisted_regions",
    "warnings",
    "sampling"
  ],
  "title": "Comparison",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
a, b: body names (default: the two selected bodies, or the design's only two), in world placement; tolerance?: mm (0.001 to 10, default 0.01): surfaces closer than this agree; spacing?: mm (0.01 to 1000, default 0.5): the largest piece of a face sampled as one point, coarser for a body that would need more than max_points? (10 000 to 50 million, default 2 million, 8 million for a mesh body) samples; max_regions? (1 to 1000, default 50): the most regions listed and measured, chosen by the volume their surfaces suggest; the rest are counted in unlisted_regions; color?: true | {only_in_a?, only_in_b?: "#rrggbb"} (colours the faces that hold a region, red where only a has material and green where only b has: the faces mostly beyond the tolerance, else the one with the largest share; an undo step); measure_regions?: (default true) false skips the exact cuts a − b and b − a, so the regions' volumes and centres are not measured, for bodies whose cuts would be long (each cut is stopped after 30 s or at its work budget) → a, b: volume_mm3, area_mm2, center_of_mass, bbox; difference: b − a; tolerance_mm: the tolerance used; deviation: a_to_b, b_to_a (max_mm, mean_mm, at, area_beyond_mm2, area_mm2 sampled, points: how many samples), max_mm: the larger maximum; regions, largest first: index (from 1), side (only_in_a | only_in_b), material_of (the body that has the material), volume_mm3, center and bbox (measured_by: "boolean": exact, the pieces of a − b or b − a there, measured as inspect.measure does; "sampled": estimated along lines through the region, from where they cross the two surfaces, when the cut failed, timed out, or hit its work budget; "not measured": the cut was cancelled, was not asked for, a body encloses no volume, or no volume could be measured, so volume_mm3 and center are null and not_measured says why), area_mm2 (area_a_mm2 on a plus area_b_mm2 on b), max_deviation_mm, at, faces_a, faces_b (face indices, as model.faces lists them), resolution (along, line_spacing_mm, lines, skipped_lines: the lines the volume was sampled along; no lines where the cut measured it); only_in_a, only_in_b: regions (how many listed regions are on that side) and volume_mm3 (their volume together, null when one of them is not measured); unlisted_regions: the regions past max_regions, counted but not measured; identical: true only with no region listed or unlisted, no deviating point left out of them, and no face that could not be read nor point that could not be measured; verdict, which adds "(and N more, not measured)" for unlisted regions; warnings (faces that could not be read, points that could not be measured or placed in a region, a body that encloses no volume, a cut that could not be made or was stopped); sampling: spacing_mm, points_a, points_b (how many points of each surface were read); colored_faces, with color: how many faces were coloured. The regions are found from the two surfaces, so near-identical bodies compare too
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "compare",
  "id": "inspect.compare",
  "label": "Compare Bodies",
  "panel": "",
  "params": "a, b: body names (default: the two selected bodies, or the design's only two), in world placement; tolerance?: mm (0.001 to 10, default 0.01): surfaces closer than this agree; spacing?: mm (0.01 to 1000, default 0.5): the largest piece of a face sampled as one point, coarser for a body that would need more than max_points? (10 000 to 50 million, default 2 million, 8 million for a mesh body) samples; max_regions? (1 to 1000, default 50): the most regions listed and measured, chosen by the volume their surfaces suggest; the rest are counted in unlisted_regions; color?: true | {only_in_a?, only_in_b?: \"#rrggbb\"} (colours the faces that hold a region, red where only a has material and green where only b has: the faces mostly beyond the tolerance, else the one with the largest share; an undo step); measure_regions?: (default true) false skips the exact cuts a − b and b − a, so the regions' volumes and centres are not measured, for bodies whose cuts would be long (each cut is stopped after 30 s or at its work budget) → a, b: volume_mm3, area_mm2, center_of_mass, bbox; difference: b − a; tolerance_mm: the tolerance used; deviation: a_to_b, b_to_a (max_mm, mean_mm, at, area_beyond_mm2, area_mm2 sampled, points: how many samples), max_mm: the larger maximum; regions, largest first: index (from 1), side (only_in_a | only_in_b), material_of (the body that has the material), volume_mm3, center and bbox (measured_by: \"boolean\": exact, the pieces of a − b or b − a there, measured as inspect.measure does; \"sampled\": estimated along lines through the region, from where they cross the two surfaces, when the cut failed, timed out, or hit its work budget; \"not measured\": the cut was cancelled, was not asked for, a body encloses no volume, or no volume could be measured, so volume_mm3 and center are null and not_measured says why), area_mm2 (area_a_mm2 on a plus area_b_mm2 on b), max_deviation_mm, at, faces_a, faces_b (face indices, as model.faces lists them), resolution (along, line_spacing_mm, lines, skipped_lines: the lines the volume was sampled along; no lines where the cut measured it); only_in_a, only_in_b: regions (how many listed regions are on that side) and volume_mm3 (their volume together, null when one of them is not measured); unlisted_regions: the regions past max_regions, counted but not measured; identical: true only with no region listed or unlisted, no deviating point left out of them, and no face that could not be read nor point that could not be measured; verdict, which adds \"(and N more, not measured)\" for unlisted regions; warnings (faces that could not be read, points that could not be measured or placed in a region, a body that encloses no volume, a cut that could not be made or was stopped); sampling: spacing_mm, points_a, points_b (how many points of each surface were read); colored_faces, with color: how many faces were coloured. The regions are found from the two surfaces, so near-identical bodies compare too",
  "ribbon": [
    {
      "group": "Check",
      "in_menu": true,
      "label": "Compare Bodies",
      "tab": "Inspect"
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
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | input: modified, output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
