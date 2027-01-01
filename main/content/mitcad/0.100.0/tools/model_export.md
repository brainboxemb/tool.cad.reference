{
  "referenceBackend": "mitcad",
  "referenceCategory": "tools",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "model_export",
  "type": "reference",
  "url": "/mitcad/0.100.0/tools/model_export.html"
}

Tools · headless MCP

[Native JSON](../../../../mitcad/0.100.0/tools/model_export.json)

Export geometry to a new file inside the workspace. Defaults are metric. Files: existing files are replaced only with overwrite: true (each checked before any is written). Bodies and mesh: STL and 3MF write the visible bodies unless bodies lists some (\[\] all); refinement sets the mesh of STL, OBJ, 3MF, USDZ and URDF (low, medium by default, high, or \{"deviation": mm, "angle": radians\}; model\_reference \{"section": "Mesh refinement"\}). DXF: a sketch handle, or a sheet-metal body whose Flat Pattern is written, instead of bodies, unless drawing, cut\_sheet or drafting is given; cut\_sheet writes a saved cut sheet (DXF or SVG at 1:1; model\_reference \{"section": "Cut sheets"\}). Drawings: PDF and SVG (and DXF with drawing) draw the bodies: views with hidden lines removed, overall dimensions, hole diameters, a hole table and a title block; drawing holds the export\_drawing options (sheet, orientation, scale, projection, views, section, hidden\_lines, ...; model\_reference \{"section": "Exporting drawings"\}). 3MF for a slicer: plates writes the design's print plates (one\_file: every plate in one file, for Bambu Studio, OrcaSlicer, QIDI Studio and PrusaSlicer 2.9+; file\_per\_plate: a file per plate beside path, for Cura and older PrusaSlicer; model\_reference \{"section": "Print plates"\}), plate one of them, dialect the slicer whose settings go with the bodies (bambu\_studio, orcaslicer, qidi\_studio, prusaslicer, cura); on\_bed, center, drop, auto\_orient, bed\_face and spacing lay the pieces on the print bed (also STL and OBJ; model\_reference \{"section": "Print bed faces"\}), occurrences and whole pick placements. USDZ: animation writes a mechanism's motion as time-sampled placements (poses per occurrence or body, a motion study or an explode view; model\_reference \{"section": "Animated USDZ"\}). URDF: a ROS 2 package folder beside path (links, joints, an STL per body; package, effort, velocity; model\_reference \{"section": "URDF"\}). Result: the export command's (plates with each plate's path, origin, bed and warnings, and files).

