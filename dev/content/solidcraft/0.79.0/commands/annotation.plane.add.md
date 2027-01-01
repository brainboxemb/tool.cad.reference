{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "annotation.plane.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/annotation.plane.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/annotation.plane.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/annotation.plane.add.json)

## Input JSON Schema

What \`annotation.plane.add\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` on ` | [` PlaneOnParam `](#input-json-schema-type-planeonparam) | Yes |  |  |
| ` component ` | ` integer ` | No | The component it belongs to (default 0, the design's root). | default: ` 0 `; minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string \| null ` | No | Its name (default: what it lies on, such as "Front" or "XY"). | default: ` null ` |
| ` offset_mm ` | ` number ` | No | How far along its normal from what it lies on, in mm (default 0). | default: ` 0.0 `; format: ` "double" ` |


### Referenced types

#### Input JSON Schema type DrawingDimensionFace

` array ` of (` number `) \| ` object `

A face: a point on it \[x, y, z\] in the design's frame, or \{point\} or \{body, index\} (its index among the body's faces as the model lists them), with path? as an edge's.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type PlaneOnParam

` object ` \| ` object ` \| ` object `

What an annotation plane lies on: \`\{plane: "XY"\}\` (an origin plane, XY, XZ or YZ, or a construction plane by name), \`\{view: "front"\}\` (a fixed plane square to a standard view: front, back, top, bottom, right or left, through the origin), or \`\{face\}\` (a planar face by persistent name, which the plane follows), each moved \`offset\_mm\` along its normal.

- ` oneOf 1 ` — ` object `
    - ` plane ` — ` string ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` view ` — ` string ` (required in this object)
- ` oneOf 3 ` — ` object `
    - ` face ` — [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) (required in this object)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingDimensionFace": {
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
          "type": "object"
        }
      ],
      "description": "A face: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's faces as the model lists them), with path? as an edge's."
    },
    "PlaneOnParam": {
      "description": "What an annotation plane lies on: `{plane: \"XY\"}` (an origin plane, XY, XZ or YZ, or a\nconstruction plane by name), `{view: \"front\"}` (a fixed plane square to a standard view:\nfront, back, top, bottom, right or left, through the origin), or `{face}` (a planar face by\npersistent name, which the plane follows), each moved `offset_mm` along its normal.",
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "plane": {
              "type": "string"
            }
          },
          "required": [
            "plane"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "view": {
              "type": "string"
            }
          },
          "required": [
            "view"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "face": {
              "$ref": "#/$defs/DrawingDimensionFace"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `annotation.plane.add` takes.",
  "properties": {
    "component": {
      "default": 0,
      "description": "The component it belongs to (default 0, the design's root).",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "default": null,
      "description": "Its name (default: what it lies on, such as \"Front\" or \"XY\").",
      "type": [
        "string",
        "null"
      ]
    },
    "offset_mm": {
      "default": 0.0,
      "description": "How far along its normal from what it lies on, in mm (default 0).",
      "format": "double",
      "type": "number"
    },
    "on": {
      "$ref": "#/$defs/PlaneOnParam"
    }
  },
  "required": [
    "on"
  ],
  "title": "PlaneAddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

One annotation plane, as the list and the add command give it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` datums ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` dimensions ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` frames ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` hidden ` | ` boolean ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` on ` | ` not specified ` | Yes | What it lies on, as saved. |  |
| ` plane ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` status ` | ` string ` | Yes | \`ok\` or \`lost\` (its face or named plane is gone; it stays where it was last found). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` why ` | ` string \| null ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "One annotation plane, as the list and the add command give it.",
  "properties": {
    "component": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "datums": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "dimensions": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "frames": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "hidden": {
      "type": "boolean"
    },
    "name": {
      "type": "string"
    },
    "on": {
      "description": "What it lies on, as saved."
    },
    "plane": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "status": {
      "description": "`ok` or `lost` (its face or named plane is gone; it stays where it was last found).",
      "type": "string"
    },
    "why": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "plane",
    "component",
    "name",
    "on",
    "status",
    "frames",
    "datums",
    "dimensions",
    "hidden"
  ],
  "title": "PlaneResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component?: id (default 0, the root); name?; on: {plane: "XY"|"XZ"|"YZ"|a construction plane's name} | {view: front|back|top|bottom|right|left} (a fixed plane square to that view, through the origin, Z up) | {face: a planar face} (by persistent name; the plane follows it); offset_mm? along its normal → the plane. A Browser item, not a timeline feature: it never rebuilds anything. One undo step.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "plane",
  "id": "annotation.plane.add",
  "label": "Add Annotation Plane",
  "panel": "",
  "params": "component?: id (default 0, the root); name?; on: {plane: \"XY\"|\"XZ\"|\"YZ\"|a construction plane's name} | {view: front|back|top|bottom|right|left} (a fixed plane square to that view, through the origin, Z up) | {face: a planar face} (by persistent name; the plane follows it); offset_mm? along its normal → the plane. A Browser item, not a timeline feature: it never rebuilds anything. One undo step.",
  "ribbon": [
    {
      "group": "Plane",
      "in_menu": false,
      "label": "Plane",
      "tab": "Annotate"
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
