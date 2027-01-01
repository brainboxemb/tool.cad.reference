{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "surface.loft.handles",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/surface.loft.handles.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/surface.loft.handles.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/surface.loft.handles.json)

## Input JSON Schema

\`solid.loft.handles\` and \`surface.loft.handles\`: what the app draws to edit a loft's shape, for an existing loft of the query's kind or for the loft its command would make.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` object \| null ` | No | A point of one section: the reply then proposes a new connector through it, where the loft's skin pairs that point. | default: ` null ` |
| ` feature ` | ` string \| null ` | No | An existing loft of the query's kind, by name (instead of \`params\`). | default: ` null ` |
| ` params ` | ` object \| null ` | No | The loft command's own parameters, as its window's preview has them (instead of \`feature\`). | default: ` null ` |


### Structure: ` at `

- ` curve ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 256 `
- ` fraction ` — ` number ` (required in this object): minimum: ` 0 `; maximum: ` 1 `
- ` section ` — ` integer ` (required in this object): minimum: ` 0 `; maximum: ` 49 `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`solid.loft.handles` and `surface.loft.handles`: what the app draws to edit a loft's shape,\nfor an existing loft of the query's kind or for the loft its command would make.",
  "properties": {
    "at": {
      "additionalProperties": false,
      "default": null,
      "description": "A point of one section: the reply then proposes a new connector through it, where the\nloft's skin pairs that point.",
      "properties": {
        "curve": {
          "maxLength": 256,
          "minLength": 1,
          "type": "string"
        },
        "fraction": {
          "maximum": 1,
          "minimum": 0,
          "type": "number"
        },
        "section": {
          "maximum": 49,
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "section",
        "curve",
        "fraction"
      ],
      "type": [
        "object",
        "null"
      ]
    },
    "feature": {
      "default": null,
      "description": "An existing loft of the query's kind, by name (instead of `params`).",
      "type": [
        "string",
        "null"
      ]
    },
    "params": {
      "default": null,
      "description": "The loft command's own parameters, as its window's preview has them (instead of\n`feature`).",
      "type": [
        "object",
        "null"
      ]
    }
  },
  "title": "LoftHandlesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The reply of \`solid.loft.handles\` and \`surface.loft.handles\` (\[\`solidcraft\_doc::LoftHandles\`\]): points and directions where the viewport draws them, through the placement the loft's component is shown at.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` connectors ` | ` array ` of ([` LoftHandleConnector `](#output-json-schema-type-lofthandleconnector)) | Yes | Every connector the loft shows. |  |
| ` ends ` | ` array ` of ([` LoftHandleEnd `](#output-json-schema-type-lofthandleend)) | Yes | The first section's arrows, then the last's. |  |
| ` problems ` | ` array ` of (` string `) | Yes | Why connectors are missing, if any are. |  |
| ` proposed ` | [` LoftHandleConnector `](#output-json-schema-type-lofthandleconnector) \| ` null ` | Yes | A new connector through the point \`at\` asked for: its point on every section where the loft's skin pairs that point. |  |
| ` sections ` | ` array ` of ([` LoftHandleSection `](#output-json-schema-type-lofthandlesection)) | Yes | Each section's outline, in order. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` connectors `

- ` Array item ` — [` LoftHandleConnector `](#output-json-schema-type-lofthandleconnector)

### Structure: ` ends `

- ` Array item ` — [` LoftHandleEnd `](#output-json-schema-type-lofthandleend)

### Structure: ` problems `

- ` Array item ` — ` string `

### Structure: ` proposed `

- ` anyOf 1 ` — [` LoftHandleConnector `](#output-json-schema-type-lofthandleconnector)
- ` anyOf 2 ` — ` null `

### Structure: ` sections `

- ` Array item ` — [` LoftHandleSection `](#output-json-schema-type-lofthandlesection)

### Referenced types

#### Output JSON Schema type LoftHandleConnector

` object `

A connector the loft shows.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` places ` | ` array ` of (` number `) | Yes | Each point's place along its section's outline, in the outline's \`lengths\`. |  |
| ` points ` | ` array ` of ([` LoftHandlePoint `](#output-json-schema-type-lofthandlepoint)) | Yes | Its point on every section, in order. |  |
| ` stored ` | ` integer \| null ` | Yes | Its place in the loft's \`connectors\`; \`null\` for a pair of vertices the loft pairs by itself. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LoftHandleEnd

` object `

The arrows at the first or the last section.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | ` number ` | Yes | The end's angle as stored, degrees (0 when none). | format: ` "double" ` |
| ` angle_refused ` | ` string \| null ` | Yes | Why this end takes no angle; \`null\` where it takes one. |  |
| ` direction ` | ` array \| null ` | Yes | The unit direction the strength arrow stands in at angle 0: \`leaving\`, else the section plane's normal turned towards the other end. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` foot ` | [` LoftHandlePoint `](#output-json-schema-type-lofthandlepoint) | Yes | On the section: the middle of its first curve as the loft takes it. |  |
| ` leaving ` | ` array \| null ` | Yes | The unit direction the loft without end conditions leaves the section in, into the loft. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` normal ` | ` array \| null ` | Yes | The section plane's unit normal towards the loft (\`null\` off a plane). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` outward ` | ` array \| null ` | Yes | The section's unit outward normal in its plane (\`null\` off a plane). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` side ` | ` array \| null ` | Yes | The unit direction square to \`direction\` that a positive angle turns the strength arrow towards. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` speed ` | ` number \| null ` | Yes | The length of its derivative across the sections. | format: ` "double" ` |
| ` strength ` | ` number ` | Yes | The end's strength as stored (1 when none). | format: ` "double" ` |
| ` strength_refused ` | ` string \| null ` | Yes | Why this end takes no strength; \`null\` where it takes one. |  |
| ` tangent ` | ` array \| null ` | Yes | The section's unit tangent. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LoftHandleLabel

` object `

A point as a point of one sketch curve.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curve ` | ` string ` | Yes | The sketch curve's id. |  |
| ` fraction ` | ` number ` | Yes | The fraction of its own parameter in its drawn direction, 0 to 1. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LoftHandlePoint

