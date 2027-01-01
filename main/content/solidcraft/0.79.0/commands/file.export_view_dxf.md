{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "file.export_view_dxf",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/file.export_view_dxf.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/file.export_view_dxf.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/file.export_view_dxf.json)

## Input JSON Schema

Draw the visible placed bodies and the shown sketches' profile curves from a camera as a 2D DXF drawing in mm: LINE and LWPOLYLINE entities on the VISIBLE and HIDDEN layers, sketch curves on SKETCH. No construction geometry, points, dimensions or constraints; finished sketches are hidden behind bodies and the active sketch is drawn on top; a perspective camera is projected onto the target plane; there is no viewport crop and no overlay. Writes the file when \`path\` is given, else returns the text.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` camera ` | [` Camera `](#input-json-schema-type-camera) | Yes | The camera to draw from, as \`ui.inspect\` gives it. Its yaw and roll must also be within ±1e6 and its pitch within ±π/2. |  |
| ` curves ` | ` enum ` | No | How curved edges are written: as short lines or, for visible circles and arcs, as CIRCLE and ARC. Default: lines. | default: ` "lines" `; enum: ` ["lines", "arcs"] ` |
| ` hidden ` | ` enum ` | No | Whether to draw the hidden lines (dashed) or leave them out. Default: omit. | default: ` "omit" `; enum: ` ["omit", "dashed"] ` |
| ` path ` | ` string ` | No | The \`.dxf\` file to write. Default: the reply carries the DXF text instead. | maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` section ` | ` array \| null ` | No | The planes the view is cut with, as Section Analysis cuts it: what lies on the normal side of any one is left out, and the cut faces' outlines are drawn (#22913). Default: the session's Section Analysis planes; \`\[\]\` draws the bodies whole. | maxItems: ` 6 ` |
| ` tangent_edges ` | ` boolean ` | No | Whether to draw the edges where two faces run smoothly into each other, as a flat face into a fillet. One that is also the outline is always drawn. Default: true. | default: ` true ` |
| ` tolerance ` | ` number ` | No | The chord tolerance for curves, in mm: 0.0001 to 1. Default: 0.01. | default: ` 0.01 `; minimum: ` 0.0001 `; maximum: ` 1.0 ` |
| ` zero ` | ` enum ` | No | Where the drawing's zero point is: the camera target or the model's origin. Default: target. | default: ` "target" `; enum: ` ["target", "origin"] ` |


### Structure: ` section `

- ` Array item ` — [` DxfSectionPlane `](#input-json-schema-type-dxfsectionplane)

### Referenced types

#### Input JSON Schema type Camera

` object `

A camera orbiting a target point, as the view commands give it back. Angles are in radians, about the design frame in \`frame\` when there is one, else about the up axis.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance ` | ` number ` | Yes | From the target to the eye, in mm. | exclusiveMinimum: ` 0 ` |
| ` pitch ` | ` number ` | Yes | Elevation above the ground plane, from -π/2 (looking up) to π/2 (looking down). |  |
| ` target ` | ` array ` of (` number `) | Yes | The point the camera looks at, in mm: \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` yaw ` | ` number ` | Yes | Turn about the up axis; 0 looks along +Y, from the front. |  |
| ` fov ` | ` number ` | No | Vertical field of view; 0 is orthographic. Default: 0. | default: ` 0.0 `; minimum: ` 0 `; exclusiveMaximum: ` 3.141592653589793 ` |
| ` frame ` | ` object \| null ` | No | The design's own frame the angles are in (#6455): \{front, top\}, two principal world axes at right angles, or null for none (the up axis). Every camera the view commands and \`ui.camera\` give back has it, null for none. Given to a command that takes this camera: omitted or null is the up axis, and a frame that is not two principal axes at right angles reads as none. |  |
| ` roll ` | ` number ` | No | Turn about the viewing direction; 0 keeps the up axis upright. Default: 0. | default: ` 0.0 ` |
| ` up ` | ` enum ` | No | The world's up axis. Default: z. | default: ` "z" `; enum: ` ["z", "y"] ` |


