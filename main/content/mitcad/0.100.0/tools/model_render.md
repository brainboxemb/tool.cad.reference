{
  "referenceBackend": "mitcad",
  "referenceCategory": "tools",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "model_render",
  "type": "reference",
  "url": "/mitcad/0.100.0/tools/model_render.html"
}

Tools · headless MCP

[Native JSON](../../../../mitcad/0.100.0/tools/model_render.json)

A picture of the document's bodies, image references and decals as the 3D view shows them, as an MCP image (PNG) after the text: drawn without a GPU or a display, the same arguments giving the same bytes. View: view: home (default), iso, front, back, left, right, top, bottom, a named view, \{azimuth, elevation\} in degrees, or a camera \{eye, target, up\}; the result's camera passed back as view gives the same picture, to turn or zoom from. fit frames all bodies drawn, some by id (F2.b0, C1, O1/O4, a body's name) or a box \{min, max\}; bodies and hidden choose what is drawn. max\_bytes counts the PNG (default 5 MiB): a larger picture is drawn smaller, downscaled\_for\_bytes says so. Inspection: colors \{id: "#rrggbb"\} recolors bodies; highlight draws ids, faces (F2:side(...), Body1/F2:end(...)) and edges (E\{...\}) in the selection blue; section \{origin, normal\} cuts away the normal's side, solids capped; explode spreads components apart by a factor; views (up to 8) answers an image per view, each with its camera in structuredContent.views, sharing max\_bytes. Unknown references are warnings. Lines: format svg answers line art instead (edges and silhouettes as paths, orthographic, hidden lines removed; hidden\_edges: dashed); colors, highlight and explode apply. Files: path also writes it at full size to a new .png (.svg) file in the workspace. Read-only: allowed with --read-only (without path). Overlay: overlay draws what Print Analysis' functions find over the bodies, summarized per body in the result's overlay: overhang, thickness (thin walls), draft, failed (what failed features read) or thickness\_analysis (walls on a color scale); a name or \{type, ...\}; fast quality only. Quality: quality raytrace ray traces the picture with the Cycles render worker as mitcad-cli render does (the design's render settings; samples, time\_limit\_s, denoise), with the fast mode's camera; slower, refused with error\_code render\_worker\_missing or render\_worker\_failed (suggesting quality fast) when the worker is not installed or fails.

## MCP inputSchema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document ` | ` string ` | Yes | Explicit document handle returned by document\_create or document\_open | minLength: ` 1 `; maxLength: ` 256 ` |
| ` background ` | ` string ` | No | theme (the view's light gradient), transparent (a PNG with alpha), white, black or #rrggbb | default: ` "theme" `; minLength: ` 1 `; maxLength: ` 16 ` |
| ` bodies ` | ` string \| array ` | No | "visible" (default: what the design shows), "all" (hidden bodies too), or a list of ids as for fit: only these | minItems: ` 1 `; maxItems: ` 10000 ` |
| ` colors ` | ` object ` | No | Per-body colors: \{"F2.b0": "#a52a2a", "C1": "#3060c0"\}, ids as for bodies; a body several name takes the most specific's. An id naming no body drawn is a warning |  |
| ` denoise ` | ` boolean ` | No | raytrace: denoise the picture | default: ` true ` |
| ` edges ` | ` boolean ` | No | Face boundaries and silhouettes | default: ` true ` |
| ` explode ` | ` number ` | No | Moves top-level components (in a design of one, its bodies) apart from the drawn bodies' center: each by this factor times its center's distance from it; 0 draws them where they are | default: ` 0 `; minimum: ` 0 `; maximum: ` 10 ` |
| ` fit ` | ` string \| array \| object ` | No | "all": the bodies drawn, without any placed so far away that the rest would be too small to see (the default for a view name or angles; a camera stays as given unless fit is given); a list of body, feature, component or occurrence ids or body names; or a box \{"min": \[x,y,z\], "max": \[x,y,z\]\} in mm | minItems: ` 1 `; maxItems: ` 10000 ` |
| ` format ` | ` string ` | No | png: the shaded picture as an image block; svg: line art, the SVG text in structuredContent.svg (each view's in its entry of views) and paths counting its visible, hidden and highlight paths: black lines in \<g id="visible"\>, dashed ones in \<g id="hidden"\>, the selection blue's in \<g id="highlight"\>, in the picture's pixels (size). Always orthographic (projection perspective is refused); section, overlay, print\_colors and edges false are the PNG's. max\_bytes counts the SVG's text (default and at most 3 MiB); a larger SVG is refused unless path writes it | default: ` "png" `; enum: ` ["png", "svg"] ` |
| ` hidden ` | ` array ` of (` string `) | No |  | minItems: ` 1 `; maxItems: ` 10000 ` |
| ` hidden_edges ` | ` boolean ` | No | format svg: also the hidden edges, dashed | default: ` false ` |
| ` highlight ` | ` array ` of (` string \| object `) | No | References drawn in the selection blue: body, feature, component or occurrence ids or body names (the whole body), face names (F2:side(c1\[c4,c2\])), edge names (E\{...\|...\}, a line over everything), body/face text (Body1/F2:end(...)), \{"body", "face" or "edge", "occurrence"\} or an entity as ui\_state lists it \{"kind", "owner", "name"\}. One naming nothing drawn is a warning | minItems: ` 1 `; maxItems: ` 1000 ` |
| ` max_bytes ` | ` integer ` | No | The returned PNG's largest size in bytes (not its base64): the picture is drawn smaller until it fits. Default 5 MiB. format svg: the SVG text's, default and at most 3 MiB | minimum: ` 4096 `; maximum: ` 5242880 ` |
| ` overlay ` | ` string \| object ` | No | overhang, thickness, draft, failed or thickness\_analysis, or \{"type": one of them, with its settings and color "#rrggbb"\} | minLength: ` 1 `; maxLength: ` 18 ` |
| ` overwrite ` | ` boolean ` | No | Explicitly allow replacement of an existing file at path | default: ` false ` |
| ` path ` | ` string ` | No | Also write the PNG at full size to this .png file (format svg: the SVG to an .svg file) in the workspace (refused when the server is read-only) | minLength: ` 1 `; maxLength: ` 4096 ` |
| ` print_colors ` | ` boolean ` | No | Each body in the colors of the filaments it prints with by height, as the filament changes of the plate it prints on say (set\_filament\_changes; model\_reference \{"section": "Filament changes at print heights"\}), in place of its appearances: its triangles cut at the layer boundaries, measured up from its lowest point away from its print bed face; the design is not changed | default: ` false ` |
| ` projection ` | ` string ` | No | Default: the view's own, else perspective | enum: ` ["perspective", "orthographic"] ` |
| ` quality ` | ` string ` | No | fast: shaded and edged as the 3D view shows it; raytrace: the Cycles render worker as mitcad-cli render runs it, with the same camera | default: ` "fast" `; enum: ` ["fast", "raytrace"] ` |
| ` samples ` | ` integer ` | No | raytrace: samples per pixel | default: ` 64 `; minimum: ` 1 `; maximum: ` 4096 ` |
| ` section ` | ` object ` | No | A clip plane \{"origin": \[x,y,z\], "normal": \[x,y,z\]\} in mm: the side the normal points to is cut away, solid bodies capped (their color, hatched), to look inside fits and cavities |  |
| ` size ` | ` array ` of (` integer `) | No | \[width, height\] in pixels | default: ` [1024, 768] `; minItems: ` 2 `; maxItems: ` 2 ` |
| ` time_limit_s ` | ` number ` | No | raytrace: the most seconds the render may take; it stops with the samples it has | default: ` 30 `; minimum: ` 1 `; maximum: ` 600 ` |
| ` view ` | ` string \| object ` | No | A view name (home, iso, front, back, left, right, top, bottom, or a named view of the design), \{"azimuth": deg, "elevation": deg\} (azimuth about Z from the front, 90 from the right), or a camera \{"eye": \[x,y,z\], "target": \[x,y,z\], "up": \[x,y,z\]\} in mm with optional height, fov and projection, as the result's camera gives it. Default home |  |
| ` views ` | ` array ` of (` string \| object `) | No | Several pictures in one call: each a view (as view takes it) or \{"view", "projection", "fit", "size", "section"\} over this call's arguments; structuredContent.views holds each one's camera and size in order, and an image block follows the text for each. Each picture gets max\_bytes / count bytes. Not with path | minItems: ` 1 `; maxItems: ` 8 ` |


### Structure: ` bodies `

- ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 1024 `

### Structure: ` fit `

- ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 1024 `

### Structure: ` hidden `

- ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 1024 `

### Structure: ` highlight `

- ` Array item ` — ` string \| object `

### Structure: ` overlay `

- ` angle ` — ` number `: overhang: degrees from the vertical (default 45); draft: the least draft in degrees (default 1); minimum: ` 0 `; maximum: ` 90 `
- ` color ` — ` string `: #rrggbb; minLength: ` 7 `; maxLength: ` 7 `
- ` maximum ` — ` number `: thickness\_analysis: the thickest wall in mm (default: the Plastic Rules' max\_thickness, else none); minimum: ` 0 `
- ` minimum ` — ` number `: thickness, thickness\_analysis: the thinnest wall in mm (default 0.8; thickness\_analysis: the Plastic Rules' min\_thickness first); minimum: ` 0 `
- ` pull ` — ` array ` of (` number `): draft: the mold's pull direction (default +Z); minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` type ` — ` string ` (required in this object): enum: ` ["overhang", "thickness", "draft", "failed", "thickness_analysis"] `
- ` up ` — ` array ` of (` number `): overhang: printed with this direction up (default: the body's print bed face, else +Z); minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `

### Structure: ` size `

- ` Array item ` — ` integer `: minimum: ` 16 `; maximum: ` 4096 `

### Structure: ` views `

- ` Array item ` — ` string \| object `

### Exact MCP inputSchema

```json
{
  "additionalProperties": false,
  "properties": {
    "background": {
      "default": "theme",
      "description": "theme (the view's light gradient), transparent (a PNG with alpha), white, black or #rrggbb",
      "maxLength": 16,
      "minLength": 1,
      "type": "string"
    },
    "bodies": {
      "description": "\"visible\" (default: what the design shows), \"all\" (hidden bodies too), or a list of ids as for fit: only these",
      "items": {
        "maxLength": 1024,
        "minLength": 1,
        "type": "string"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": [
        "string",
        "array"
      ]
    },
    "colors": {
      "description": "Per-body colors: {\"F2.b0\": \"#a52a2a\", \"C1\": \"#3060c0\"}, ids as for bodies; a body several name takes the most specific's. An id naming no body drawn is a warning",
      "type": "object"
    },
    "denoise": {
      "default": true,
      "description": "raytrace: denoise the picture",
      "type": "boolean"
    },
    "document": {
      "description": "Explicit document handle returned by document_create or document_open",
      "maxLength": 256,
      "minLength": 1,
      "type": "string"
    },
    "edges": {
      "default": true,
      "description": "Face boundaries and silhouettes",
      "type": "boolean"
    },
    "explode": {
      "default": 0,
      "description": "Moves top-level components (in a design of one, its bodies) apart from the drawn bodies' center: each by this factor times its center's distance from it; 0 draws them where they are",
      "maximum": 10,
      "minimum": 0,
      "type": "number"
    },
    "fit": {
      "description": "\"all\": the bodies drawn, without any placed so far away that the rest would be too small to see (the default for a view name or angles; a camera stays as given unless fit is given); a list of body, feature, component or occurrence ids or body names; or a box {\"min\": [x,y,z], \"max\": [x,y,z]} in mm",
      "items": {
        "maxLength": 1024,
        "minLength": 1,
        "type": "string"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": [
        "string",
        "array",
        "object"
      ]
    },
    "format": {
      "default": "png",
      "description": "png: the shaded picture as an image block; svg: line art, the SVG text in structuredContent.svg (each view's in its entry of views) and paths counting its visible, hidden and highlight paths: black lines in <g id=\"visible\">, dashed ones in <g id=\"hidden\">, the selection blue's in <g id=\"highlight\">, in the picture's pixels (size). Always orthographic (projection perspective is refused); section, overlay, print_colors and edges false are the PNG's. max_bytes counts the SVG's text (default and at most 3 MiB); a larger SVG is refused unless path writes it",
      "enum": [
        "png",
        "svg"
      ],
      "type": "string"
    },
    "hidden": {
      "items": {
        "maxLength": 1024,
        "minLength": 1,
        "type": "string"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    },
    "hidden_edges": {
      "default": false,
      "description": "format svg: also the hidden edges, dashed",
      "type": "boolean"
    },
    "highlight": {
      "description": "References drawn in the selection blue: body, feature, component or occurrence ids or body names (the whole body), face names (F2:side(c1[c4,c2])), edge names (E{...|...}, a line over everything), body/face text (Body1/F2:end(...)), {\"body\", \"face\" or \"edge\", \"occurrence\"} or an entity as ui_state lists it {\"kind\", \"owner\", \"name\"}. One naming nothing drawn is a warning",
      "items": {
        "type": [
          "string",
          "object"
        ]
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": "array"
    },
    "max_bytes": {
      "description": "The returned PNG's largest size in bytes (not its base64): the picture is drawn smaller until it fits. Default 5 MiB. format svg: the SVG text's, default and at most 3 MiB",
      "maximum": 5242880,
      "minimum": 4096,
      "type": "integer"
    },
    "overlay": {
      "additionalProperties": false,
      "description": "overhang, thickness, draft, failed or thickness_analysis, or {\"type\": one of them, with its settings and color \"#rrggbb\"}",
      "maxLength": 18,
      "minLength": 1,
      "properties": {
        "angle": {
          "description": "overhang: degrees from the vertical (default 45); draft: the least draft in degrees (default 1)",
          "maximum": 90,
          "minimum": 0,
          "type": "number"
        },
        "color": {
          "description": "#rrggbb",
          "maxLength": 7,
          "minLength": 7,
          "type": "string"
        },
        "maximum": {
          "description": "thickness_analysis: the thickest wall in mm (default: the Plastic Rules' max_thickness, else none)",
          "minimum": 0,
          "type": "number"
        },
        "minimum": {
          "description": "thickness, thickness_analysis: the thinnest wall in mm (default 0.8; thickness_analysis: the Plastic Rules' min_thickness first)",
          "minimum": 0,
          "type": "number"
        },
        "pull": {
          "description": "draft: the mold's pull direction (default +Z)",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "type": {
          "enum": [
            "overhang",
            "thickness",
            "draft",
            "failed",
            "thickness_analysis"
          ],
          "type": "string"
        },
        "up": {
          "description": "overhang: printed with this direction up (default: the body's print bed face, else +Z)",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "type"
      ],
      "type": [
        "string",
        "object"
      ]
    },
    "overwrite": {
      "default": false,
      "description": "Explicitly allow replacement of an existing file at path",
      "type": "boolean"
    },
    "path": {
      "description": "Also write the PNG at full size to this .png file (format svg: the SVG to an .svg file) in the workspace (refused when the server is read-only)",
      "maxLength": 4096,
      "minLength": 1,
      "type": "string"
    },
    "print_colors": {
      "default": false,
      "description": "Each body in the colors of the filaments it prints with by height, as the filament changes of the plate it prints on say (set_filament_changes; model_reference {\"section\": \"Filament changes at print heights\"}), in place of its appearances: its triangles cut at the layer boundaries, measured up from its lowest point away from its print bed face; the design is not changed",
      "type": "boolean"
    },
    "projection": {
      "description": "Default: the view's own, else perspective",
      "enum": [
        "perspective",
        "orthographic"
      ],
      "type": "string"
    },
    "quality": {
      "default": "fast",
      "description": "fast: shaded and edged as the 3D view shows it; raytrace: the Cycles render worker as mitcad-cli render runs it, with the same camera",
      "enum": [
        "fast",
        "raytrace"
      ],
      "type": "string"
    },
    "samples": {
      "default": 64,
      "description": "raytrace: samples per pixel",
      "maximum": 4096,
      "minimum": 1,
      "type": "integer"
    },
    "section": {
      "description": "A clip plane {\"origin\": [x,y,z], \"normal\": [x,y,z]} in mm: the side the normal points to is cut away, solid bodies capped (their color, hatched), to look inside fits and cavities",
      "type": "object"
    },
    "size": {
      "default": [
        1024,
        768
      ],
      "description": "[width, height] in pixels",
      "items": {
        "maximum": 4096,
        "minimum": 16,
        "type": "integer"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "time_limit_s": {
      "default": 30,
      "description": "raytrace: the most seconds the render may take; it stops with the samples it has",
      "maximum": 600,
      "minimum": 1,
      "type": "number"
    },
    "view": {
      "description": "A view name (home, iso, front, back, left, right, top, bottom, or a named view of the design), {\"azimuth\": deg, \"elevation\": deg} (azimuth about Z from the front, 90 from the right), or a camera {\"eye\": [x,y,z], \"target\": [x,y,z], \"up\": [x,y,z]} in mm with optional height, fov and projection, as the result's camera gives it. Default home",
      "type": [
        "string",
        "object"
      ]
    },
    "views": {
      "description": "Several pictures in one call: each a view (as view takes it) or {\"view\", \"projection\", \"fit\", \"size\", \"section\"} over this call's arguments; structuredContent.views holds each one's camera and size in order, and an image block follows the text for each. Each picture gets max_bytes / count bytes. Not with path",
      "items": {
        "type": [
          "string",
          "object"
        ]
      },
      "maxItems": 8,
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "document"
  ],
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.
