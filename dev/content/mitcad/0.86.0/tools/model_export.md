{
  "referenceBackend": "mitcad",
  "referenceCategory": "tools",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "model_export",
  "type": "reference",
  "url": "/mitcad/0.86.0/tools/model_export.html"
}

Tools · headless MCP

[Native JSON](../../../../mitcad/0.86.0/tools/model_export.json)

Export geometry to a new file inside the workspace. Defaults are metric. Files: an existing file is replaced only with overwrite: true (each file the export writes, checked before any is written). Bodies and mesh: optionally select bodies; refinement sets the mesh of STL, OBJ, 3MF, USDZ and URDF (low, medium by default, high, or \{"deviation": mm, "angle": radians\}; model\_reference \{"section": "Mesh refinement"\}). DXF: a sketch handle, or a sheet-metal body whose Flat Pattern is written, instead of bodies, unless drawing or cut\_sheet is given; cut\_sheet writes a cut sheet kept in the design (DXF or SVG at 1:1; model\_reference \{"section": "Cut sheets"\}). Drawings: PDF and SVG (and DXF with drawing) draw the bodies: views with hidden lines removed, overall dimensions, hole diameters, a hole table and a title block; drawing holds the export\_drawing options (sheet, orientation, scale, projection, views, section, hidden\_lines, ...; model\_reference \{"section": "Drawings"\}). 3MF for a slicer: plates writes the design's print plates (one\_file: every plate in one file, for Bambu Studio, OrcaSlicer, QIDI Studio and PrusaSlicer 2.9+; file\_per\_plate: a file per plate beside path, for Cura and older PrusaSlicer; model\_reference \{"section": "Print plates"\}), plate one of them, dialect the slicer whose settings go with the bodies (bambu\_studio, orcaslicer, qidi\_studio, prusaslicer, cura); on\_bed, center, drop, auto\_orient, bed\_face and spacing lay the pieces on the print bed (also STL and OBJ; model\_reference \{"section": "Print bed faces"\}), occurrences and whole pick placements. USDZ: animation writes a mechanism's motion as time-sampled placements (poses per occurrence or body, or a motion study; model\_reference \{"section": "Animated USDZ"\}). URDF: a ROS 2 package folder beside path (links, joints, an STL per body; package, effort, velocity; model\_reference \{"section": "URDF"\}). Result: the export command's (plates with each plate's path, origin, bed and warnings, and files).

