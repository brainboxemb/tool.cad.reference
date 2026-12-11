{
  "referenceBackend": "solidcraft",
  "referenceCategory": "frame",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "frame.export_cope_dxf",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/frame.export_cope_dxf.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/frame.export_cope_dxf.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/frame.export_cope_dxf.json)

## Input JSON Schema

\`frame.export\_cope\_dxf\`: a retained cope as a 1:1 DXF template of the tube's outside.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` end ` | [` CopeEnd `](#input-json-schema-type-copeend) | Yes | start or end of the original ordered path. |  |
| ` member ` | ` string ` | Yes |  |  |
| ` path ` | ` string \| null ` | No | Optional DXF destination; without it the reply contains the drawing text. | default: ` null ` |
| ` seam ` | [` SeamAngle `](#input-json-schema-type-seamangle) \| ` null ` | No | Default 0: the end's section x. |  |
| ` tolerance ` | ` number \| null ` | No | Millimetres, independent of the design's display units: 0.001..1, default 0.01. | default: ` null `; minimum: ` 0.001 `; maximum: ` 1.0 `; format: ` "double" ` |


### Structure: ` seam `

- ` anyOf 1 ` — [` SeamAngle `](#input-json-schema-type-seamangle)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type CopeEnd

` string `

Which end of the original ordered member path a cope treats: required, never chosen by proximity. enum: ` ["start", "end"] `


#### Input JSON Schema type SeamAngle

` number ` \| ` string `

The seam's angle from the end's section x, right-handed about the inward axis: a number of radians, or an angle expression such as "30 deg".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "CopeEnd": {
      "description": "Which end of the original ordered member path a cope treats: required, never chosen by\nproximity.",
      "enum": [
        "start",
        "end"
      ],
      "type": "string"
    },
    "SeamAngle": {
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
      "description": "The seam's angle from the end's section x, right-handed about the inward axis: a number of radians, or an angle expression such as \"30 deg\"."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`frame.export_cope_dxf`: a retained cope as a 1:1 DXF template of the tube's outside.",
  "properties": {
    "end": {
      "$ref": "#/$defs/CopeEnd",
      "description": "start or end of the original ordered path."
    },
    "member": {
      "type": "string"
    },
    "path": {
      "default": null,
      "description": "Optional DXF destination; without it the reply contains the drawing text.",
      "type": [
        "string",
        "null"
      ]
    },
    "seam": {
      "anyOf": [
        {
          "$ref": "#/$defs/SeamAngle"
        },
        {
          "type": "null"
        }
      ],
      "description": "Default 0: the end's section x."
    },
    "tolerance": {
      "default": null,
      "description": "Millimetres, independent of the design's display units: 0.001..1, default 0.01.",
      "format": "double",
      "maximum": 1.0,
      "minimum": 0.001,
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "member",
    "end"
  ],
  "title": "CopeDxfParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The reply of \`frame.export\_cope\_dxf\`: the physical datum, the profile and the drawing metadata.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` array ` of (` number `) | Yes | Positive axial direction into the surviving stock, in that component. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` circumference ` | ` number ` | Yes |  | format: ` "double" ` |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` end ` | ` string ` | Yes |  |  |
| ` max_segments ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` member ` | ` string ` | Yes |  |  |
| ` origin ` | ` array ` of (` number `) | Yes | Original endpoint in the member component's coordinates. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` outer_diameter ` | ` number ` | Yes |  | format: ` "double" ` |
| ` profile ` | ` array ` of (` array ` of (` number `)) | Yes | Open profile, from x=0 to x=circumference; the two seam copies have equal stations. |  |
| ` scale ` | ` number ` | Yes |  | format: ` "double" ` |
| ` seam ` | ` number ` | Yes |  | format: ` "double" ` |
| ` seam_direction ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` segments ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` tolerance ` | ` number ` | Yes |  | format: ` "double" ` |
| ` units ` | ` string ` | Yes |  |  |
| ` wrap_direction ` | ` string ` | Yes |  |  |
| ` dxf ` | ` string \| null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` path ` | ` string \| null ` | No |  |  |


### Structure: ` axis `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` origin `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` profile `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` seam_direction `

- ` Array item ` — ` number `: format: ` "double" `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The reply of `frame.export_cope_dxf`: the physical datum, the profile and the drawing metadata.",
  "properties": {
    "axis": {
      "description": "Positive axial direction into the surviving stock, in that component.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "circumference": {
      "format": "double",
      "type": "number"
    },
    "component": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "dxf": {
      "type": [
        "string",
        "null"
      ]
    },
    "end": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "max_segments": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "member": {
      "type": "string"
    },
    "origin": {
      "description": "Original endpoint in the member component's coordinates.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "outer_diameter": {
      "format": "double",
      "type": "number"
    },
    "path": {
      "type": [
        "string",
        "null"
      ]
    },
    "profile": {
      "description": "Open profile, from x=0 to x=circumference; the two seam copies have equal stations.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "scale": {
      "format": "double",
      "type": "number"
    },
    "seam": {
      "format": "double",
      "type": "number"
    },
    "seam_direction": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "segments": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "tolerance": {
      "format": "double",
      "type": "number"
    },
    "units": {
      "type": "string"
    },
    "wrap_direction": {
      "type": "string"
    }
  },
  "required": [
    "member",
    "end",
    "units",
    "scale",
    "outer_diameter",
    "circumference",
    "seam",
    "origin",
    "component",
    "axis",
    "seam_direction",
    "wrap_direction",
    "tolerance",
    "segments",
    "max_segments",
    "profile"
  ],
  "title": "CopeDxfResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
member: retained round-tube member; end: start|end; seam?: angle expression (default 0, relative to terminal x); tolerance?: 0.001..1 mm (default 0.01, bounded flat/wrapped interpolation error); path?: DXF destination (scoped write, otherwise dxf text). 1:1 mm, outer circumference; positive station into surviving stock from original endpoint; right-hand wrap about that inward axis. Open profile with both seam copies; datum, member/end labels and 100 mm scale check. At most 65536 segments; increase tolerance if refused. Returns physical datum, profile and drawing metadata. Does not alter the design.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "dxf",
  "id": "frame.export_cope_dxf",
  "label": "Export Cope Template as DXF",
  "panel": "",
  "params": "member: retained round-tube member; end: start|end; seam?: angle expression (default 0, relative to terminal x); tolerance?: 0.001..1 mm (default 0.01, bounded flat/wrapped interpolation error); path?: DXF destination (scoped write, otherwise dxf text). 1:1 mm, outer circumference; positive station into surviving stock from original endpoint; right-hand wrap about that inward axis. Open profile with both seam copies; datum, member/end labels and 100 mm scale check. At most 65536 segments; increase tolerance if refused. Returns physical datum, profile and drawing metadata. Does not alter the design.",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/frame.export_cope_dxf.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/frame.export_cope_dxf.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/frame.export_cope_dxf.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/frame.export_cope_dxf.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/frame.export_cope_dxf.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