#### Input JSON Schema type DxfSectionPlane

` object `

One plane a view DXF is cut with (\[\`ExportViewDxfParams::section\`\]).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` normal ` | ` array ` of (` number `) | Yes | The side left out; any length but zero. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes | A point on the plane, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "Camera": {
      "description": "A camera orbiting a target point, as the view commands give it back. Angles are in radians, about the design frame in `frame` when there is one, else about the up axis.",
      "properties": {
        "distance": {
          "description": "From the target to the eye, in mm.",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "fov": {
          "default": 0.0,
          "description": "Vertical field of view; 0 is orthographic. Default: 0.",
          "exclusiveMaximum": 3.141592653589793,
          "minimum": 0,
          "type": "number"
        },
        "frame": {
          "description": "The design's own frame the angles are in (#6455): {front, top}, two principal world axes at right angles, or null for none (the up axis). Every camera the view commands and `ui.camera` give back has it, null for none. Given to a command that takes this camera: omitted or null is the up axis, and a frame that is not two principal axes at right angles reads as none.",
          "type": [
            "object",
            "null"
          ]
        },
        "pitch": {
          "description": "Elevation above the ground plane, from -π/2 (looking up) to π/2 (looking down).",
          "type": "number"
        },
        "roll": {
          "default": 0.0,
          "description": "Turn about the viewing direction; 0 keeps the up axis upright. Default: 0.",
          "type": "number"
        },
        "target": {
          "description": "The point the camera looks at, in mm: [x, y, z].",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "up": {
          "default": "z",
          "description": "The world's up axis. Default: z.",
          "enum": [
            "z",
            "y"
          ]
        },
        "yaw": {
          "description": "Turn about the up axis; 0 looks along +Y, from the front.",
          "type": "number"
        }
      },
      "required": [
        "target",
        "yaw",
        "pitch",
        "distance"
      ],
      "type": "object"
    },
    "DxfSectionPlane": {
      "additionalProperties": false,
      "description": "One plane a view DXF is cut with ([`ExportViewDxfParams::section`]).",
      "properties": {
        "normal": {
          "description": "The side left out; any length but zero.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "origin": {
          "description": "A point on the plane, in mm.",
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
        "origin",
        "normal"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Draw the visible placed bodies and the shown sketches' profile curves from a camera as a\n2D DXF drawing in mm: LINE and LWPOLYLINE entities on the VISIBLE and HIDDEN layers, sketch\ncurves on SKETCH. No construction geometry, points, dimensions or constraints; finished\nsketches are hidden behind bodies and the active sketch is drawn on top; a perspective\ncamera is projected onto the target plane; there is no viewport crop and no overlay. Writes\nthe file when `path` is given, else returns the text.",
  "properties": {
    "camera": {
      "$ref": "#/$defs/Camera",
      "description": "The camera to draw from, as `ui.inspect` gives it. Its yaw and roll must also be within\n±1e6 and its pitch within ±π/2."
    },
    "curves": {
      "default": "lines",
      "description": "How curved edges are written: as short lines or, for visible circles and arcs, as CIRCLE\nand ARC. Default: lines.",
      "enum": [
        "lines",
        "arcs"
      ]
    },
    "hidden": {
      "default": "omit",
      "description": "Whether to draw the hidden lines (dashed) or leave them out. Default: omit.",
      "enum": [
        "omit",
        "dashed"
      ]
    },
    "path": {
      "description": "The `.dxf` file to write. Default: the reply carries the DXF text instead.",
      "maxLength": 4095,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "section": {
      "description": "The planes the view is cut with, as Section Analysis cuts it: what lies on the normal side\nof any one is left out, and the cut faces' outlines are drawn (#22913). Default: the\nsession's Section Analysis planes; `[]` draws the bodies whole.",
      "items": {
        "$ref": "#/$defs/DxfSectionPlane"
      },
      "maxItems": 6,
      "type": [
        "array",
        "null"
      ]
    },
    "tangent_edges": {
      "default": true,
      "description": "Whether to draw the edges where two faces run smoothly into each other, as a flat face into\na fillet. One that is also the outline is always drawn. Default: true.",
      "type": "boolean"
    },
    "tolerance": {
      "default": 0.01,
      "description": "The chord tolerance for curves, in mm: 0.0001 to 1. Default: 0.01.",
      "maximum": 1.0,
      "minimum": 0.0001,
      "type": "number"
    },
    "zero": {
      "default": "target",
      "description": "Where the drawing's zero point is: the camera target or the model's origin. Default: target.",
      "enum": [
        "target",
        "origin"
      ]
    }
  },
  "required": [
    "camera"
  ],
  "title": "ExportViewDxfParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.export\_view\_dxf\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` hidden ` | ` integer ` | Yes | The hidden lines drawn: always 0 unless \`hidden\` is dashed. | minimum: ` 0 `; format: ` "uint" ` |
| ` projection ` | [` DxfProjection `](#output-json-schema-type-dxfprojection) | Yes |  |  |
| ` sketch ` | ` integer ` | Yes | The entities drawn on the SKETCH layer. | minimum: ` 0 `; format: ` "uint" ` |
| ` stats ` | [` ViewDxfStats `](#output-json-schema-type-viewdxfstats) | Yes |  |  |
| ` tolerance ` | ` number ` | Yes | The chord tolerance used, in mm. | format: ` "double" ` |
| ` units ` | [` DxfUnits `](#output-json-schema-type-dxfunits) | Yes |  |  |
| ` visible ` | ` integer ` | Yes | The lines found visible, before neighbouring ones are joined into polylines. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type DxfProjection

` string `

How the drawing is projected. enum: ` ["perspective", "orthographic"] `


#### Output JSON Schema type DxfUnits

` string `

The drawing's unit. enum: ` ["mm"] `


#### Output JSON Schema type ViewDxfStats

` object `

What the export measured while it ran.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes | The placed bodies drawn. | minimum: ` 0 `; format: ` "uint" ` |
| ` mesh_bytes ` | ` integer ` | Yes | The memory the meshes take, in bytes. | minimum: ` 0 `; format: ` "uint" ` |
| ` occlusion_ms ` | ` number ` | Yes | The time for the hidden-line test, in ms. | format: ` "double" ` |
| ` occlusion_work ` | ` integer ` | Yes | The work the hidden-line test took. | minimum: ` 0 `; format: ` "uint" ` |
| ` prepare_ms ` | ` number ` | Yes | The time to mesh the bodies, in ms. | format: ` "double" ` |
| ` projection_ms ` | ` number ` | Yes | The time to project them, in ms. | format: ` "double" ` |
| ` segments ` | ` integer ` | Yes | The projected edge segments. | minimum: ` 0 `; format: ` "uint" ` |
| ` shared_meshes ` | ` integer ` | Yes | The distinct meshes among them (placements that share geometry share a mesh). | minimum: ` 0 `; format: ` "uint" ` |
| ` triangles ` | ` integer ` | Yes | The triangles of those meshes. | minimum: ` 0 `; format: ` "uint" ` |
| ` worker_limit ` | ` integer ` | Yes | The most worker threads the meshing used. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "DxfProjection": {
      "description": "How the drawing is projected.",
      "enum": [
        "perspective",
        "orthographic"
      ],
      "type": "string"
    },
    "DxfUnits": {
      "description": "The drawing's unit.",
      "enum": [
        "mm"
      ],
      "type": "string"
    },
    "ViewDxfStats": {
      "description": "What the export measured while it ran.",
      "properties": {
        "bodies": {
          "description": "The placed bodies drawn.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "mesh_bytes": {
          "description": "The memory the meshes take, in bytes.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "occlusion_ms": {
          "description": "The time for the hidden-line test, in ms.",
          "format": "double",
          "type": "number"
        },
        "occlusion_work": {
          "description": "The work the hidden-line test took.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "prepare_ms": {
          "description": "The time to mesh the bodies, in ms.",
          "format": "double",
          "type": "number"
        },
        "projection_ms": {
          "description": "The time to project them, in ms.",
          "format": "double",
          "type": "number"
        },
        "segments": {
          "description": "The projected edge segments.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "shared_meshes": {
          "description": "The distinct meshes among them (placements that share geometry share a mesh).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "triangles": {
          "description": "The triangles of those meshes.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "worker_limit": {
          "description": "The most worker threads the meshing used.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "bodies",
        "shared_meshes",
        "triangles",
        "mesh_bytes",
        "worker_limit",
        "segments",
        "occlusion_work",
        "prepare_ms",
        "projection_ms",
        "occlusion_ms"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "description": "With `path`: the file written.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "description": "The path the drawing was written to, as given.",
          "type": "string"
        }
      },
      "required": [
        "path"
      ],
      "type": "object"
    },
    {
      "description": "Without `path`: the DXF text.",
      "properties": {
        "dxf": {
          "description": "The drawing, as DXF text.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "dxf"
      ],
      "type": "object"
    }
  ],
  "description": "What `file.export_view_dxf` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "hidden": {
      "description": "The hidden lines drawn: always 0 unless `hidden` is dashed.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "projection": {
      "$ref": "#/$defs/DxfProjection"
    },
    "sketch": {
      "description": "The entities drawn on the SKETCH layer.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "stats": {
      "$ref": "#/$defs/ViewDxfStats"
    },
    "tolerance": {
      "description": "The chord tolerance used, in mm.",
      "format": "double",
      "type": "number"
    },
    "units": {
      "$ref": "#/$defs/DxfUnits"
    },
    "visible": {
      "description": "The lines found visible, before neighbouring ones are joined into polylines.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "visible",
    "hidden",
    "sketch",
    "units",
    "tolerance",
    "projection",
    "stats"
  ],
  "title": "ViewDxfResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
camera: Camera (current view); hidden?: omit|dashed (default omit); tolerance?: 0.0001..1 mm (curve chord tolerance, default 0.01); curves?: lines|arcs (lines, default, writes the short lines the view is built from; arcs writes visible circles and arcs as CIRCLE and ARC); tangent_edges?: bool (default true; false leaves out the edges where two faces run smoothly into each other, as a flat face into a fillet; one that is also the outline stays); zero?: target|origin (where the drawing's 0,0 is: the camera target, default, or the model origin as seen from the camera); section?: [{origin, normal}] (up to 6 planes the view is cut with, the normal side left out, the cut faces' outlines drawn; default the session's Section Analysis, [] draws bodies whole); path?: .dxf file (else returns dxf text). Visible placed bodies and shown sketches' profile curves (no construction geometry, points, dimensions or constraints); 2D LINE/LWPOLYLINE entities on VISIBLE/HIDDEN layers (sketch curves on SKETCH), mm; finished sketches are hidden behind bodies, the active sketch is drawn on top; perspective projected onto the camera target plane; no viewport crop or overlays.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.export_view_dxf",
  "label": "Export Current View as DXF",
  "panel": "",
  "params": "camera: Camera (current view); hidden?: omit|dashed (default omit); tolerance?: 0.0001..1 mm (curve chord tolerance, default 0.01); curves?: lines|arcs (lines, default, writes the short lines the view is built from; arcs writes visible circles and arcs as CIRCLE and ARC); tangent_edges?: bool (default true; false leaves out the edges where two faces run smoothly into each other, as a flat face into a fillet; one that is also the outline stays); zero?: target|origin (where the drawing's 0,0 is: the camera target, default, or the model origin as seen from the camera); section?: [{origin, normal}] (up to 6 planes the view is cut with, the normal side left out, the cut faces' outlines drawn; default the session's Section Analysis, [] draws bodies whole); path?: .dxf file (else returns dxf text). Visible placed bodies and shown sketches' profile curves (no construction geometry, points, dimensions or constraints); 2D LINE/LWPOLYLINE entities on VISIBLE/HIDDEN layers (sketch curves on SKETCH), mm; finished sketches are hidden behind bodies, the active sketch is drawn on top; perspective projected onto the camera target plane; no viewport crop or overlays.",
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
| 0.74.0 | metadata changed | input: modified |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
