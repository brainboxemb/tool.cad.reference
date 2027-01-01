{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.measure",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.measure.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.measure.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.measure.json)

## Input JSON Schema

How \`inspect.measure\` selects: bodies, or picked items (one or two, or three or more round ones for their spacing). With \`items\`, \`bodies\` and \`names\_only\` are not read, so the check leaves them alone.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` string ` \| ` array ` of (` string `) \| ` null ` | No | The bodies to measure, by name. Default: all. Not read with \`items\`. |  |
| ` body ` | ` string \| null ` | No | One body to measure, by name, instead of \`bodies\` (both together are refused). Not read with \`items\`. |  |
| ` count_only ` | ` boolean \| null ` | No | Return only \`body\_count\` (matching \`bodies\` and \`within\`/\`mode\`), without listing or measuring bodies. Default: false. Refused with \`items\`. | default: ` null ` |
| ` items ` | ` array ` of (` object `) | No | One or two selections to measure, instead of bodies: a face or edge \`\{type, body, point\}\`, \`\{type, body, index\}\` (as \`model.faces\` and \`model.edges\` list it) or both, or a body, vertex, sketch curve or profile as \`Sel\` has it. Or 3 to 64 round edges or cylinder faces with parallel axes (a row of holes, a bolt circle), for their \`spacing\`. Or 2 to 64 edges of one body that make one closed flat loop, in any order, for the area inside (\`enclosed\`). | minItems: ` 1 `; maxItems: ` 64 ` |
| ` limit ` | ` integer \| null ` | No | At most this many bodies in the reply; adds \`offset\` and \`truncated\`, while \`body\_count\` keeps the total matching count and \`total\` sums the returned page. Default: all. Refused with \`items\`, not read with \`count\_only\`. | default: ` null `; minimum: ` 1 `; format: ` "uint" ` |
| ` mode ` | [` MeasureRegionMode `](#input-json-schema-type-measureregionmode) | No | Intersects (default) includes touching boxes; inside requires full containment. |  |
| ` names_only ` | ` boolean \| null ` | No | Give each body's name and its definition's and measure nothing. Default: false. Not read with \`items\`. | default: ` null ` |
| ` offset ` | ` integer \| null ` | No | Skip this many matching bodies first (default 0); adds \`offset\` and \`truncated\`. Refused with \`items\`, not read with \`count\_only\`. | default: ` null `; minimum: ` 0 `; format: ` "uint" ` |
| ` summary ` | ` boolean \| null ` | No | Keep only the stage-check fields per body (\`name\`, \`volume\_mm3\`, \`bbox\`, \`faces\`, \`closed\`, or \`name\` and \`error\`) and \`total\` (\`volume\_mm3\`, \`bbox\`). Default: false. Ignored with \`items\`, \`count\_only\` or \`names\_only\`. | default: ` null ` |
| ` within ` | [` MeasureRegion `](#input-json-schema-type-measureregion) | No | Limit the bodies to a world-coordinate box (mm), inclusive of its boundary. |  |


### Structure: ` bodies `

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `
- ` anyOf 3 ` — ` null `

### Structure: ` items `

- ` Array item ` — ` object `

### Referenced types

#### Input JSON Schema type MeasureRegion

` object `

The world-coordinate box used to filter measured bodies.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | [` Point3 `](#input-json-schema-type-point3) | Yes |  |  |
| ` min ` | [` Point3 `](#input-json-schema-type-point3) | Yes |  |  |


#### Input JSON Schema type MeasureRegionMode

` string `

How a body's bounding box must meet the query region. enum: ` ["intersects", "inside"] `


#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "MeasureRegion": {
      "additionalProperties": false,
      "description": "The world-coordinate box used to filter measured bodies.",
      "properties": {
        "max": {
          "$ref": "#/$defs/Point3"
        },
        "min": {
          "$ref": "#/$defs/Point3"
        }
      },
      "required": [
        "min",
        "max"
      ],
      "type": "object"
    },
    "MeasureRegionMode": {
      "description": "How a body's bounding box must meet the query region.",
      "enum": [
        "intersects",
        "inside"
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "How `inspect.measure` selects: bodies, or picked items (one or two, or three or more round\nones for their spacing). With `items`, `bodies` and\n`names_only` are not read, so the check leaves them alone.",
  "properties": {
    "bodies": {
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
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies to measure, by name. Default: all. Not read with `items`."
    },
    "body": {
      "description": "One body to measure, by name, instead of `bodies` (both together are refused). Not read\nwith `items`.",
      "type": [
        "string",
        "null"
      ]
    },
    "count_only": {
      "default": null,
      "description": "Return only `body_count` (matching `bodies` and `within`/`mode`), without listing or\nmeasuring bodies. Default: false. Refused with `items`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "items": {
      "description": "One or two selections to measure, instead of bodies: a face or edge `{type, body, point}`,\n`{type, body, index}` (as `model.faces` and `model.edges` list it) or both, or a body,\nvertex, sketch curve or profile as `Sel` has it. Or 3 to 64 round edges or cylinder faces\nwith parallel axes (a row of holes, a bolt circle), for their `spacing`. Or 2 to 64 edges of\none body that make one closed flat loop, in any order, for the area inside (`enclosed`).",
      "items": {
        "type": "object"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    },
    "limit": {
      "default": null,
      "description": "At most this many bodies in the reply; adds `offset` and `truncated`, while `body_count`\nkeeps the total matching count and `total` sums the returned page. Default: all. Refused\nwith `items`, not read with `count_only`.",
      "format": "uint",
      "minimum": 1,
      "type": [
        "integer",
        "null"
      ]
    },
    "mode": {
      "$ref": "#/$defs/MeasureRegionMode",
      "description": "Intersects (default) includes touching boxes; inside requires full containment."
    },
    "names_only": {
      "default": null,
      "description": "Give each body's name and its definition's and measure nothing. Default: false. Not read\nwith `items`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "offset": {
      "default": null,
      "description": "Skip this many matching bodies first (default 0); adds `offset` and `truncated`. Refused\nwith `items`, not read with `count_only`.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "summary": {
      "default": null,
      "description": "Keep only the stage-check fields per body (`name`, `volume_mm3`, `bbox`, `faces`, `closed`,\nor `name` and `error`) and `total` (`volume_mm3`, `bbox`). Default: false. Ignored with\n`items`, `count_only` or `names_only`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "within": {
      "$ref": "#/$defs/MeasureRegion",
      "description": "Limit the bodies to a world-coordinate box (mm), inclusive of its boundary."
    }
  },
  "title": "MeasureParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.measure\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type AreaMoments

` object `

A flat face's second moments of area about axes in the face through its centroid.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` centroid ` | ` array ` of (` number `) | Yes | The face's centroid. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` ixx_mm4 ` | ` number ` | Yes | ∫ y² dA (mm⁴): bending about the X axis. | format: ` "double" ` |
| ` ixy_mm4 ` | ` number ` | Yes | ∫ x·y dA (mm⁴). | format: ` "double" ` |
| ` iyy_mm4 ` | ` number ` | Yes | ∫ x² dA (mm⁴): bending about the Y axis. | format: ` "double" ` |
| ` x_axis ` | ` array ` of (` number `) | Yes | The direction of the X axis: along the picked line, else along the world's X as seen on the face, or its Y on a face square to X. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` y_axis ` | ` array ` of (` number `) | Yes | The direction of the Y axis: a quarter turn to the left of X, seen from outside the body. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BodyCount

` object `

How many world bodies matched (\`count\_only: true\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body_count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` warnings ` | ` array ` of (` string `) | No | What the reply says of itself, such as bodies of an assembly too large to walk whole left out of the count. Omitted when empty. |  |


#### Output JSON Schema type BodyFailure

` object `

Why a body has no measurement.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes |  |  |
| ` edges ` | ` integer \| null ` | No |  | format: ` "int64" ` |
| ` faces ` | ` integer \| null ` | No | The counts known of a body that could not be measured, where a reply has them (\`inspect.measure\` has none). | format: ` "int64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` vertices ` | ` integer \| null ` | No |  | format: ` "int64" ` |


#### Output JSON Schema type BodyFigures

` object `

The measurements of a body.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number ` | Yes | Its surface area (mm²). | format: ` "double" ` |
| ` bbox ` | [` BoundingBox `](#output-json-schema-type-boundingbox) | Yes |  |  |
| ` center_of_mass ` | ` array \| null ` | Yes | Its centre of mass at uniform density; \`null\` unless it is closed. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` closed ` | ` boolean ` | Yes | Whether it encloses a volume. |  |
| ` edges ` | ` integer ` | Yes |  | format: ` "int64" ` |
| ` face_types ` | ` object ` | Yes | The merged faces by kind of surface. |  |
| ` faces ` | ` integer ` | Yes | Faces, with split pieces of one analytic surface counted once. These, the edges and the vertices count the body's stored B-rep: a sheet metal body's perforation holes, which its volume, area and centre of mass leave out, are not in it and are not counted. | format: ` "int64" ` |
| ` kernel ` | [` KernelCounts `](#output-json-schema-type-kernelcounts) | Yes | The kernel's own counts, which split closed curves and surfaces. |  |
| ` measured_by ` | ` string ` | Yes | What volume, area and centre come from: \`smlib\` (exact) or \`mesh\` (a mesh body's own triangles). |  |
| ` notes ` | ` array ` of (` string `) | Yes | Anything the measurement says about itself. |  |
| ` vertices ` | ` integer ` | Yes |  | format: ` "int64" ` |
| ` volume_mm3 ` | ` number \| null ` | Yes | Its volume (mm³); \`null\` unless it is closed. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BodyName

` object `

A body by its name and its definition's.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` definition ` | ` string ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BodyNames

` object `

Each world body's name and its definition's.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of ([` BodyName `](#output-json-schema-type-bodyname)) | Yes |  |  |
| ` body_count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` offset ` | ` integer \| null ` | No | Starting index applied to \`bodies\`; present only when \`limit\` or \`offset\` is given. | minimum: ` 0 `; format: ` "uint" ` |
| ` truncated ` | ` boolean \| null ` | No | Whether more bodies follow this page; present only when \`limit\` or \`offset\` is given. |  |
| ` warnings ` | ` array ` of (` string `) | No | What the reply says of itself, such as bodies of an assembly too large to walk whole left out of the list. Omitted when empty. |  |


#### Output JSON Schema type BoundingBox

` object `

An axis-aligned box (mm).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type EnclosedArea

` object `

What a closed flat loop of edges bounds, whether or not there is a face across it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number ` | Yes | The area inside the loop (mm²). | format: ` "double" ` |
| ` perimeter_mm ` | ` number ` | Yes | The length of its edges together (mm). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type KernelCounts

` object `

A body's topology counts as the kernel has them.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` edges ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` faces ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` shells ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` vertices ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MeasureKind

` string `

Which of two items' distances is the one to read. enum: ` ["center", "min"] `


#### Output JSON Schema type MeasureTotal

` object `

The sum over the bodies measured.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number ` | Yes |  | format: ` "double" ` |
| ` edges ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` faces ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` mass_g ` | ` number ` | Yes |  | format: ` "double" ` |
| ` open_bodies_skipped ` | ` integer ` | Yes | How many bodies are left out of the volume and mass because they enclose none. | minimum: ` 0 `; format: ` "uint" ` |
| ` vertices ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` volume_mm3 ` | ` number ` | Yes |  | format: ` "double" ` |
| ` bbox ` | [` BoundingBox `](#output-json-schema-type-boundingbox) \| ` null ` | No | Union of the measured bodies' bounding boxes in the returned page (mm). Omitted when no measured body has finite bounds. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MeasuredBodies

` object `

The bodies measured, with their totals.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of ([` MeasuredBody `](#output-json-schema-type-measuredbody)) | Yes |  |  |
| ` body_count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` total ` | [` MeasureTotal `](#output-json-schema-type-measuretotal) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` offset ` | ` integer \| null ` | No | Starting index applied to \`bodies\`; present only when \`limit\` or \`offset\` is given. | minimum: ` 0 `; format: ` "uint" ` |
| ` truncated ` | ` boolean \| null ` | No | Whether more bodies follow this page; present only when \`limit\` or \`offset\` is given. |  |
| ` unmeasured_bodies ` | ` array ` of ([` UnmeasuredBody `](#output-json-schema-type-unmeasuredbody)) | No | The bodies that could not be measured at all, with why. They are in none of the totals (not in \`open\_bodies\_skipped\` either, which counts bodies that enclose no volume). Omitted when every body measured. |  |
| ` warnings ` | ` array ` of (` string `) | No | What the reply says of itself, such as bodies left out of the totals. Omitted when empty. |  |


#### Output JSON Schema type MeasuredBody

[` BodyFigures `](#output-json-schema-type-bodyfigures) \| [` BodyFailure `](#output-json-schema-type-bodyfailure)

A body measured, with its material and mass.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` material ` | ` string ` | Yes | Its material's name. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` density_g_cm3 ` | ` number \| null ` | No | The material's density; only for a body with a volume. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` mass_g ` | ` number \| null ` | No | Its mass (g); only for a body with a volume, and 0 for one left out of the mass (\`body.mass\`). | format: ` "double" ` |
| ` sheet_metal ` | ` boolean \| null ` | No | True for a sheet metal body, whose counts are its own, with round holes as the design shows them. |  |


#### Output JSON Schema type MeasuredItems

` object `

The picked items measured: each item, then what its shape gives (for one item), what lies between the two, the spacing of three or more round ones, or the area inside a loop of edges.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` items ` | ` array ` of (` object `) | Yes | Each item described: its kind, what it is and its own figures. |  |
| ` angle_deg ` | ` number \| null ` | No | An arc's sweep in degrees; two items: the angle between them. | format: ` "double" ` |
| ` arc_length ` | ` number \| null ` | No | An arc's length (mm). | format: ` "double" ` |
| ` area_moments ` | [` AreaMoments `](#output-json-schema-type-areamoments) \| ` null ` | No | One flat face of a solid or surface body, or such a face and a straight line that runs along it: the face's second moments of area. |  |
| ` center ` | ` array \| null ` | No | One round item's centre. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` center_delta ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` center_distance ` | ` number \| null ` | No | Two items: the distance between their centres (or from an axis) (mm). | format: ` "double" ` |
| ` center_from ` | ` array \| null ` | No | One slot: where its first end is centred; two items: the first item's centre. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` center_to ` | ` array \| null ` | No | One slot: its second end's centre; two items: the second's. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` circumference ` | ` number \| null ` | No | A full circle's circumference (mm). | format: ` "double" ` |
| ` closest_exact ` | ` boolean \| null ` | No | Two items: \`false\` when the closest distance is approximate: between edges, faces, vertices or whole bodies of a solid or surface body, measured on the display mesh because the kernel's exact solve gave no answer for them, or between two edges, on their exact curves but not proved the closest (\`closest\_note\` says why, and how much less it could be). Absent where it is exact, and for mesh bodies, whose triangles are their geometry. |  |
| ` closest_note ` | ` string \| null ` | No | Two items: why the closest distance is approximate (\`closest\_exact\` false). |  |
| ` delta ` | ` array \| null ` | No | Two items: \`to\` minus \`from\`. A coordinate is \`null\` where it isn't a number: two planes that meet have no such point to name (their distance is 0). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` diameter ` | ` number \| null ` | No | One item that is round: its diameter (mm). | format: ` "double" ` |
| ` distance_mm ` | ` number \| null ` | No | Two items: the closest distance between them (mm). | format: ` "double" ` |
| ` enclosed ` | [` EnclosedArea `](#output-json-schema-type-enclosedarea) \| ` null ` | No | Two or more edges of one body that make one closed flat loop: the area inside it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` from ` | ` array \| null ` | No | Two items: where it starts on the first. A coordinate is \`null\` where it isn't a number: two planes that meet have no such point to name (their distance is 0). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` max ` | ` number \| null ` | No | Two items: the farthest distance (mm). | format: ` "double" ` |
| ` max_delta ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` max_from ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` max_to ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` measure ` | [` MeasureKind `](#output-json-schema-type-measurekind) \| ` null ` | No | Two items: which distance is the one to read, \`center\` or \`min\`. |  |
| ` min ` | ` number \| null ` | No | Two items: the closest distance, as \`distance\_mm\`. | format: ` "double" ` |
| ` part_offsets ` | [` PartOffsets `](#output-json-schema-type-partoffsets) \| ` null ` | No | Only for two faces on the same occurrence, alongside their world offsets. |  |
| ` radius ` | ` number \| null ` | No | Its radius (mm). | format: ` "double" ` |
| ` slot ` | ` object \| null ` | No | One slot: its \`width\`, \`center\_distance\`, \`overall\_length\` and the two \`centers\`. |  |
| ` spacing ` | [` Spacing `](#output-json-schema-type-spacing) \| ` null ` | No | Three or more round items: their spacing, centre to centre. |  |
| ` to ` | ` array \| null ` | No | Two items: where it ends on the second. A coordinate is \`null\` where it isn't a number: two planes that meet have no such point to name (their distance is 0). | minItems: ` 3 `; maxItems: ` 3 ` |


#### Output JSON Schema type MeasuredSummary

` object `

Summary of measured bodies (\`summary: true\`). Omits \`unmeasured\_bodies\`; failed bodies carry \`\{name, error\}\` in \`bodies\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of ([` SummaryBody `](#output-json-schema-type-summarybody)) | Yes |  |  |
| ` body_count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` total ` | [` SummaryTotal `](#output-json-schema-type-summarytotal) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` offset ` | ` integer \| null ` | No | Starting index applied to \`bodies\`; present only when \`limit\` or \`offset\` is given. | minimum: ` 0 `; format: ` "uint" ` |
| ` truncated ` | ` boolean \| null ` | No | Whether more bodies follow this page; present only when \`limit\` or \`offset\` is given. |  |
| ` warnings ` | ` array ` of (` string `) | No | What the reply says of itself, such as bodies left out of the totals. Omitted when empty. |  |


#### Output JSON Schema type PartOffsets

` object `

Signed offsets in mm along a placed part's axes. Each offset uses the same two points, in the same order, as the corresponding world offset.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The displayed name of the occurrence. |  |
| ` path ` | ` array ` of (` integer `) | Yes | The complete occurrence path from the assembly root. |  |
| ` center_delta ` | ` array \| null ` | No | Centres or axes. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` delta ` | ` array \| null ` | No | Closest points. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` max_delta ` | ` array \| null ` | No | Farthest points. | minItems: ` 3 `; maxItems: ` 3 ` |


#### Output JSON Schema type Spacing

` object `

The spacing of three or more round items with parallel axes (holes along a row or round a bolt circle): the centre-to-centre gaps of neighbours, measured in the plane through the first item's centre square to its axis.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` even ` | ` boolean ` | Yes | Whether every gap is the same. |  |
| ` gap_points ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | The two centres each gap lies between. |  |
| ` gaps ` | ` array ` of (` number `) | Yes | The centre-to-centre distance (mm) of each neighbouring pair in \`order\`. A circle has one more: from the last item back to the first. |  |
| ` odd_gaps ` | ` array ` of (` integer `) | Yes | The gaps (indices into \`gaps\`) that differ from \`pitch\`. |  |
| ` order ` | ` array ` of (` integer `) | Yes | The items (indices into \`items\`) in order along the row or round the circle (about the first item's axis, from the first item); for \`none\`, as given. |  |
| ` pattern ` | [` SpacingPattern `](#output-json-schema-type-spacingpattern) | Yes |  |  |
| ` span ` | ` number ` | Yes | The distance (mm) from the first centre in \`order\` to the last. | format: ` "double" ` |
| ` angle_deg ` | ` array \| null ` | No | A circle: the angle at its centre between neighbours, in degrees, one for each gap. |  |
| ` angle_pitch_deg ` | ` number \| null ` | No | A circle with even gaps: the angle between neighbouring holes, in degrees. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` pcd ` | ` number \| null ` | No | A circle: the pitch-circle diameter (mm). | format: ` "double" ` |
| ` pcd_center ` | ` array \| null ` | No | A circle: the pitch circle's centre. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` pitch ` | ` number \| null ` | No | The gap (mm) when they are even; otherwise the gap most of the others share, absent when no two gaps are the same. | format: ` "double" ` |


#### Output JSON Schema type SpacingPattern

` "line" ` \| ` "circle" ` \| ` "none" `

What the centres of three or more round items lie on, seen along their axis.

- ` oneOf 1 ` — ` "line" `: One straight line: a row of holes.
- ` oneOf 2 ` — ` "circle" `: One circle: a bolt circle.
- ` oneOf 3 ` — ` "none" `: Neither: the gaps are in the order the items were given.

#### Output JSON Schema type SummaryBody

[` SummaryBodyFigures `](#output-json-schema-type-summarybodyfigures) \| [` SummaryBodyFailure `](#output-json-schema-type-summarybodyfailure)

One body in a \`summary: true\` reply.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SummaryBodyFailure

` object `

Why a body could not be measured in a summary reply.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SummaryBodyFigures

` object `

The stage-check figures of one measured body.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bbox ` | [` BoundingBox `](#output-json-schema-type-boundingbox) | Yes |  |  |
| ` closed ` | ` boolean ` | Yes |  |  |
| ` faces ` | ` integer ` | Yes |  | format: ` "int64" ` |
| ` volume_mm3 ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SummaryTotal

` object `

The summary totals over the returned page.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` volume_mm3 ` | ` number ` | Yes |  | format: ` "double" ` |
| ` bbox ` | [` BoundingBox `](#output-json-schema-type-boundingbox) \| ` null ` | No | Union of the measured bodies' bounding boxes in the returned page (mm). Omitted when no measured body has finite bounds. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type UnmeasuredBody

` object `

A body \`inspect.measure\` could not measure.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | Its name. |  |
| ` reason ` | ` string ` | Yes | Why it has no measurement. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "AreaMoments": {
      "description": "A flat face's second moments of area about axes in the face through its centroid.",
      "properties": {
        "centroid": {
          "description": "The face's centroid.",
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
        "ixx_mm4": {
          "description": "∫ y² dA (mm⁴): bending about the X axis.",
          "format": "double",
          "type": "number"
        },
        "ixy_mm4": {
          "description": "∫ x·y dA (mm⁴).",
          "format": "double",
          "type": "number"
        },
        "iyy_mm4": {
          "description": "∫ x² dA (mm⁴): bending about the Y axis.",
          "format": "double",
          "type": "number"
        },
        "x_axis": {
          "description": "The direction of the X axis: along the picked line, else along the world's X as seen on the\nface, or its Y on a face square to X.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "y_axis": {
          "description": "The direction of the Y axis: a quarter turn to the left of X, seen from outside the body.",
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
        "centroid",
        "x_axis",
        "y_axis",
        "ixx_mm4",
        "iyy_mm4",
        "ixy_mm4"
      ],
      "type": "object"
    },
    "BodyCount": {
      "description": "How many world bodies matched (`count_only: true`).",
      "properties": {
        "body_count": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "warnings": {
          "description": "What the reply says of itself, such as bodies of an assembly too large to walk whole left\nout of the count. Omitted when empty.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "body_count"
      ],
      "type": "object"
    },
    "BodyFailure": {
      "description": "Why a body has no measurement.",
      "properties": {
        "edges": {
          "format": "int64",
          "type": [
            "integer",
            "null"
          ]
        },
        "error": {
          "type": "string"
        },
        "faces": {
          "description": "The counts known of a body that could not be measured, where a reply has them\n(`inspect.measure` has none).",
          "format": "int64",
          "type": [
            "integer",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "vertices": {
          "format": "int64",
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "error"
      ],
      "type": "object"
    },
    "BodyFigures": {
      "description": "The measurements of a body.",
      "properties": {
        "area_mm2": {
          "description": "Its surface area (mm²).",
          "format": "double",
          "type": "number"
        },
        "bbox": {
          "$ref": "#/$defs/BoundingBox"
        },
        "center_of_mass": {
          "description": "Its centre of mass at uniform density; `null` unless it is closed.",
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
        "closed": {
          "description": "Whether it encloses a volume.",
          "type": "boolean"
        },
        "edges": {
          "format": "int64",
          "type": "integer"
        },
        "face_types": {
          "additionalProperties": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "description": "The merged faces by kind of surface.",
          "type": "object"
        },
        "faces": {
          "description": "Faces, with split pieces of one analytic surface counted once. These, the edges and the\nvertices count the body's stored B-rep: a sheet metal body's perforation holes, which its\nvolume, area and centre of mass leave out, are not in it and are not counted.",
          "format": "int64",
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kernel": {
          "$ref": "#/$defs/KernelCounts",
          "description": "The kernel's own counts, which split closed curves and surfaces."
        },
        "measured_by": {
          "description": "What volume, area and centre come from: `smlib` (exact) or `mesh` (a mesh body's own\ntriangles).",
          "type": "string"
        },
        "notes": {
          "description": "Anything the measurement says about itself.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "vertices": {
          "format": "int64",
          "type": "integer"
        },
        "volume_mm3": {
          "description": "Its volume (mm³); `null` unless it is closed.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "closed",
        "volume_mm3",
        "area_mm2",
        "center_of_mass",
        "bbox",
        "faces",
        "edges",
        "vertices",
        "face_types",
        "kernel",
        "measured_by",
        "notes"
      ],
      "type": "object"
    },
    "BodyName": {
      "description": "A body by its name and its definition's.",
      "properties": {
        "definition": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        }
      },
      "required": [
        "name",
        "definition"
      ],
      "type": "object"
    },
    "BodyNames": {
      "description": "Each world body's name and its definition's.",
      "properties": {
        "bodies": {
          "items": {
            "$ref": "#/$defs/BodyName"
          },
          "type": "array"
        },
        "body_count": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "offset": {
          "description": "Starting index applied to `bodies`; present only when `limit` or `offset` is given.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "truncated": {
          "description": "Whether more bodies follow this page; present only when `limit` or `offset` is given.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "warnings": {
          "description": "What the reply says of itself, such as bodies of an assembly too large to walk whole left\nout of the list. Omitted when empty.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "body_count",
        "bodies"
      ],
      "type": "object"
    },
    "BoundingBox": {
      "description": "An axis-aligned box (mm).",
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
    "EnclosedArea": {
      "description": "What a closed flat loop of edges bounds, whether or not there is a face across it.",
      "properties": {
        "area_mm2": {
          "description": "The area inside the loop (mm²).",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "perimeter_mm": {
          "description": "The length of its edges together (mm).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "area_mm2",
        "perimeter_mm"
      ],
      "type": "object"
    },
    "KernelCounts": {
      "description": "A body's topology counts as the kernel has them.",
      "properties": {
        "edges": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "faces": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "shells": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "vertices": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "faces",
        "edges",
        "vertices",
        "shells"
      ],
      "type": "object"
    },
    "MeasureKind": {
      "description": "Which of two items' distances is the one to read.",
      "enum": [
        "center",
        "min"
      ],
      "type": "string"
    },
    "MeasureTotal": {
      "description": "The sum over the bodies measured.",
      "properties": {
        "area_mm2": {
          "format": "double",
          "type": "number"
        },
        "bbox": {
          "anyOf": [
            {
              "$ref": "#/$defs/BoundingBox"
            },
            {
              "type": "null"
            }
          ],
          "description": "Union of the measured bodies' bounding boxes in the returned page (mm). Omitted when no\nmeasured body has finite bounds."
        },
        "edges": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "faces": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "mass_g": {
          "format": "double",
          "type": "number"
        },
        "open_bodies_skipped": {
          "description": "How many bodies are left out of the volume and mass because they enclose none.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "vertices": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "volume_mm3": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "open_bodies_skipped",
        "volume_mm3",
        "area_mm2",
        "mass_g",
        "faces",
        "edges",
        "vertices"
      ],
      "type": "object"
    },
    "MeasuredBodies": {
      "description": "The bodies measured, with their totals.",
      "properties": {
        "bodies": {
          "items": {
            "$ref": "#/$defs/MeasuredBody"
          },
          "type": "array"
        },
        "body_count": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "offset": {
          "description": "Starting index applied to `bodies`; present only when `limit` or `offset` is given.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "total": {
          "$ref": "#/$defs/MeasureTotal"
        },
        "truncated": {
          "description": "Whether more bodies follow this page; present only when `limit` or `offset` is given.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "unmeasured_bodies": {
          "description": "The bodies that could not be measured at all, with why. They are in none of the totals\n(not in `open_bodies_skipped` either, which counts bodies that enclose no volume).\nOmitted when every body measured.",
          "items": {
            "$ref": "#/$defs/UnmeasuredBody"
          },
          "type": "array"
        },
        "warnings": {
          "description": "What the reply says of itself, such as bodies left out of the totals. Omitted when empty.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "body_count",
        "bodies",
        "total"
      ],
      "type": "object"
    },
    "MeasuredBody": {
      "anyOf": [
        {
          "$ref": "#/$defs/BodyFigures"
        },
        {
          "$ref": "#/$defs/BodyFailure"
        }
      ],
      "description": "A body measured, with its material and mass.",
      "properties": {
        "density_g_cm3": {
          "description": "The material's density; only for a body with a volume.",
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
        "mass_g": {
          "description": "Its mass (g); only for a body with a volume, and 0 for one left out of the mass\n(`body.mass`).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "material": {
          "description": "Its material's name.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "sheet_metal": {
          "description": "True for a sheet metal body, whose counts are its own, with round holes as the design\nshows them.",
          "type": [
            "boolean",
            "null"
          ]
        }
      },
      "required": [
        "name",
        "material"
      ],
      "type": "object"
    },
    "MeasuredItems": {
      "description": "The picked items measured: each item, then what its shape gives (for one item), what lies\nbetween the two, the spacing of three or more round ones, or the area inside a loop of edges.",
      "properties": {
        "angle_deg": {
          "description": "An arc's sweep in degrees; two items: the angle between them.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "arc_length": {
          "description": "An arc's length (mm).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "area_moments": {
          "anyOf": [
            {
              "$ref": "#/$defs/AreaMoments"
            },
            {
              "type": "null"
            }
          ],
          "description": "One flat face of a solid or surface body, or such a face and a straight line that runs along\nit: the face's second moments of area."
        },
        "center": {
          "description": "One round item's centre.",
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
        "center_delta": {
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
        "center_distance": {
          "description": "Two items: the distance between their centres (or from an axis) (mm).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "center_from": {
          "description": "One slot: where its first end is centred; two items: the first item's centre.",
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
        "center_to": {
          "description": "One slot: its second end's centre; two items: the second's.",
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
        "circumference": {
          "description": "A full circle's circumference (mm).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "closest_exact": {
          "description": "Two items: `false` when the closest distance is approximate: between edges, faces,\nvertices or whole bodies of a solid or surface body, measured on the display mesh because\nthe kernel's exact solve gave no answer for them, or between two edges, on their exact\ncurves but not proved the closest (`closest_note` says why, and how much less it could be).\nAbsent where it is exact, and for mesh bodies, whose triangles are their geometry.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "closest_note": {
          "description": "Two items: why the closest distance is approximate (`closest_exact` false).",
          "type": [
            "string",
            "null"
          ]
        },
        "delta": {
          "description": "Two items: `to` minus `from`. A coordinate is `null` where it isn't a number: two planes that meet have no\nsuch point to name (their distance is 0).",
          "items": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "diameter": {
          "description": "One item that is round: its diameter (mm).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "distance_mm": {
          "description": "Two items: the closest distance between them (mm).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "enclosed": {
          "anyOf": [
            {
              "$ref": "#/$defs/EnclosedArea"
            },
            {
              "type": "null"
            }
          ],
          "description": "Two or more edges of one body that make one closed flat loop: the area inside it."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "description": "Two items: where it starts on the first. A coordinate is `null` where it isn't a number: two planes that meet have no\nsuch point to name (their distance is 0).",
          "items": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "items": {
          "description": "Each item described: its kind, what it is and its own figures.",
          "items": {
            "additionalProperties": true,
            "type": "object"
          },
          "type": "array"
        },
        "max": {
          "description": "Two items: the farthest distance (mm).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "max_delta": {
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
        "max_from": {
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
        "max_to": {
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
        "measure": {
          "anyOf": [
            {
              "$ref": "#/$defs/MeasureKind"
            },
            {
              "type": "null"
            }
          ],
          "description": "Two items: which distance is the one to read, `center` or `min`."
        },
        "min": {
          "description": "Two items: the closest distance, as `distance_mm`.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "part_offsets": {
          "anyOf": [
            {
              "$ref": "#/$defs/PartOffsets"
            },
            {
              "type": "null"
            }
          ],
          "description": "Only for two faces on the same occurrence, alongside their world offsets."
        },
        "radius": {
          "description": "Its radius (mm).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "slot": {
          "additionalProperties": true,
          "description": "One slot: its `width`, `center_distance`, `overall_length` and the two `centers`.",
          "type": [
            "object",
            "null"
          ]
        },
        "spacing": {
          "anyOf": [
            {
              "$ref": "#/$defs/Spacing"
            },
            {
              "type": "null"
            }
          ],
          "description": "Three or more round items: their spacing, centre to centre."
        },
        "to": {
          "description": "Two items: where it ends on the second. A coordinate is `null` where it isn't a number: two planes that meet have no\nsuch point to name (their distance is 0).",
          "items": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "items"
      ],
      "type": "object"
    },
    "MeasuredSummary": {
      "description": "Summary of measured bodies (`summary: true`). Omits `unmeasured_bodies`; failed bodies carry\n`{name, error}` in `bodies`.",
      "properties": {
        "bodies": {
          "items": {
            "$ref": "#/$defs/SummaryBody"
          },
          "type": "array"
        },
        "body_count": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "offset": {
          "description": "Starting index applied to `bodies`; present only when `limit` or `offset` is given.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "total": {
          "$ref": "#/$defs/SummaryTotal"
        },
        "truncated": {
          "description": "Whether more bodies follow this page; present only when `limit` or `offset` is given.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "warnings": {
          "description": "What the reply says of itself, such as bodies left out of the totals. Omitted when empty.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "body_count",
        "bodies",
        "total"
      ],
      "type": "object"
    },
    "PartOffsets": {
      "description": "Signed offsets in mm along a placed part's axes. Each offset uses the same\ntwo points, in the same order, as the corresponding world offset.",
      "properties": {
        "center_delta": {
          "description": "Centres or axes.",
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
        "delta": {
          "description": "Closest points.",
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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max_delta": {
          "description": "Farthest points.",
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
        "name": {
          "description": "The displayed name of the occurrence.",
          "type": "string"
        },
        "path": {
          "description": "The complete occurrence path from the assembly root.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "path",
        "name"
      ],
      "type": "object"
    },
    "Spacing": {
      "description": "The spacing of three or more round items with parallel axes (holes along a row or round a\nbolt circle): the centre-to-centre gaps of neighbours, measured in the plane through the\nfirst item's centre square to its axis.",
      "properties": {
        "angle_deg": {
          "description": "A circle: the angle at its centre between neighbours, in degrees, one for each gap.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "angle_pitch_deg": {
          "description": "A circle with even gaps: the angle between neighbouring holes, in degrees.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "even": {
          "description": "Whether every gap is the same.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap_points": {
          "description": "The two centres each gap lies between.",
          "items": {
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "type": "array"
        },
        "gaps": {
          "description": "The centre-to-centre distance (mm) of each neighbouring pair in `order`. A circle has\none more: from the last item back to the first.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        },
        "odd_gaps": {
          "description": "The gaps (indices into `gaps`) that differ from `pitch`.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "order": {
          "description": "The items (indices into `items`) in order along the row or round the circle (about the\nfirst item's axis, from the first item); for `none`, as given.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "pattern": {
          "$ref": "#/$defs/SpacingPattern"
        },
        "pcd": {
          "description": "A circle: the pitch-circle diameter (mm).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "pcd_center": {
          "description": "A circle: the pitch circle's centre.",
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
        "pitch": {
          "description": "The gap (mm) when they are even; otherwise the gap most of the others share, absent when\nno two gaps are the same.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "span": {
          "description": "The distance (mm) from the first centre in `order` to the last.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "pattern",
        "order",
        "gaps",
        "gap_points",
        "span",
        "even",
        "odd_gaps"
      ],
      "type": "object"
    },
    "SpacingPattern": {
      "description": "What the centres of three or more round items lie on, seen along their axis.",
      "oneOf": [
        {
          "const": "line",
          "description": "One straight line: a row of holes.",
          "type": "string"
        },
        {
          "const": "circle",
          "description": "One circle: a bolt circle.",
          "type": "string"
        },
        {
          "const": "none",
          "description": "Neither: the gaps are in the order the items were given.",
          "type": "string"
        }
      ]
    },
    "SummaryBody": {
      "anyOf": [
        {
          "$ref": "#/$defs/SummaryBodyFigures"
        },
        {
          "$ref": "#/$defs/SummaryBodyFailure"
        }
      ],
      "description": "One body in a `summary: true` reply.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        }
      },
      "required": [
        "name"
      ],
      "type": "object"
    },
    "SummaryBodyFailure": {
      "description": "Why a body could not be measured in a summary reply.",
      "properties": {
        "error": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "error"
      ],
      "type": "object"
    },
    "SummaryBodyFigures": {
      "description": "The stage-check figures of one measured body.",
      "properties": {
        "bbox": {
          "$ref": "#/$defs/BoundingBox"
        },
        "closed": {
          "type": "boolean"
        },
        "faces": {
          "format": "int64",
          "type": "integer"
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
        }
      },
      "required": [
        "closed",
        "volume_mm3",
        "bbox",
        "faces"
      ],
      "type": "object"
    },
    "SummaryTotal": {
      "description": "The summary totals over the returned page.",
      "properties": {
        "bbox": {
          "anyOf": [
            {
              "$ref": "#/$defs/BoundingBox"
            },
            {
              "type": "null"
            }
          ],
          "description": "Union of the measured bodies' bounding boxes in the returned page (mm). Omitted when no\nmeasured body has finite bounds."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "volume_mm3": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "volume_mm3"
      ],
      "type": "object"
    },
    "UnmeasuredBody": {
      "description": "A body `inspect.measure` could not measure.",
      "properties": {
        "body": {
          "description": "Its name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "description": "Why it has no measurement.",
          "type": "string"
        }
      },
      "required": [
        "body",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/MeasuredItems",
      "description": "With `items`."
    },
    {
      "$ref": "#/$defs/BodyCount",
      "description": "With `count_only`."
    },
    {
      "$ref": "#/$defs/BodyNames",
      "description": "With `names_only`."
    },
    {
      "$ref": "#/$defs/MeasuredSummary",
      "description": "With `summary`."
    },
    {
      "$ref": "#/$defs/MeasuredBodies",
      "description": "Bodies."
    }
  ],
  "description": "What `inspect.measure` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "title": "MeasureResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies?: [names] (default all), or body?: name for one; within?: {min:[x,y,z], max:[x,y,z]} (world mm); mode?: intersects|inside (default intersects, includes touching); names_only?: bool (each world body's name and its definition's, nothing measured); count_only?: bool (only body_count of matching bodies, nothing listed or measured); summary?: bool (per body only name, volume_mm3, bbox, faces and closed, plus total.volume_mm3 and total.bbox); limit?: integer (>=1, page the bodies list, adding offset and truncated while body_count keeps the total matching count and total sums the page); offset?: integer (>=0, skip this many matching bodies first) → closed per body; volume_mm3, center_of_mass, density_g_cm3 and mass_g only for closed, consistently oriented bodies (mass_g 0 for a body left out of the mass, body.mass); area, bbox and counts for all; total.bbox is the union of measured body boxes in the page (omitted when none); total.open_bodies_skipped counts bodies excluded from volume/mass totals; unmeasured_bodies?: [{body, reason}] and warnings? name bodies that could not be measured at all (left out of every total); warnings? also says when an assembly deeper than 64 levels or with more than 100000 placements leaves bodies out of body_count and the totals; or items: [1-2 selections, or 3-64 round edges or cylinder faces with parallel axes] (face/edge: type, body, and point on it or index from model.faces/model.edges, or both) → length/area/volume; a face's perimeter_mm, with outer_perimeter_mm and inner_perimeter_mm on a flat face with holes; area_moments of a flat face {centroid, x_axis, y_axis, ixx_mm4, iyy_mm4, ixy_mm4} about its centroid, with a straight edge along the face as the second item the X axis runs along that edge; diameter, radius, circumference or arc_length/angle_deg of circles, arcs and cylinders, diameter and radius of a flat face bounded by one circle; slot sizes; min (distance_mm, from, to), max, center_distance (centre to centre, or from an axis) and angle; part_offsets for two faces on one placed part (path, name and signed delta, max_delta or center_delta in its axes, mm); three or more round items (a row of holes, a bolt circle): spacing {pattern: line|circle|none, order, gaps (centre to centre, in order along the row or round the circle), span, even, pitch, odd_gaps, and for a circle pcd, pcd_center, angle_deg}
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "inspect.measure",
  "label": "Measure",
  "panel": "INSPECT",
  "params": "bodies?: [names] (default all), or body?: name for one; within?: {min:[x,y,z], max:[x,y,z]} (world mm); mode?: intersects|inside (default intersects, includes touching); names_only?: bool (each world body's name and its definition's, nothing measured); count_only?: bool (only body_count of matching bodies, nothing listed or measured); summary?: bool (per body only name, volume_mm3, bbox, faces and closed, plus total.volume_mm3 and total.bbox); limit?: integer (>=1, page the bodies list, adding offset and truncated while body_count keeps the total matching count and total sums the page); offset?: integer (>=0, skip this many matching bodies first) → closed per body; volume_mm3, center_of_mass, density_g_cm3 and mass_g only for closed, consistently oriented bodies (mass_g 0 for a body left out of the mass, body.mass); area, bbox and counts for all; total.bbox is the union of measured body boxes in the page (omitted when none); total.open_bodies_skipped counts bodies excluded from volume/mass totals; unmeasured_bodies?: [{body, reason}] and warnings? name bodies that could not be measured at all (left out of every total); warnings? also says when an assembly deeper than 64 levels or with more than 100000 placements leaves bodies out of body_count and the totals; or items: [1-2 selections, or 3-64 round edges or cylinder faces with parallel axes] (face/edge: type, body, and point on it or index from model.faces/model.edges, or both) → length/area/volume; a face's perimeter_mm, with outer_perimeter_mm and inner_perimeter_mm on a flat face with holes; area_moments of a flat face {centroid, x_axis, y_axis, ixx_mm4, iyy_mm4, ixy_mm4} about its centroid, with a straight edge along the face as the second item the X axis runs along that edge; diameter, radius, circumference or arc_length/angle_deg of circles, arcs and cylinders, diameter and radius of a flat face bounded by one circle; slot sizes; min (distance_mm, from, to), max, center_distance (centre to centre, or from an axis) and angle; part_offsets for two faces on one placed part (path, name and signed delta, max_delta or center_delta in its axes, mm); three or more round items (a row of holes, a bolt circle): spacing {pattern: line|circle|none, order, gaps (centre to centre, in order along the row or round the circle), span, even, pitch, odd_gaps, and for a circle pcd, pcd_center, angle_deg}",
  "ribbon": [
    {
      "group": "Measure",
      "in_menu": false,
      "label": "Measure",
      "tab": "Inspect"
    }
  ],
  "shortcut": "I",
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
| 0.77.0 | metadata changed | input: modified, output: modified |
| 0.76.0 | unchanged | output: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | input: modified, output: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified, output: modified |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
