{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.status_details",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.status_details.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.status_details.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.status_details.json)

## Input JSON Schema

Empty input for the read-only viewport effect query.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Empty input for the read-only viewport effect query.",
  "title": "StatusItemsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` continuity ` | ` array ` of ([` ContinuityDetail `](#output-json-schema-type-continuitydetail)) | Yes |  |  |
| ` document_id ` | ` string ` | Yes |  |  |
| ` items ` | ` array ` of ([` StatusDetailItem `](#output-json-schema-type-statusdetailitem)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` continuity `

- ` Array item ` — [` ContinuityDetail `](#output-json-schema-type-continuitydetail)

### Structure: ` items `

- ` Array item ` — [` StatusDetailItem `](#output-json-schema-type-statusdetailitem)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type AxisDir

` string ` \| [` Direction3 `](#output-json-schema-type-direction3)

An axis: X, Y or Z (any case), or a direction \[x, y, z\] that isn't zero.

- ` anyOf 1 ` — ` string `: pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `
- ` anyOf 2 ` — [` Direction3 `](#output-json-schema-type-direction3)

#### Output JSON Schema type ContinuityDetail

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_tolerance_deg ` | ` number ` | Yes |  | format: ` "double" ` |
| ` body ` | ` string ` | Yes |  |  |
| ` current ` | ` boolean ` | Yes | True only while the exact evaluated geometry and occurrence placement still exist. |  |
| ` curvature_jump_at ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` curvature_jump_fraction ` | ` number ` | Yes |  | format: ` "double" ` |
| ` curvature_jump_per_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` curvature_tolerance_per_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` edge ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` gap_at ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` gap_fraction ` | ` number ` | Yes |  | format: ` "double" ` |
| ` gap_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` gap_tolerance_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` length_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` normal_angle_at ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` normal_angle_deg ` | ` number ` | Yes |  | format: ` "double" ` |
| ` normal_angle_fraction ` | ` number ` | Yes |  | format: ` "double" ` |
| ` samples ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` skipped ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` unmeasured ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` verdict ` | [` ContinuityVerdict `](#output-json-schema-type-continuityverdict) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ContinuityVerdict

` string `

enum: ` ["smooth", "curvature_jump", "sharp", "gap"] `


#### Output JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Output JSON Schema type StatusClear

` object `

An executable request that ends this effect, through the same command as other clients.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string ` | Yes |  |  |
| ` params ` | [` StatusClearParams `](#output-json-schema-type-statusclearparams) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StatusClearParams

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clear ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StatusDetailItem

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` has_details ` | ` boolean ` | Yes |  |  |
| ` source ` | [` StatusItem `](#output-json-schema-type-statusitem) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StatusId

` string ` \| ` "continuity" ` \| ` "isolate" ` \| ` "control_net" `

Stable identity of an effect slot, retained when its analysis is replaced.

- ` oneOf 1 ` — ` string `: enum: ` ["surface_analysis", "section"] `
- ` oneOf 2 ` — ` "continuity" `: Independent Continuity slot when the compatibility policy is enabled.
- ` oneOf 3 ` — ` "isolate" `: An Isolate is in effect (#8120): what Unisolate brings back is hidden.
- ` oneOf 4 ` — ` "control_net" `: Control Net Analysis shows faces' control nets: a slot of its own, beside the analyses that are on one at a time.

#### Output JSON Schema type StatusItem

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clear ` | [` StatusClear `](#output-json-schema-type-statusclear) | Yes |  |  |
| ` command ` | ` string ` | Yes | Source command ID, whose catalog label consumers can translate. |  |
| ` has_key ` | ` boolean ` | Yes |  |  |
| ` id ` | [` StatusId `](#output-json-schema-type-statusid) | Yes |  |  |
| ` kind ` | [` StatusKind `](#output-json-schema-type-statuskind) | Yes |  |  |
| ` setting ` | [` StatusSetting `](#output-json-schema-type-statussetting) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StatusKind

` string `

enum: ` ["mode", "result", "attention"] `


#### Output JSON Schema type StatusSetting

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

Structured settings, without unit formatting or translated text.

- ` oneOf 1 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` light ` — [` ZebraLight `](#output-json-schema-type-zebralight) \| ` null `: The light of the isophotes.
        - ` anyOf 1 ` — [` ZebraLight `](#output-json-schema-type-zebralight)
        - ` anyOf 2 ` — ` null `
    - ` pattern ` — [` ZebraPattern `](#output-json-schema-type-zebrapattern): Left out for the reflection.
    - ` stripes ` — ` number ` (required in this object): format: ` "double" `
    - ` type ` — ` "zebra" ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` angle_deg ` — ` number ` (required in this object): The stored Draft threshold is in degrees. format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` pull ` — ` array ` of (` number `) (required in this object): Normalised pull direction. minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` type ` — ` "draft" ` (required in this object)
- ` oneOf 3 ` — ` object `
    - ` angle_deg ` — ` number ` (required in this object): Overhang limit in degrees from vertical. format: ` "double" `
    - ` angle_tolerance_deg ` — ` number ` (required in this object): Additional degrees allowed above the overhang limit. default: ` 0.0 `; format: ` "double" `
    - ` direction ` — ` array ` of (` number `) (required in this object): Normalised build direction. minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "overhang" ` (required in this object)
- ` oneOf 4 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "environment" ` (required in this object)
- ` oneOf 5 ` — ` object `
    - ` direction ` — ` array ` of (` number `) (required in this object): Normalised direction from which the tool approaches. minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "accessibility" ` (required in this object)
- ` oneOf 6 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` radius_mm ` — ` number ` (required in this object): format: ` "double" `
    - ` type ` — ` "curvature" ` (required in this object)
- ` oneOf 7 ` — ` object `
    - ` edge_margin_mm ` — ` number ` (required in this object): Margin (mm) around sharp convex edges excluded from thin-wall counts and shading. default: ` 0.0 `; format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` focus ` — ` boolean ` (required in this object): Focus mode: show in-range faces in body shading and colour only out-of-range regions. default: ` false `
    - ` max_mm ` — ` number \| null ` (required in this object): The thickest wall wanted, if one is. format: ` "double" `
    - ` method ` — [` ThicknessMethod `](#output-json-schema-type-thicknessmethod) (required in this object): Measurement method (\`ray\` or \`ball\`). default: ` "ray" `
    - ` min_mm ` — ` number ` (required in this object): The thinnest wall wanted. format: ` "double" `
    - ` type ` — ` "thickness" ` (required in this object)
- ` oneOf 8 ` — ` object `
    - ` edge_count ` — ` integer ` (required in this object): Number of persistent seam records currently shaded. minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "continuity" ` (required in this object)
- ` oneOf 9 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` hatch ` — ` boolean ` (required in this object)
    - ` normal ` — ` array ` of (` number `) (required in this object): Normalised world-space plane normal. minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` origin_mm ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` type ` — ` "section" ` (required in this object)
- ` oneOf 10 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` hidden ` — ` integer ` (required in this object): Bodies and placements hidden now. minimum: ` 0 `; format: ` "uint" `
    - ` type ` — ` "isolate" ` (required in this object)
- ` oneOf 11 ` — ` object `
    - ` face_count ` — ` integer ` (required in this object): Faces whose control nets are shown. minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "control_net" ` (required in this object)

#### Output JSON Schema type ThicknessMethod

` "ray" ` \| ` "ball" `

How Thickness Analysis measures wall thickness behind each face point.

- ` oneOf 1 ` — ` "ray" `: Ray along the face's inward normal to the opposite face (default).
- ` oneOf 2 ` — ` "ball" `: Diameter of the largest inscribed sphere touching the face at the point (shrinking ball).

#### Output JSON Schema type ZebraLight

` object `

The light of Zebra's isophotes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` direction ` | [` AxisDir `](#output-json-schema-type-axisdir) | Yes | The way to the light: X, Y, Z or a nonzero direction. A reply gives it normalised. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ZebraPattern

` "reflection" ` \| ` "isophote" `

What Zebra's stripes follow.

- ` oneOf 1 ` — ` "reflection" `: Light bars reflected to the viewer: the stripes move over the model as the view turns.
- ` oneOf 2 ` — ` "isophote" `: Equal angles between the surface and the \`light\`: the stripes stay where they are on the model as the view turns.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "AxisDir": {
      "anyOf": [
        {
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        {
          "$ref": "#/$defs/Direction3"
        }
      ],
      "description": "An axis: X, Y or Z (any case), or a direction [x, y, z] that isn't zero."
    },
    "ContinuityDetail": {
      "properties": {
        "angle_tolerance_deg": {
          "format": "double",
          "type": "number"
        },
        "body": {
          "type": "string"
        },
        "current": {
          "description": "True only while the exact evaluated geometry and occurrence placement still exist.",
          "type": "boolean"
        },
        "curvature_jump_at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "curvature_jump_fraction": {
          "format": "double",
          "type": "number"
        },
        "curvature_jump_per_mm": {
          "format": "double",
          "type": "number"
        },
        "curvature_tolerance_per_mm": {
          "format": "double",
          "type": "number"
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
        "gap_at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "gap_fraction": {
          "format": "double",
          "type": "number"
        },
        "gap_mm": {
          "format": "double",
          "type": "number"
        },
        "gap_tolerance_mm": {
          "format": "double",
          "type": "number"
        },
        "length_mm": {
          "format": "double",
          "type": "number"
        },
        "normal_angle_at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "normal_angle_deg": {
          "format": "double",
          "type": "number"
        },
        "normal_angle_fraction": {
          "format": "double",
          "type": "number"
        },
        "samples": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "skipped": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "unmeasured": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "verdict": {
          "$ref": "#/$defs/ContinuityVerdict"
        }
      },
      "required": [
        "body",
        "edge",
        "samples",
        "gap_tolerance_mm",
        "angle_tolerance_deg",
        "curvature_tolerance_per_mm",
        "gap_mm",
        "normal_angle_deg",
        "curvature_jump_per_mm",
        "length_mm",
        "verdict",
        "gap_at",
        "gap_fraction",
        "normal_angle_at",
        "normal_angle_fraction",
        "curvature_jump_at",
        "curvature_jump_fraction",
        "skipped",
        "unmeasured",
        "current"
      ],
      "type": "object"
    },
    "ContinuityVerdict": {
      "enum": [
        "smooth",
        "curvature_jump",
        "sharp",
        "gap"
      ],
      "type": "string"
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
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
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
    "StatusClear": {
      "additionalProperties": false,
      "description": "An executable request that ends this effect, through the same command as other clients.",
      "properties": {
        "command": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "params": {
          "$ref": "#/$defs/StatusClearParams"
        }
      },
      "required": [
        "command",
        "params"
      ],
      "type": "object"
    },
    "StatusClearParams": {
      "additionalProperties": false,
      "properties": {
        "clear": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "clear"
      ],
      "type": "object"
    },
    "StatusDetailItem": {
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "has_details": {
          "type": "boolean"
        },
        "source": {
          "$ref": "#/$defs/StatusItem"
        }
      },
      "required": [
        "source",
        "has_details"
      ],
      "type": "object"
    },
    "StatusId": {
      "description": "Stable identity of an effect slot, retained when its analysis is replaced.",
      "oneOf": [
        {
          "enum": [
            "surface_analysis",
            "section"
          ],
          "type": "string"
        },
        {
          "const": "continuity",
          "description": "Independent Continuity slot when the compatibility policy is enabled.",
          "type": "string"
        },
        {
          "const": "isolate",
          "description": "An Isolate is in effect (#8120): what Unisolate brings back is hidden.",
          "type": "string"
        },
        {
          "const": "control_net",
          "description": "Control Net Analysis shows faces' control nets: a slot of its own, beside the analyses\nthat are on one at a time.",
          "type": "string"
        }
      ]
    },
    "StatusItem": {
      "additionalProperties": false,
      "properties": {
        "clear": {
          "$ref": "#/$defs/StatusClear"
        },
        "command": {
          "description": "Source command ID, whose catalog label consumers can translate.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "has_key": {
          "type": "boolean"
        },
        "id": {
          "$ref": "#/$defs/StatusId"
        },
        "kind": {
          "$ref": "#/$defs/StatusKind"
        },
        "setting": {
          "$ref": "#/$defs/StatusSetting"
        }
      },
      "required": [
        "id",
        "kind",
        "command",
        "setting",
        "has_key",
        "clear"
      ],
      "type": "object"
    },
    "StatusKind": {
      "enum": [
        "mode",
        "result",
        "attention"
      ],
      "type": "string"
    },
    "StatusSetting": {
      "description": "Structured settings, without unit formatting or translated text.",
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "light": {
              "anyOf": [
                {
                  "$ref": "#/$defs/ZebraLight"
                },
                {
                  "type": "null"
                }
              ],
              "description": "The light of the isophotes."
            },
            "pattern": {
              "$ref": "#/$defs/ZebraPattern",
              "description": "Left out for the reflection."
            },
            "stripes": {
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "zebra",
              "type": "string"
            }
          },
          "required": [
            "type",
            "stripes"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "angle_deg": {
              "description": "The stored Draft threshold is in degrees.",
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "pull": {
              "description": "Normalised pull direction.",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": {
              "const": "draft",
              "type": "string"
            }
          },
          "required": [
            "type",
            "pull",
            "angle_deg"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "angle_deg": {
              "description": "Overhang limit in degrees from vertical.",
              "format": "double",
              "type": "number"
            },
            "angle_tolerance_deg": {
              "default": 0.0,
              "description": "Additional degrees allowed above the overhang limit.",
              "format": "double",
              "type": "number"
            },
            "direction": {
              "description": "Normalised build direction.",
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
            "type": {
              "const": "overhang",
              "type": "string"
            }
          },
          "required": [
            "type",
            "direction",
            "angle_deg",
            "angle_tolerance_deg"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "environment",
              "type": "string"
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
            "direction": {
              "description": "Normalised direction from which the tool approaches.",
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
            "type": {
              "const": "accessibility",
              "type": "string"
            }
          },
          "required": [
            "type",
            "direction"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "radius_mm": {
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "curvature",
              "type": "string"
            }
          },
          "required": [
            "type",
            "radius_mm"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "edge_margin_mm": {
              "default": 0.0,
              "description": "Margin (mm) around sharp convex edges excluded from thin-wall counts and shading.",
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "focus": {
              "default": false,
              "description": "Focus mode: show in-range faces in body shading and colour only out-of-range regions.",
              "type": "boolean"
            },
            "max_mm": {
              "description": "The thickest wall wanted, if one is.",
              "format": "double",
              "type": [
                "number",
                "null"
              ]
            },
            "method": {
              "$ref": "#/$defs/ThicknessMethod",
              "default": "ray",
              "description": "Measurement method (`ray` or `ball`)."
            },
            "min_mm": {
              "description": "The thinnest wall wanted.",
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "thickness",
              "type": "string"
            }
          },
          "required": [
            "type",
            "min_mm",
            "max_mm",
            "method",
            "focus",
            "edge_margin_mm"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "edge_count": {
              "description": "Number of persistent seam records currently shaded.",
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "continuity",
              "type": "string"
            }
          },
          "required": [
            "type",
            "edge_count"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "hatch": {
              "type": "boolean"
            },
            "normal": {
              "description": "Normalised world-space plane normal.",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "origin_mm": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": {
              "const": "section",
              "type": "string"
            }
          },
          "required": [
            "type",
            "origin_mm",
            "normal",
            "hatch"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "hidden": {
              "description": "Bodies and placements hidden now.",
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "type": {
              "const": "isolate",
              "type": "string"
            }
          },
          "required": [
            "type",
            "hidden"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "face_count": {
              "description": "Faces whose control nets are shown.",
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "control_net",
              "type": "string"
            }
          },
          "required": [
            "type",
            "face_count"
          ],
          "type": "object"
        }
      ]
    },
    "ThicknessMethod": {
      "description": "How Thickness Analysis measures wall thickness behind each face point.",
      "oneOf": [
        {
          "const": "ray",
          "description": "Ray along the face's inward normal to the opposite face (default).",
          "type": "string"
        },
        {
          "const": "ball",
          "description": "Diameter of the largest inscribed sphere touching the face at the point (shrinking ball).",
          "type": "string"
        }
      ]
    },
    "ZebraLight": {
      "additionalProperties": false,
      "description": "The light of Zebra's isophotes.",
      "properties": {
        "direction": {
          "$ref": "#/$defs/AxisDir",
          "description": "The way to the light: X, Y, Z or a nonzero direction. A reply gives it normalised."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "direction"
      ],
      "type": "object"
    },
    "ZebraPattern": {
      "description": "What Zebra's stripes follow.",
      "oneOf": [
        {
          "const": "reflection",
          "description": "Light bars reflected to the viewer: the stripes move over the model as the view turns.",
          "type": "string"
        },
        {
          "const": "isophote",
          "description": "Equal angles between the surface and the `light`: the stripes stay where they are on the\nmodel as the view turns.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "continuity": {
      "items": {
        "$ref": "#/$defs/ContinuityDetail"
      },
      "type": "array"
    },
    "document_id": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "items": {
      "items": {
        "$ref": "#/$defs/StatusDetailItem"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "document_id",
    "items",
    "continuity"
  ],
  "title": "StatusDetails",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → current effect settings/detail capabilities and retained per-seam Continuity diagnostics, with current geometry validity; read-only, no evaluation
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "view.status_details",
  "label": "Viewport Status Details",
  "panel": "",
  "params": "no parameters → current effect settings/detail capabilities and retained per-seam Continuity diagnostics, with current geometry validity; read-only, no evaluation",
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | output: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