` object `

A point of a loft section: where it is, the sketch curve it lies on (\`null\` where its segment lies on no one curve) and the fraction of that curve's parameter there; at a joint between two curves, the point as the start of the curve that follows, and \`before\` as the end of the curve before it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The point, mm, where the viewport draws it (through the loft's component placement). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` curve ` | ` string \| null ` | Yes | The id of the sketch curve it lies on. |  |
| ` fraction ` | ` number ` | Yes | The fraction of that curve's own parameter in its drawn direction, 0 to 1 (0 with no curve). | format: ` "double" ` |
| ` before ` | [` LoftHandleLabel `](#output-json-schema-type-lofthandlelabel) \| ` null ` | No | At a joint between two curves, the same point on the curve before it in the section's order; left out elsewhere. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LoftHandleSection

` object `

A section's outline as a polyline.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` closed ` | ` boolean ` | Yes | Whether the outline closes (its last point is its first). |  |
| ` lengths ` | ` array ` of (` number `) | Yes | The length along the outline at each of its points, mm, from 0 at the first: a dot's place along the outline is in these units. |  |
| ` outline ` | ` array ` of ([` LoftHandlePoint `](#output-json-schema-type-lofthandlepoint)) | Yes | Its points, each placed on its curve. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "LoftHandleConnector": {
      "description": "A connector the loft shows.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "places": {
          "description": "Each point's place along its section's outline, in the outline's `lengths`.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        },
        "points": {
          "description": "Its point on every section, in order.",
          "items": {
            "$ref": "#/$defs/LoftHandlePoint"
          },
          "type": "array"
        },
        "stored": {
          "description": "Its place in the loft's `connectors`; `null` for a pair of vertices the loft pairs by\nitself.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "stored",
        "points",
        "places"
      ],
      "type": "object"
    },
    "LoftHandleEnd": {
      "description": "The arrows at the first or the last section.",
      "properties": {
        "angle": {
          "description": "The end's angle as stored, degrees (0 when none).",
          "format": "double",
          "type": "number"
        },
        "angle_refused": {
          "description": "Why this end takes no angle; `null` where it takes one.",
          "type": [
            "string",
            "null"
          ]
        },
        "direction": {
          "description": "The unit direction the strength arrow stands in at angle 0: `leaving`, else the section\nplane's normal turned towards the other end.",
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
        "foot": {
          "$ref": "#/$defs/LoftHandlePoint",
          "description": "On the section: the middle of its first curve as the loft takes it."
        },
        "leaving": {
          "description": "The unit direction the loft without end conditions leaves the section in, into the loft.",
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
        "normal": {
          "description": "The section plane's unit normal towards the loft (`null` off a plane).",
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
        "outward": {
          "description": "The section's unit outward normal in its plane (`null` off a plane).",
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
        "side": {
          "description": "The unit direction square to `direction` that a positive angle turns the strength arrow\ntowards.",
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
        "speed": {
          "description": "The length of its derivative across the sections.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "strength": {
          "description": "The end's strength as stored (1 when none).",
          "format": "double",
          "type": "number"
        },
        "strength_refused": {
          "description": "Why this end takes no strength; `null` where it takes one.",
          "type": [
            "string",
            "null"
          ]
        },
        "tangent": {
          "description": "The section's unit tangent.",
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
        }
      },
      "required": [
        "foot",
        "leaving",
        "speed",
        "tangent",
        "normal",
        "outward",
        "angle",
        "strength",
        "angle_refused",
        "strength_refused",
        "direction",
        "side"
      ],
      "type": "object"
    },
    "LoftHandleLabel": {
      "description": "A point as a point of one sketch curve.",
      "properties": {
        "curve": {
          "description": "The sketch curve's id.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fraction": {
          "description": "The fraction of its own parameter in its drawn direction, 0 to 1.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "curve",
        "fraction"
      ],
      "type": "object"
    },
    "LoftHandlePoint": {
      "description": "A point of a loft section: where it is, the sketch curve it lies on (`null` where its segment\nlies on no one curve) and the fraction of that curve's parameter there; at a joint between two\ncurves, the point as the start of the curve that follows, and `before` as the end of the curve\nbefore it.",
      "properties": {
        "at": {
          "description": "The point, mm, where the viewport draws it (through the loft's component placement).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "before": {
          "anyOf": [
            {
              "$ref": "#/$defs/LoftHandleLabel"
            },
            {
              "type": "null"
            }
          ],
          "description": "At a joint between two curves, the same point on the curve before it in the section's\norder; left out elsewhere."
        },
        "curve": {
          "description": "The id of the sketch curve it lies on.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fraction": {
          "description": "The fraction of that curve's own parameter in its drawn direction, 0 to 1 (0 with no\ncurve).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "at",
        "curve",
        "fraction"
      ],
      "type": "object"
    },
    "LoftHandleSection": {
      "description": "A section's outline as a polyline.",
      "properties": {
        "closed": {
          "description": "Whether the outline closes (its last point is its first).",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "lengths": {
          "description": "The length along the outline at each of its points, mm, from 0 at the first: a dot's\nplace along the outline is in these units.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        },
        "outline": {
          "description": "Its points, each placed on its curve.",
          "items": {
            "$ref": "#/$defs/LoftHandlePoint"
          },
          "type": "array"
        }
      },
      "required": [
        "outline",
        "lengths",
        "closed"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The reply of `solid.loft.handles` and `surface.loft.handles` ([`solidcraft_doc::LoftHandles`]):\npoints and directions where the viewport draws them, through the placement the loft's\ncomponent is shown at.",
  "properties": {
    "connectors": {
      "description": "Every connector the loft shows.",
      "items": {
        "$ref": "#/$defs/LoftHandleConnector"
      },
      "type": "array"
    },
    "ends": {
      "description": "The first section's arrows, then the last's.",
      "items": {
        "$ref": "#/$defs/LoftHandleEnd"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "problems": {
      "description": "Why connectors are missing, if any are.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "proposed": {
      "anyOf": [
        {
          "$ref": "#/$defs/LoftHandleConnector"
        },
        {
          "type": "null"
        }
      ],
      "description": "A new connector through the point `at` asked for: its point on every section where the\nloft's skin pairs that point."
    },
    "sections": {
      "description": "Each section's outline, in order.",
      "items": {
        "$ref": "#/$defs/LoftHandleSection"
      },
      "type": "array"
    }
  },
  "required": [
    "sections",
    "connectors",
    "ends",
    "proposed",
    "problems"
  ],
  "title": "LoftHandles",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature?: name (an existing surface loft) | params?: {…} (surface.loft's own parameters, as its window's preview has them): the loft's connector dots and end arrows → sections: [{outline: [{at: [x,y,z], curve, fraction, before?: {curve, fraction} (at a joint between two curves: the same point as the end of the curve before; curve and fraction are the start of the one after)}], lengths: [mm along the outline at each point], closed}]; connectors: [{stored: index | null (a vertex pair the loft finds by itself), points: [{at, curve, fraction}] (one a section), places: [each point's place along its outline, in its lengths]}]; ends: [{foot: {at, curve, fraction}, leaving, speed, tangent, normal, outward (null where the kernel gives none), angle, strength, angle_refused, strength_refused (null, or why that end takes none), direction (the strength arrow's unit direction at angle 0), side (the unit direction a positive angle turns it towards)}] (the first section's, then the last's); proposed: {stored: null, points, places} | null; at?: {section, curve, fraction} (a point of one section: the reply's proposed is a new connector through it, its point on every section where the loft's skin pairs that point); problems: [why connectors are missing]. Points and directions are where the viewport draws them (through the loft's component placement); a point's curve is a sketch curve id and fraction the fraction of that curve's own parameter, as a connector point stores it. Nothing is made or changed
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_loft",
  "id": "surface.loft.handles",
  "label": "Surface Loft Handles",
  "panel": "",
  "params": "feature?: name (an existing surface loft) | params?: {…} (surface.loft's own parameters, as its window's preview has them): the loft's connector dots and end arrows → sections: [{outline: [{at: [x,y,z], curve, fraction, before?: {curve, fraction} (at a joint between two curves: the same point as the end of the curve before; curve and fraction are the start of the one after)}], lengths: [mm along the outline at each point], closed}]; connectors: [{stored: index | null (a vertex pair the loft finds by itself), points: [{at, curve, fraction}] (one a section), places: [each point's place along its outline, in its lengths]}]; ends: [{foot: {at, curve, fraction}, leaving, speed, tangent, normal, outward (null where the kernel gives none), angle, strength, angle_refused, strength_refused (null, or why that end takes none), direction (the strength arrow's unit direction at angle 0), side (the unit direction a positive angle turns it towards)}] (the first section's, then the last's); proposed: {stored: null, points, places} | null; at?: {section, curve, fraction} (a point of one section: the reply's proposed is a new connector through it, its point on every section where the loft's skin pairs that point); problems: [why connectors are missing]. Points and directions are where the viewport draws them (through the loft's component placement); a point's curve is a sketch curve id and fraction the fraction of that curve's own parameter, as a connector point stores it. Nothing is made or changed",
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
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