## MCP inputSchema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document ` | ` string ` | Yes | Explicit document handle returned by document\_create or document\_open | minLength: ` 1 `; maxLength: ` 256 ` |
| ` format ` | ` string ` | Yes |  | enum: ` ["step", "iges", "brep", "stl", "obj", "3mf", "usdz", "urdf", "dxf", "pdf", "svg"] ` |
| ` path ` | ` string ` | Yes | Path within the configured workspace | minLength: ` 1 `; maxLength: ` 4096 ` |
| ` animation ` | ` object ` | No | USDZ: a mechanism's motion as time-sampled placements of the occurrences and bodies; the meshes and materials are written once and the design does not change. One of tracks (poses given, one per frame), study (a saved motion study's placements) or explode (an explode view's steps played); space is for tracks. model\_reference \{"section": "Animated USDZ"\} |  |
| ` annotations ` | ` boolean ` | No | STEP AP242: the annotations the design shows (dimensions with tolerances and fits, datums, feature control frames, notes) as data on the faces and edges, and as pictures; false: none. The result's annotations says what was written and why others were not | default: ` true ` |
| ` auto_orient ` | ` boolean ` | No | On the print bed: a piece without a usable print bed face turned onto the face the automatic orientation finds | default: ` true ` |
| ` base ` | ` array ` of (` number `) | No | With drafting and handles: the point that becomes the file's origin (\[0, 0\] by default) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` bed_face ` | ` object \| array ` | No | On the print bed: the print bed face that turns the piece it is in, \{"body": "F2.b0", "occurrence": "Arm:1"\} (occurrence "" or left out for the design itself), or a list of them, one per piece |  |
| ` block ` | ` string ` | No | With drafting: one of the drawing's blocks alone, by name | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` bodies ` | ` array ` of (` string `) | No | Optional body identities, for example F7.b0; a hidden body listed is written, \[\] lists every body, hidden ones too. Left out: an STL or 3MF (with dialect or on\_bed too) writes the bodies the design shows, as File \> Export's Visible bodies (hidden bodies, those of hidden occurrences and, while something is isolated, what the isolation hides left out; each body at its shown placements), and is refused, writing nothing, when nothing is shown; plates, plate, occurrence, occurrences and whole choose for themselves; the other formats write every body |  |
| ` center ` | ` boolean ` | No | On the print bed: each piece's middle over the plate's center; a 3MF with a dialect without on\_bed: the whole build's middle over it (false keeps the design's X and Y) | default: ` true ` |
| ` construction ` | ` boolean ` | No | With sketch: also write its construction curves and center lines, on the layer construction (left out by default) | default: ` false ` |
| ` cut_sheet ` | ` string ` | No | A cut sheet kept in the design (its id like D2, or its name) written as DXF or SVG: its parts' outlines at 1:1 on the layers CUT\_OUTER and CUT\_INNER | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` dialect ` | ` string ` | No | 3MF: the slicer whose print settings go with the bodies (model\_reference \{"section": "Export to a slicer"\}) | enum: ` ["bambu_studio", "orcaslicer", "qidi_studio", "prusaslicer", "cura"] ` |
| ` display_state ` | ` string ` | No | A Display State's name (the display\_states query lists them): the visible bodies as that state shows them, without applying it, so the design's display and undo history stay as they are; for STEP, IGES, BRep, STL, OBJ, 3MF and USDZ; not with bodies, plates or plate | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` drafting ` | ` string ` | No | DXF: a drawing's 2D drafting (its id like D1, or its name) written as drafting\_export\_dxf writes it: its model space, each sheet as a layout | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` drawing ` | ` object ` | No | Drawing options (export\_drawing without cmd, path and bodies), for example \{"sheet": "A3", "views": \["front", "top", "right", "iso"\], "hidden\_lines": true\} |  |
| ` drop ` | ` boolean ` | No | On the print bed: each piece's lowest point on the bed | default: ` true ` |
| ` effort ` | ` number ` | No | URDF: the effort limit of revolute (N m) and prismatic (N) joints | default: ` 100 `; exclusiveMinimum: ` 0 ` |
| ` flat_pattern ` | ` string ` | No | Sheet-metal body identity for a Flat Pattern DXF, for example F3.b0 | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` handles ` | ` array ` of (` string `) | No | With drafting: these entities of a space alone (their hex handles), with only what they use | minItems: ` 1 ` |
| ` hidden_annotations ` | ` boolean ` | No | STEP AP242: the annotations the design hides too | default: ` false ` |
| ` labels ` | ` boolean ` | No | With cut\_sheet: each part's name as text on the layer LABEL | default: ` false ` |
| ` occurrence ` | ` string ` | No | Only the placements by this occurrence ("O1/O4" or "Arm:1/Pin:2") | maxLength: ` 1024 ` |
| ` occurrences ` | ` object ` | No | 3MF: per body (uid or name), the occurrences whose placements are written, e.g. \{"F2.b0": \["Nuts:1"\]\} ("" the design itself; \[\] all of them) |  |
| ` on_bed ` | ` boolean ` | No | 3MF, STL, OBJ: the bodies on the print bed by their print bed faces, centered on the plate (implied by plates and plate) | default: ` false ` |
| ` overwrite ` | ` boolean ` | No | Explicitly allow replacement of existing files: path, and the other files the export writes (an OBJ's .mtl, a drawing's further sheets, file\_per\_plate's plate files) | default: ` false ` |
| ` package ` | ` string ` | No | URDF: the ROS package's name (lower-case letters, digits and single underscores, starting with a letter); the file's name made one by default | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` plate ` | ` string ` | No | 3MF: one print plate (its id like plate2, or its name) alone, in path, on the print bed | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` plates ` | ` string ` | No | 3MF: the design's print plates instead of bodies, on the print bed: one\_file every plate in path (Bambu Studio, OrcaSlicer, QIDI Studio, PrusaSlicer 2.9+), file\_per\_plate a file per plate beside path, '\<name\> - \<plate name\>.3mf' (Cura, older PrusaSlicer); no bodies, occurrence, occurrences, whole or bed\_face with it (model\_reference \{"section": "Print plates"\}) | enum: ` ["one_file", "file_per_plate"] ` |
| ` points ` | ` boolean ` | No | With sketch: also write its free-standing points (not curve ends or centers) as POINT entities on the layer POINTS, for example hole marks; false leaves them out | default: ` true ` |
| ` print_colors ` | ` boolean ` | No | USDZ: each placement in the colors of the filaments it prints with by height (the filament changes, set\_filament\_changes), as model\_render's print\_colors draws it, in place of the appearances; a 3MF for a slicer gets the changes themselves with dialect | default: ` false ` |
| ` print_textures ` | ` boolean ` | No | 3MF, STL: the bodies' print appearances (set\_print\_appearance) as relief on their faces, as Send to Slicer's Print Textures writes them (model\_reference \{"section": "Print appearances"\}) | default: ` false ` |
| ` refinement ` | ` string \| object ` | No | STL, OBJ, 3MF, USDZ: the mesh's tolerances, a preset (low, medium the default, high) or \{"deviation": mm, "angle": radians\} with optional face\_triangles (a face's most triangles, 0 none) and max\_edge (mm, a triangle's longest edge, 0 none); deviation or angle left out is medium's (0.03 mm, 15 degrees), e.g. \{"deviation": 0.03, "angle": 0.052\} for a small printed part | minLength: ` 1 `; maxLength: ` 16 ` |
| ` schema ` | ` string ` | No | STEP: the file's schema; AP242 has the design's annotations too | default: ` "ap214" `; enum: ` ["ap214", "ap242"] ` |
| ` sheet ` | ` integer ` | No | With drafting and handles: the sheet (from 0) whose paper space holds them; the model space when left out | minimum: ` 0 ` |
| ` sketch ` | ` string ` | No | Sketch feature identity for DXF, or for IGES (its curves as wire geometry, in sketch coordinates), for example F2 | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` space ` | ` string ` | No | With drafting: model writes the model space alone, with only what it uses | enum: ` ["model"] ` |
| ` spacing ` | ` number ` | No | On the print bed: mm between neighboring pieces beyond their brims (model\_reference \{"section": "Spacing beyond the brims"\}) | default: ` 5 `; minimum: ` 0 `; maximum: ` 1000 ` |
| ` velocity ` | ` number ` | No | URDF: the velocity limit of revolute (rad/s) and prismatic (m/s) joints | default: ` 1 `; exclusiveMinimum: ` 0 ` |
| ` version ` | ` string ` | No | With drafting: the DXF version written (the drawing's own by default); what the version has no form for is written in one it has or left out, the result's notes say which | enum: ` ["r2000", "r2004", "r2007", "r2010", "r2013", "r2018"] ` |
| ` whole ` | ` array ` of (` string `) | No | 3MF on the print bed: occurrences sent whole, each one object as assembled |  |


### Structure: ` animation `

- ` explode ` — ` string `: An explode view's name, of the design or of any assembly component: its steps played as the export command plays them, each placement of the view's component moving (model\_reference \{"section": "Exploded views"\}); minLength: ` 1 `; maxLength: ` 1024 `
- ` fps ` — ` number ` (required in this object): Frames per second (\> 0): the file's timeCodesPerSecond; minimum: ` 0 `
- ` frames ` — ` integer `: study or explode: the number of frames from from to to, both ends included (default: study one per step, explode fps per second); minimum: ` 1 `; maximum: ` 100000 `
- ` from ` — ` number `: study: the first frame's step (default 0); explode: the first frame's time in seconds (default 0, assembled)
- ` space ` — ` string `: tracks: parent (an occurrence's placement in its parent occurrence, a body's motion in its component) or design (where it is in the design); default: ` "parent" `; enum: ` ["parent", "design"] `
- ` start ` — ` number `: The first frame's time code (default 0); the others follow one apart
- ` study ` — ` string `: A saved motion study's name: its keyed joints solved at each frame's step, as play\_study solves them; minLength: ` 1 `; maxLength: ` 1024 `
- ` times ` — ` array ` of (` number `): Each frame's time code, increasing (instead of start); minItems: ` 1 `; maxItems: ` 100000 `
    - ` Array item ` — ` number `
- ` to ` — ` number `: study: the last frame's step (default the study's steps); explode: the last frame's time in seconds (default the view's end, exploded)
- ` tracks ` — ` array ` of (` object `): Poses given: each an occurrence or a body and its transforms; minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` object `
        - ` body ` — ` string `: A body (uid or name) written by one placement; one written by several is refused: name the occurrence; minLength: ` 1 `; maxLength: ` 1024 `
        - ` occurrence ` — ` string `: An occurrence path ("O1/O4" or "Arm:1/Pin:2"): each placement of a repeated or nested component moves on its own; minLength: ` 1 `; maxLength: ` 1024 `
        - ` transforms ` — ` array ` of (` array ` of (` array \| number `)) (required in this object): One pose per frame; every track has as many; minItems: ` 1 `; maxItems: ` 100000 `
            - ` Array item ` — ` array ` of (` array \| number `): Rows of the rotation with the translation last, \[\[r00, r01, r02, tx\], \[r10, r11, r12, ty\], \[r20, r21, r22, tz\]\] (a fourth row \[0, 0, 0, 1\] optional; p' = M p), or the same 12 or 16 numbers row by row; a rotation and a translation only; minItems: ` 3 `; maxItems: ` 16 `
                - Further nesting: see exact JSON Schema.

### Structure: ` base `

- ` Array item ` — ` number `

### Structure: ` bodies `

- ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 1024 `

### Structure: ` handles `

- ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 16 `

### Structure: ` refinement `

- ` angle ` — ` number `: The largest angle between neighboring facets' normals in radians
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
      "description": "USDZ: a mechanism's motion as time-sampled placements of the occurrences and bodies; the meshes and materials are written once and the design does not change. One of tracks (poses given, one per frame), study (a saved motion study's placements) or explode (an explode view's steps played); space is for tracks. model_reference {\"section\": \"Animated USDZ\"}",
      "properties": {
        "explode": {
          "description": "An explode view's name, of the design or of any assembly component: its steps played as the export command plays them, each placement of the view's component moving (model_reference {\"section\": \"Exploded views\"})",
          "maxLength": 1024,
          "minLength": 1,
          "type": "string"
        },
        "fps": {
          "description": "Frames per second (> 0): the file's timeCodesPerSecond",
          "minimum": 0,
          "type": "number"
        },
        "frames": {
          "description": "study or explode: the number of frames from from to to, both ends included (default: study one per step, explode fps per second)",
          "maximum": 100000,
          "minimum": 1,
          "type": "integer"
        },
        "from": {
          "description": "study: the first frame's step (default 0); explode: the first frame's time in seconds (default 0, assembled)",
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
          "description": "study: the last frame's step (default the study's steps); explode: the last frame's time in seconds (default the view's end, exploded)",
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
    "annotations": {
      "default": true,
      "description": "STEP AP242: the annotations the design shows (dimensions with tolerances and fits, datums, feature control frames, notes) as data on the faces and edges, and as pictures; false: none. The result's annotations says what was written and why others were not",
      "type": "boolean"
    },
    "auto_orient": {
      "default": true,
      "description": "On the print bed: a piece without a usable print bed face turned onto the face the automatic orientation finds",
      "type": "boolean"
    },
    "base": {
      "description": "With drafting and handles: the point that becomes the file's origin ([0, 0] by default)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "bed_face": {
      "description": "On the print bed: the print bed face that turns the piece it is in, {\"body\": \"F2.b0\", \"occurrence\": \"Arm:1\"} (occurrence \"\" or left out for the design itself), or a list of them, one per piece",
      "type": [
        "object",
        "array"
      ]
    },
    "block": {
      "description": "With drafting: one of the drawing's blocks alone, by name",
      "maxLength": 1024,
      "minLength": 1,
      "type": "string"
    },
    "bodies": {
      "description": "Optional body identities, for example F7.b0; a hidden body listed is written, [] lists every body, hidden ones too. Left out: an STL or 3MF (with dialect or on_bed too) writes the bodies the design shows, as File > Export's Visible bodies (hidden bodies, those of hidden occurrences and, while something is isolated, what the isolation hides left out; each body at its shown placements), and is refused, writing nothing, when nothing is shown; plates, plate, occurrence, occurrences and whole choose for themselves; the other formats write every body",
      "items": {
        "maxLength": 1024,
        "minLength": 1,
        "type": "string"
      },
      "type": "array"
    },
    "center": {
      "default": true,
      "description": "On the print bed: each piece's middle over the plate's center; a 3MF with a dialect without on_bed: the whole build's middle over it (false keeps the design's X and Y)",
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
      "description": "3MF: the slicer whose print settings go with the bodies (model_reference {\"section\": \"Export to a slicer\"})",
      "enum": [
        "bambu_studio",
        "orcaslicer",
        "qidi_studio",
        "prusaslicer",
        "cura"
      ],
      "type": "string"
    },
    "display_state": {
      "description": "A Display State's name (the display_states query lists them): the visible bodies as that state shows them, without applying it, so the design's display and undo history stay as they are; for STEP, IGES, BRep, STL, OBJ, 3MF and USDZ; not with bodies, plates or plate",
      "maxLength": 1024,
      "minLength": 1,
      "type": "string"
    },
    "document": {
      "description": "Explicit document handle returned by document_create or document_open",
      "maxLength": 256,
      "minLength": 1,
      "type": "string"
    },
    "drafting": {
      "description": "DXF: a drawing's 2D drafting (its id like D1, or its name) written as drafting_export_dxf writes it: its model space, each sheet as a layout",
      "maxLength": 1024,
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
    "effort": {
      "default": 100,
      "description": "URDF: the effort limit of revolute (N m) and prismatic (N) joints",
      "exclusiveMinimum": 0,
      "type": "number"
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
    "handles": {
      "description": "With drafting: these entities of a space alone (their hex handles), with only what they use",
      "items": {
        "maxLength": 16,
        "minLength": 1,
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    },
    "hidden_annotations": {
      "default": false,
      "description": "STEP AP242: the annotations the design hides too",
      "type": "boolean"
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
      "description": "3MF, STL, OBJ: the bodies on the print bed by their print bed faces, centered on the plate (implied by plates and plate)",
      "type": "boolean"
    },
    "overwrite": {
      "default": false,
      "description": "Explicitly allow replacement of existing files: path, and the other files the export writes (an OBJ's .mtl, a drawing's further sheets, file_per_plate's plate files)",
      "type": "boolean"
    },
    "package": {
      "description": "URDF: the ROS package's name (lower-case letters, digits and single underscores, starting with a letter); the file's name made one by default",
      "maxLength": 1024,
      "minLength": 1,
      "type": "string"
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
      "description": "With sketch: also write its free-standing points (not curve ends or centers) as POINT entities on the layer POINTS, for example hole marks; false leaves them out",
      "type": "boolean"
    },
    "print_colors": {
      "default": false,
      "description": "USDZ: each placement in the colors of the filaments it prints with by height (the filament changes, set_filament_changes), as model_render's print_colors draws it, in place of the appearances; a 3MF for a slicer gets the changes themselves with dialect",
      "type": "boolean"
    },
    "print_textures": {
      "default": false,
      "description": "3MF, STL: the bodies' print appearances (set_print_appearance) as relief on their faces, as Send to Slicer's Print Textures writes them (model_reference {\"section\": \"Print appearances\"})",
      "type": "boolean"
    },
    "refinement": {
      "additionalProperties": false,
      "description": "STL, OBJ, 3MF, USDZ: the mesh's tolerances, a preset (low, medium the default, high) or {\"deviation\": mm, \"angle\": radians} with optional face_triangles (a face's most triangles, 0 none) and max_edge (mm, a triangle's longest edge, 0 none); deviation or angle left out is medium's (0.03 mm, 15 degrees), e.g. {\"deviation\": 0.03, \"angle\": 0.052} for a small printed part",
      "maxLength": 16,
      "minLength": 1,
      "properties": {
        "angle": {
          "description": "The largest angle between neighboring facets' normals in radians",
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
    "schema": {
      "default": "ap214",
      "description": "STEP: the file's schema; AP242 has the design's annotations too",
      "enum": [
        "ap214",
        "ap242"
      ],
      "type": "string"
    },
    "sheet": {
      "description": "With drafting and handles: the sheet (from 0) whose paper space holds them; the model space when left out",
      "minimum": 0,
      "type": "integer"
    },
    "sketch": {
      "description": "Sketch feature identity for DXF, or for IGES (its curves as wire geometry, in sketch coordinates), for example F2",
      "maxLength": 1024,
      "minLength": 1,
      "type": "string"
    },
    "space": {
      "description": "With drafting: model writes the model space alone, with only what it uses",
      "enum": [
        "model"
      ],
      "type": "string"
    },
    "spacing": {
      "default": 5,
      "description": "On the print bed: mm between neighboring pieces beyond their brims (model_reference {\"section\": \"Spacing beyond the brims\"})",
      "maximum": 1000,
      "minimum": 0,
      "type": "number"
    },
    "velocity": {
      "default": 1,
      "description": "URDF: the velocity limit of revolute (rad/s) and prismatic (m/s) joints",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "version": {
      "description": "With drafting: the DXF version written (the drawing's own by default); what the version has no form for is written in one it has or left out, the result's notes say which",
      "enum": [
        "r2000",
        "r2004",
        "r2007",
        "r2010",
        "r2013",
        "r2018"
      ],
      "type": "string"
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