## MCP inputSchema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document ` | ` string ` | Yes | Explicit document handle returned by document\_create or document\_open | minLength: ` 1 `; maxLength: ` 256 ` |
| ` format ` | ` string ` | Yes |  | enum: ` ["step", "iges", "brep", "stl", "obj", "3mf", "usdz", "urdf", "dxf", "pdf", "svg"] ` |
| ` path ` | ` string ` | Yes | Path within the configured workspace | minLength: ` 1 `; maxLength: ` 4096 ` |
| ` animation ` | ` object ` | No | USDZ: a mechanism's motion as time-sampled placements of the occurrences and bodies; the meshes and materials are written once and the design does not change. Either tracks (poses given, one per frame) or study (a saved motion study's placements). model\_reference \{"section": "Animated USDZ"\} |  |
| ` auto_orient ` | ` boolean ` | No | On the print bed: a piece without a usable print bed face turned onto the face the automatic orientation finds | default: ` true ` |
| ` bed_face ` | ` object \| array ` | No | On the print bed: the print bed face that turns the piece it is in, \{"body": "F2.b0", "occurrence": "Arm:1"\} (occurrence "" or left out for the design itself), or a list of them, one per piece |  |
| ` bodies ` | ` array ` of (` string `) | No | Optional body identities, for example F7.b0 |  |
| ` center ` | ` boolean ` | No | On the print bed: each piece's middle over the plate's centre; a 3MF with a dialect without on\_bed: the whole build's middle over it (false keeps the design's X and Y) | default: ` true ` |
| ` construction ` | ` boolean ` | No | With sketch: also write its construction curves and center lines, on the layer construction (left out by default) | default: ` false ` |
| ` cut_sheet ` | ` string ` | No | A cut sheet kept in the design (its id like D2, or its name) written as DXF or SVG: its parts' outlines at 1:1 on the layers CUT\_OUTER and CUT\_INNER | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` dialect ` | ` string ` | No | 3MF: the slicer whose print settings go with the bodies (model\_reference \{"section": "Print profiles"\}) | enum: ` ["bambu_studio", "orcaslicer", "qidi_studio", "prusaslicer", "cura"] ` |
| ` drawing ` | ` object ` | No | Drawing options (export\_drawing without cmd, path and bodies), for example \{"sheet": "A3", "views": \["front", "top", "right", "iso"\], "hidden\_lines": true\} |  |
| ` drop ` | ` boolean ` | No | On the print bed: each piece's lowest point on the bed | default: ` true ` |
| ` flat_pattern ` | ` string ` | No | Sheet-metal body identity for a Flat Pattern DXF, for example F3.b0 | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` labels ` | ` boolean ` | No | With cut\_sheet: each part's name as text on the layer LABEL | default: ` false ` |
| ` occurrence ` | ` string ` | No | Only the placements by this occurrence ("O1/O4" or "Arm:1/Pin:2") | maxLength: ` 1024 ` |
| ` occurrences ` | ` object ` | No | 3MF: per body (uid or name), the occurrences whose placements are written, e.g. \{"F2.b0": \["Nuts:1"\]\} ("" the design itself; \[\] all of them) |  |
| ` on_bed ` | ` boolean ` | No | 3MF, STL, OBJ: the bodies on the print bed by their print bed faces, centred on the plate (implied by plates and plate) | default: ` false ` |
| ` overwrite ` | ` boolean ` | No | Explicitly allow replacement of existing files: path, and the other files the export writes (an OBJ's .mtl, a drawing's further sheets, file\_per\_plate's plate files) | default: ` false ` |
| ` plate ` | ` string ` | No | 3MF: one print plate (its id like plate2, or its name) alone, in path, on the print bed | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` plates ` | ` string ` | No | 3MF: the design's print plates instead of bodies, on the print bed: one\_file every plate in path (Bambu Studio, OrcaSlicer, QIDI Studio, PrusaSlicer 2.9+), file\_per\_plate a file per plate beside path, '\<name\> - \<plate name\>.3mf' (Cura, older PrusaSlicer); no bodies, occurrence, occurrences, whole or bed\_face with it (model\_reference \{"section": "Print plates"\}) | enum: ` ["one_file", "file_per_plate"] ` |
| ` points ` | ` boolean ` | No | With sketch: also write its free-standing points (not curve ends or centres) as POINT entities on the layer POINTS, for example hole marks; false leaves them out | default: ` true ` |
| ` print_colors ` | ` boolean ` | No | USDZ: each placement in the colours of the filaments it prints with by height (the filament changes, set\_filament\_changes), as model\_render's print\_colors draws it, in place of the appearances; a 3MF for a slicer gets the changes themselves with dialect | default: ` false ` |
| ` refinement ` | ` string \| object ` | No | STL, OBJ, 3MF, USDZ: the mesh's tolerances, a preset (low, medium the default, high) or \{"deviation": mm, "angle": radians\} with optional face\_triangles (a face's most triangles, 0 none) and max\_edge (mm, a triangle's longest edge, 0 none); deviation or angle left out is medium's (0.03 mm, 15 degrees), e.g. \{"deviation": 0.03, "angle": 0.052\} for a small printed part | minLength: ` 1 `; maxLength: ` 16 ` |
| ` sketch ` | ` string ` | No | Sketch feature identity for DXF, or for IGES (its curves as wire geometry, in sketch coordinates), for example F2 | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` spacing ` | ` number ` | No | On the print bed: mm between neighbouring pieces beyond their brims (model\_reference \{"section": "Spacing beyond the brims"\}) | default: ` 5 `; minimum: ` 0 `; maximum: ` 1000 ` |
| ` whole ` | ` array ` of (` string `) | No | 3MF on the print bed: occurrences sent whole, each one object as assembled |  |


### Structure: ` animation `

- ` fps ` — ` number ` (required in this object): Frames per second (\> 0): the file's timeCodesPerSecond; minimum: ` 0 `
- ` frames ` — ` integer `: study: the number of frames from from to to (default one per step); minimum: ` 1 `; maximum: ` 100000 `
- ` from ` — ` number `: study: the first frame's step (default 0)
- ` space ` — ` string `: tracks: parent (an occurrence's placement in its parent occurrence, a body's motion in its component) or design (where it is in the design); default: ` "parent" `; enum: ` ["parent", "design"] `
- ` start ` — ` number `: The first frame's time code (default 0); the others follow one apart
- ` study ` — ` string `: A saved motion study's name: its keyed joints solved at each frame's step, as play\_study solves them; minLength: ` 1 `; maxLength: ` 1024 `
- ` times ` — ` array ` of (` number `): Each frame's time code, increasing (instead of start); minItems: ` 1 `; maxItems: ` 100000 `
    - ` Array item ` — ` number `
- ` to ` — ` number `: study: the last frame's step (default the study's steps)
- ` tracks ` — ` array ` of (` object `): Poses given: each an occurrence or a body and its transforms; minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` object `
        - ` body ` — ` string `: A body (uid or name) written by one placement; one written by several is refused: name the occurrence; minLength: ` 1 `; maxLength: ` 1024 `
        - ` occurrence ` — ` string `: An occurrence path ("O1/O4" or "Arm:1/Pin:2"): each placement of a repeated or nested component moves on its own; minLength: ` 1 `; maxLength: ` 1024 `
        - ` transforms ` — ` array ` of (` array ` of (` array \| number `)) (required in this object): One pose per frame; every track has as many; minItems: ` 1 `; maxItems: ` 100000 `
            - ` Array item ` — ` array ` of (` array \| number `): Rows of the rotation with the translation last, \[\[r00, r01, r02, tx\], \[r10, r11, r12, ty\], \[r20, r21, r22, tz\]\] (a fourth row \[0, 0, 0, 1\] optional; p' = M p), or the same 12 or 16 numbers row by row; a rotation and a translation only; minItems: ` 3 `; maxItems: ` 16 `
                - Further nesting: see exact JSON Schema.

### Structure: ` bodies `

- ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 1024 `

### Structure: ` refinement `

- ` angle ` — ` number `: The largest angle between neighbouring facets' normals in radians
- ` deviation ` — ` number `: The surface's largest distance from the mesh in mm
- ` face_triangles ` — ` integer `: A face's most triangles (about); 0, the default: no bound; minimum: ` 0 `
- ` max_edge ` — ` number `: STL, OBJ, 3MF: a triangle's longest edge in mm; 0, the default: none

### Structure: ` whole `

- ` Array item ` — ` string `: maxLength: ` 1024 `

### Exact MCP inputSchema

```json
{
  "additionalProperties": false,
  "properties": {
    "animation": {
      "additionalProperties": false,
      "description": "USDZ: a mechanism's motion as time-sampled placements of the occurrences and bodies; the meshes and materials are written once and the design does not change. Either tracks (poses given, one per frame) or study (a saved motion study's placements). model_reference {\"section\": \"Animated USDZ\"}",
      "properties": {
        "fps": {
          "description": "Frames per second (> 0): the file's timeCodesPerSecond",
          "minimum": 0,
          "type": "number"
        },
        "frames": {
          "description": "study: the number of frames from from to to (default one per step)",
          "maximum": 100000,
          "minimum": 1,
          "type": "integer"
        },
        "from": {
          "description": "study: the first frame's step (default 0)",
          "type": "number"
        },
        "space": {
          "default": "parent",
          "description": "tracks: parent (an occurrence's placement in its parent occurrence, a body's motion in its component) or design (where it is in the design)",
          "enum": [
            "parent",
            "design"
          ],
          "type": "string"
        },
        "start": {
          "description": "The first frame's time code (default 0); the others follow one apart",
          "type": "number"
        },
        "study": {
          "description": "A saved motion study's name: its keyed joints solved at each frame's step, as play_study solves them",
          "maxLength": 1024,
          "minLength": 1,
          "type": "string"
        },
        "times": {
          "description": "Each frame's time code, increasing (instead of start)",
          "items": {
            "type": "number"
          },
          "maxItems": 100000,
          "minItems": 1,
          "type": "array"
        },
        "to": {
          "description": "study: the last frame's step (default the study's steps)",
          "type": "number"
        },
        "tracks": {
          "description": "Poses given: each an occurrence or a body and its transforms",
          "items": {
            "additionalProperties": false,
            "properties": {
              "body": {
                "description": "A body (uid or name) written by one placement; one written by several is refused: name the occurrence",
                "maxLength": 1024,
                "minLength": 1,
                "type": "string"
              },
              "occurrence": {
                "description": "An occurrence path (\"O1/O4\" or \"Arm:1/Pin:2\"): each placement of a repeated or nested component moves on its own",
                "maxLength": 1024,
                "minLength": 1,
                "type": "string"
              },
              "transforms": {
                "description": "One pose per frame; every track has as many",
                "items": {
                  "description": "Rows of the rotation with the translation last, [[r00, r01, r02, tx], [r10, r11, r12, ty], [r20, r21, r22, tz]] (a fourth row [0, 0, 0, 1] optional; p' = M p), or the same 12 or 16 numbers row by row; a rotation and a translation only",
                  "items": {
                    "type": [
                      "array",
                      "number"
                    ]
                  },
                  "maxItems": 16,
                  "minItems": 3,
                  "type": "array"
                },
                "maxItems": 100000,
                "minItems": 1,
                "type": "array"
              }
            },
            "required": [
              "transforms"
            ],
            "type": "object"
          },
          "maxItems": 10000,
          "minItems": 1,
          "type": "array"
        }
      },
      "required": [
        "fps"
      ],
      "type": "object"
    },
    "auto_orient": {
      "default": true,
      "description": "On the print bed: a piece without a usable print bed face turned onto the face the automatic orientation finds",
      "type": "boolean"
    },
    "bed_face": {
      "description": "On the print bed: the print bed face that turns the piece it is in, {\"body\": \"F2.b0\", \"occurrence\": \"Arm:1\"} (occurrence \"\" or left out for the design itself), or a list of them, one per piece",
      "type": [
        "object",
        "array"
      ]
    },
    "bodies": {
      "description": "Optional body identities, for example F7.b0",
      "items": {
        "maxLength": 1024,
        "minLength": 1,
        "type": "string"
      },
      "type": "array"
    },
    "center": {
      "default": true,
      "description": "On the print bed: each piece's middle over the plate's centre; a 3MF with a dialect without on_bed: the whole build's middle over it (false keeps the design's X and Y)",
      "type": "boolean"
    },
    "construction": {
      "default": false,
      "description": "With sketch: also write its construction curves and center lines, on the layer construction (left out by default)",
      "type": "boolean"
    },
    "cut_sheet": {
      "description": "A cut sheet kept in the design (its id like D2, or its name) written as DXF or SVG: its parts' outlines at 1:1 on the layers CUT_OUTER and CUT_INNER",
      "maxLength": 1024,
      "minLength": 1,
      "type": "string"
    },
    "dialect": {
      "description": "3MF: the slicer whose print settings go with the bodies (model_reference {\"section\": \"Print profiles\"})",
      "enum": [
        "bambu_studio",
        "orcaslicer",
        "qidi_studio",
        "prusaslicer",
        "cura"
      ],
      "type": "string"
    },
    "document": {
      "description": "Explicit document handle returned by document_create or document_open",
      "maxLength": 256,
      "minLength": 1,
      "type": "string"
    },
    "drawing": {
      "description": "Drawing options (export_drawing without cmd, path and bodies), for example {\"sheet\": \"A3\", \"views\": [\"front\", \"top\", \"right\", \"iso\"], \"hidden_lines\": true}",
      "type": "object"
    },
    "drop": {
      "default": true,
      "description": "On the print bed: each piece's lowest point on the bed",
      "type": "boolean"
    },
    "flat_pattern": {
      "description": "Sheet-metal body identity for a Flat Pattern DXF, for example F3.b0",
      "maxLength": 1024,
      "minLength": 1,
      "type": "string"
    },
    "format": {
      "enum": [
        "step",
        "iges",
        "brep",
        "stl",
        "obj",
        "3mf",
        "usdz",
        "urdf",
        "dxf",
        "pdf",
        "svg"
      ],
      "type": "string"
    },
    "labels": {
      "default": false,
      "description": "With cut_sheet: each part's name as text on the layer LABEL",
      "type": "boolean"
    },
    "occurrence": {
      "description": "Only the placements by this occurrence (\"O1/O4\" or \"Arm:1/Pin:2\")",
      "maxLength": 1024,
      "type": "string"
    },
    "occurrences": {
      "description": "3MF: per body (uid or name), the occurrences whose placements are written, e.g. {\"F2.b0\": [\"Nuts:1\"]} (\"\" the design itself; [] all of them)",
      "type": "object"
    },
    "on_bed": {
      "default": false,
      "description": "3MF, STL, OBJ: the bodies on the print bed by their print bed faces, centred on the plate (implied by plates and plate)",
      "type": "boolean"
    },
    "overwrite": {
      "default": false,
      "description": "Explicitly allow replacement of existing files: path, and the other files the export writes (an OBJ's .mtl, a drawing's further sheets, file_per_plate's plate files)",
      "type": "boolean"
    },
    "path": {
      "description": "Path within the configured workspace",
      "maxLength": 4096,
      "minLength": 1,
      "type": "string"
    },
    "plate": {
      "description": "3MF: one print plate (its id like plate2, or its name) alone, in path, on the print bed",
      "maxLength": 1024,
      "minLength": 1,
      "type": "string"
    },
    "plates": {
      "description": "3MF: the design's print plates instead of bodies, on the print bed: one_file every plate in path (Bambu Studio, OrcaSlicer, QIDI Studio, PrusaSlicer 2.9+), file_per_plate a file per plate beside path, '<name> - <plate name>.3mf' (Cura, older PrusaSlicer); no bodies, occurrence, occurrences, whole or bed_face with it (model_reference {\"section\": \"Print plates\"})",
      "enum": [
        "one_file",
        "file_per_plate"
      ],
      "type": "string"
    },
    "points": {
      "default": true,
      "description": "With sketch: also write its free-standing points (not curve ends or centres) as POINT entities on the layer POINTS, for example hole marks; false leaves them out",
      "type": "boolean"
    },
    "print_colors": {
      "default": false,
      "description": "USDZ: each placement in the colours of the filaments it prints with by height (the filament changes, set_filament_changes), as model_render's print_colors draws it, in place of the appearances; a 3MF for a slicer gets the changes themselves with dialect",
      "type": "boolean"
    },
    "refinement": {
      "additionalProperties": false,
      "description": "STL, OBJ, 3MF, USDZ: the mesh's tolerances, a preset (low, medium the default, high) or {\"deviation\": mm, \"angle\": radians} with optional face_triangles (a face's most triangles, 0 none) and max_edge (mm, a triangle's longest edge, 0 none); deviation or angle left out is medium's (0.03 mm, 15 degrees), e.g. {\"deviation\": 0.03, \"angle\": 0.052} for a small printed part",
      "maxLength": 16,
      "minLength": 1,
      "properties": {
        "angle": {
          "description": "The largest angle between neighbouring facets' normals in radians",
          "type": "number"
        },
        "deviation": {
          "description": "The surface's largest distance from the mesh in mm",
          "type": "number"
        },
        "face_triangles": {
          "description": "A face's most triangles (about); 0, the default: no bound",
          "minimum": 0,
          "type": "integer"
        },
        "max_edge": {
          "description": "STL, OBJ, 3MF: a triangle's longest edge in mm; 0, the default: none",
          "type": "number"
        }
      },
      "type": [
        "string",
        "object"
      ]
    },
    "sketch": {
      "description": "Sketch feature identity for DXF, or for IGES (its curves as wire geometry, in sketch coordinates), for example F2",
      "maxLength": 1024,
      "minLength": 1,
      "type": "string"
    },
    "spacing": {
      "default": 5,
      "description": "On the print bed: mm between neighbouring pieces beyond their brims (model_reference {\"section\": \"Spacing beyond the brims\"})",
      "maximum": 1000,
      "minimum": 0,
      "type": "number"
    },
    "whole": {
      "description": "3MF on the print bed: occurrences sent whole, each one object as assembled",
      "items": {
        "maxLength": 1024,
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "document",
    "path",
    "format"
  ],
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.
