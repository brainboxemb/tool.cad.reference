{
  "referenceBackend": "solidcraft",
  "referenceCategory": "doc",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "doc.open",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/doc.open.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/doc.open.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/doc.open.json)

## Input JSON Schema

Open a file as the design: a SolidCraft design (\`.sc\`, or a \`.solidcraft\` design from an earlier release), a \`.dxf\` or \`.svg\` drawing (a new, unsaved design with an XY sketch, with the units and defaults of \`sketch.insert\_dxf\` and \`sketch.insert\_svg\`), a STEP, IGES, FreeCAD, Rhino, 3MF, STL, OBJ, SprutCAM OSD or glTF file (a new design holding the file as a component named after it, as \`file.insert\_step\` and \`file.insert\_mesh\` make), or a \`.ply\`, \`.pcd\`, \`.e57\`, \`.xyz\`, \`.pts\` or \`.asc\` point cloud (a new design holding it, as \`pointcloud.insert\` makes). The open design is replaced, unless it is not empty: the window opens the file in a tab of its own then, and \`new\_tab\` requests one even for an empty design. When the window reuses an existing tab the reply says \`already\_open: true\`, \`reloaded: false\`, and whether the tab has unsaved changes (\`dirty\`).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | [` OpenPath `](#input-json-schema-type-openpath) | Yes | The file to open; the kind of file is read from its extension. |  |
| ` body_index ` | ` integer \| null ` | No | For a STEP file (\`.step\`, \`.stp\`) read by SolidCraft's own reader: import only the body occurrence with this zero-based index, in the reader's order. A body that cannot be read keeps its index, and each placement of a repeated part has an index of its own. An index past the last, or a file or reader that cannot select, is refused. Default: every body. | default: ` null `; minimum: ` 0 `; format: ` "uint" ` |
| ` color ` | ` string ` \| ` array ` of (` integer `) | No | For a KiCad board only (ignored for other files): the substrate colour. |  |
| ` component_bodies ` | ` string ` | No | For a KiCad board only: mesh (default) or solid STEP component models. | enum: ` ["mesh", "solid"] ` |
| ` components ` | ` boolean ` | No | For a KiCad board only (ignored for other files): the components' 3D models. Default: true. |  |
| ` copper ` | ` string ` \| ` boolean ` | No | For a KiCad board only (ignored for other files): the copper, \`overlay\`, \`none\` or \`mesh\`. Default: overlay. |  |
| ` design_units ` | [` DesignUnits `](#input-json-schema-type-designunits) \| ` null ` | No | For a file of another kind that SolidCraft reads itself: the units the new design it opens as shows lengths in and reads a bare number in; the bodies keep their size. Refused for a design, its backup or a drawing, which keep their own, for a file an importer plugin opens, and with \`split\_to\_files\`. Default: mm. |  |
| ` folder ` | ` boolean \| null ` | No | For a STEP, IGES, FreeCAD or Rhino file (ignored for other files): true puts an import that brings more than one item into the history (its Import feature and the rigid joints holding its parts) into a new history folder named \`Group #N\`. Default: false. | default: ` null ` |
| ` format ` | ` string \| null ` | No | An installed importer plugin to open the file with, as \`plugin\_id.entry\` (see \`plugin.list\`'s \`importers\`). Default: SolidCraft's own reader when it reads the file, else the installed importer that claims its extension. | default: ` null ` |
| ` geometry ` | [` GeometryParam `](#input-json-schema-type-geometryparam) \| ` null ` | No | For an OpenUSD file only (refused for any other): what it brings in, \`meshes\` (its meshes as mesh bodies) or \`exact\` (its exact B-rep where it has one as B-rep bodies of an Import feature, its other meshes as mesh bodies). Default: meshes. |  |
| ` history ` | [` HistoryParam `](#input-json-schema-type-historyparam) \| ` null ` | No | For a FreeCAD file only (ignored for other files): its sketches and features rebuilt as SolidCraft features, or only its solids as one Import feature. Default: features. |  |
| ` holes ` | ` string ` | No | For a KiCad board only (ignored for other files): which drilled holes come in. Default: mounting. | enum: ` ["none", "mounting", "pads", "all"] ` |
| ` linked_bodies ` | ` string ` | No | For a design saved without the bodies of its linked designs (\`file.save\`'s \`linked\_bodies: false\`): which linked design files are read for those bodies as it opens. all (the default): every one the caller may read. folder: only those in the design's own folder or below it; the other links have no bodies until \`component.update\_links\` reads them. The reply's warnings name each link that was not read. | enum: ` ["all", "folder"] ` |
| ` max_points ` | [` MaxPoints `](#input-json-schema-type-maxpoints) \| ` null ` | No | For a point cloud file only (ignored for other files): the most points kept. Default: 5000000. |  |
| ` names ` | [` NamesParam `](#input-json-schema-type-namesparam) \| ` null ` | No | For a STEP, IGES, FreeCAD or Rhino file only (refused for any other): what the bodies are named after. Default: auto. |  |
| ` new_tab ` | ` boolean \| null ` | No | true opens the file in a tab of its own, after the active one, and shows it, even when the active design is empty: the design that was open stays open, as it was. A design that is already open in a tab is shown instead, as the same file opened twice is. A person at the window who is in the middle of something (a dialog, a tool) gets the tab behind the active one: \`document.list\` says which design is active. Only a window with design tabs has them: the command line and headless servers refuse it. Default: false. | default: ` null ` |
| ` options ` | ` not specified ` | No | For a file an importer plugin opens: its declared options. Default: its defaults. | default: ` null ` |
| ` origin ` | ` boolean \| null ` | No | For a 3MF, STL, OBJ or glTF file only (refused for any other): true moves the mesh so its box is centred on X and Y with its base on Z = 0. Default: false. | default: ` null ` |
| ` overwrite ` | ` boolean \| null ` | No | With \`split\_to\_files\`: replace an existing \`.sc\` at the same path. Default: false. | default: ` null ` |
| ` pmi ` | ` boolean \| null ` | No | For a STEP file (\`.step\`, \`.stp\`) read by SolidCraft's own reader (ignored for other files): true brings in its semantic PMI, datums and geometric tolerances, as model annotations on a new annotation plane, as \`file.insert\_step\` does. Default: false. | default: ` null ` |
| ` read_only ` | ` boolean \| null ` | No | For a design: saving to its own file is refused (\`file.save\_as\` keeps the changes elsewhere); \`read\_only: true\` sets a clean already-open tab read-only when reused, or opens a separate tab if it has unsaved edits. Default: false. | default: ` null ` |
| ` reader ` | [` ReaderParam `](#input-json-schema-type-readerparam) \| ` null ` | No | For a STEP (\`.step\`, \`.stp\`), IGES (\`.igs\`, \`.iges\`), FreeCAD or Rhino file (ignored for other files): which reader reads it. Default: solidcraft. |  |
| ` representation ` | ` string ` | No | For a KiCad board only (ignored for other files): \`mesh\`. |  |
| ` reuse_import ` | ` boolean \| null ` | No | For a STEP or IGES file: false recomputes the import without reading or writing the local saved-model cache. For a design whose file keeps no model this build takes: false rebuilds it without reading or writing the model this build kept for it. Default: true. | default: ` null ` |
| ` silkscreen ` | ` boolean ` | No | For a KiCad board only (ignored for other files): the silkscreen. Default: true. |  |
| ` solder_mask ` | ` string ` | No | For a KiCad board only: \`none\` (default) or \`mesh\`, front and back solder mask with openings. | enum: ` ["none", "mesh"] ` |
| ` split_folder ` | ` string \| null ` | No | With \`split\_to\_files\`: folder for the written \`.sc\` files. Default: the STEP file's directory. | default: ` null ` |
| ` split_to_files ` | ` boolean \| null ` | No | For a STEP file (\`.step\` / \`.stp\`): write each leaf product and assembly node as its own \`.sc\` under \`split\_folder\`, then open the top assembly. Default: false. | default: ` null ` |
| ` stackup ` | ` string ` | No | For a KiCad board: off (default) or exact stackup dimensions. | enum: ` ["off", "exact"] ` |
| ` structure ` | ` boolean \| null ` | No | With \`split\_to\_files\`: keep each linked assembly's components (\`structure: true\`, the default when splitting). False: each linked assembly is one component holding all its bodies. Refused without \`split\_to\_files\`. | default: ` null ` |
| ` svg_placement ` | [` SvgPlacement `](#input-json-schema-type-svgplacement) \| ` null ` | No | For an SVG opened with SolidCraft's reader: placement in the new XY sketch. |  |
| ` tab ` | ` integer \| null ` | No | The desktop app only (ignored elsewhere): open the file as a design in a new tab at this place among the tabs (0 the first, past the last at the end), never in place of the design shown; a design already open shows its tab instead. Given with \`new\_tab\`, the place wins. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` thickness ` | ` number ` | No | For a KiCad board only (ignored for other files): its thickness in mm. Default: the board's. | maximum: ` 1000 `; exclusiveMinimum: ` 0 ` |
| ` units ` | [` CloudUnits `](#input-json-schema-type-cloudunits) \| ` null ` | No | For a point cloud, STL, OBJ or PLY file: the unit its coordinates are in, scaled to millimetres as it is read (refused for a 3MF or glTF file, which states its own; ignored for other files). Default: mm. |  |
| ` unlocked ` | ` boolean \| null ` | No | For an imported assembly (a STEP, IGES, glTF file and the like): true leaves its parts free, as \`component.unlock\` does, so each can be moved at once. Ignored for other files and with \`split\_to\_files\`. Default: false: a rigid group holds them where the file has them. | default: ` null ` |
| ` up ` | [` UpParam `](#input-json-schema-type-upparam) \| ` null ` | No | For a STEP, IGES, FreeCAD, Rhino or glTF file only (refused for any other): which way is up in the file. Default: z for STEP, IGES, FreeCAD and Rhino, y for glTF. |  |
| ` verify ` | ` boolean \| null ` | No | For a design: verify its signature (if it has one) and report it. Default: false: the design opens without spending the time a full verification takes. | default: ` null ` |


### Structure: ` color `

- ` anyOf 1 ` — ` string `: #rrggbb
- ` anyOf 2 ` — ` array ` of (` integer `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 255 `

### Structure: ` copper `

- ` anyOf 1 ` — ` string `: enum: ` ["none", "overlay", "mesh"] `
- ` anyOf 2 ` — ` boolean `

### Structure: ` design_units `

- ` anyOf 1 ` — [` DesignUnits `](#input-json-schema-type-designunits)
- ` anyOf 2 ` — ` null `

### Structure: ` geometry `

- ` anyOf 1 ` — [` GeometryParam `](#input-json-schema-type-geometryparam)
- ` anyOf 2 ` — ` null `

### Structure: ` history `

- ` anyOf 1 ` — [` HistoryParam `](#input-json-schema-type-historyparam)
- ` anyOf 2 ` — ` null `

### Structure: ` max_points `

- ` anyOf 1 ` — [` MaxPoints `](#input-json-schema-type-maxpoints)
- ` anyOf 2 ` — ` null `

### Structure: ` names `

- ` anyOf 1 ` — [` NamesParam `](#input-json-schema-type-namesparam)
- ` anyOf 2 ` — ` null `

### Structure: ` reader `

- ` anyOf 1 ` — [` ReaderParam `](#input-json-schema-type-readerparam)
- ` anyOf 2 ` — ` null `

### Structure: ` svg_placement `

- ` anyOf 1 ` — [` SvgPlacement `](#input-json-schema-type-svgplacement)
- ` anyOf 2 ` — ` null `

### Structure: ` units `

- ` anyOf 1 ` — [` CloudUnits `](#input-json-schema-type-cloudunits)
- ` anyOf 2 ` — ` null `

### Structure: ` up `

- ` anyOf 1 ` — [` UpParam `](#input-json-schema-type-upparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleDegrees

` number `

An angle in degrees.


#### Input JSON Schema type CloudUnits

` string `

The file's length unit. Matching ignores case. enum: ` ["mm", "cm", "m", "in", "ft"] `


#### Input JSON Schema type DesignUnits

` string `

The units the design shows lengths in. enum: ` ["mm", "cm", "m", "in", "ft"] `


#### Input JSON Schema type DrawingAlign

` string `

What \`at\` places: "origin" (the file's origin goes there) or "center" (the drawing's middle goes there, and it turns and scales about it). Lower case only. enum: ` ["origin", "center"] `


#### Input JSON Schema type GeometryParam

` string `

For an OpenUSD file: meshes (the default) reads its meshes as mesh bodies; exact reads its exact B-rep where it has one as B-rep bodies of an Import feature, and only its meshes with no B-rep as mesh bodies. Matching ignores case and surrounding spaces. pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([mM][eE][sS][hH][eE][sS]\|[eE][xX][aA][cC][tT])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


#### Input JSON Schema type HistoryParam

` "features" ` \| ` "solids" `

\`history\` of \`doc.open\`: rebuild a FreeCAD file's sketches and features, or bring in only its solids.

- ` oneOf 1 ` — ` "features" `: The file's sketches and features, when every one rebuilds and they build what the file holds; otherwise the solids come in with a warning.
- ` oneOf 2 ` — ` "solids" `: Only the file's solids, as one Import feature.

#### Input JSON Schema type MaxPoints

` integer `

Most points kept; a larger file is thinned evenly. minimum: ` 1 `; maximum: ` 20000000 `


#### Input JSON Schema type NamesParam

` string `

auto (the default) keeps meaningful solid names and replaces placeholders with the nearest named product, else the instance's; solid is the solid's own name; product the part's name; instance the occurrence's name, else the product's. Matching ignores case and surrounding spaces. enum: ` ["auto", "solid", "product", "instance"] `


#### Input JSON Schema type OpenPath

` string `

A file path: text with a character that is not white space, under 4096 bytes long (the schema's maxLength counts characters). minLength: ` 1 `; maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `


#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type ReaderParam

` string `

solidcraft (the default) is SolidCraft's own STEP or IGES reader, which keeps the STEP text (an IGES file is restated as STEP; a FreeCAD or Rhino file is restated as STEP by cadmpeg's STEP writer first); cadmpeg reads cadmpeg's model straight into B-rep records, with no STEP text in between (a STEP or IGES file decoded by cadmpeg's STEP or IGES decoder), to compare the two. A Creo file is always read by cadmpeg straight into B-rep records. Matching ignores case and surrounding spaces. enum: ` ["solidcraft", "cadmpeg"] `


#### Input JSON Schema type SvgPlacement

` object `

The placement and reading options shared with \`sketch.insert\_svg\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` align ` | [` DrawingAlign `](#input-json-schema-type-drawingalign) \| ` null ` | No | The anchor: the file's origin or the drawing's middle. Default: origin. |  |
| ` angle ` | [` AngleDegrees `](#input-json-schema-type-angledegrees) \| ` null ` | No | Counter-clockwise rotation about the anchor, in degrees. Default: 0. |  |
| ` at ` | [` Point2 `](#input-json-schema-type-point2) \| ` null ` | No | Where the anchor goes, in millimetres. Default: \[0, 0\]. |  |
| ` dpi ` | ` number \| null ` | No | The resolution used to interpret SVG pixels. Default: 96 dpi. | format: ` "double" ` |
| ` flip_x ` | ` boolean \| null ` | No | Mirror left to right about the anchor before turning. Default: false. |  |
| ` flip_y ` | ` boolean \| null ` | No | Mirror top to bottom about the anchor before turning. Default: false. |  |
| ` scale ` | ` number \| null ` | No | Size factor. Default: 1. | format: ` "double" ` |
| ` simplify ` | ` number \| null ` | No | How far in millimetres simplification may deviate from the outline. Default: 0. | format: ` "double" ` |


#### Input JSON Schema type UpParam

` string `

z keeps the file's axes (the default); y says the file has Y up, so what it brings is turned a quarter turn about X, its Y becoming Z. Matching ignores case and surrounding spaces. enum: ` ["z", "y"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "AngleDegrees": {
      "description": "An angle in degrees.",
      "type": "number"
    },
    "CloudUnits": {
      "description": "The file's length unit. Matching ignores case.",
      "enum": [
        "mm",
        "cm",
        "m",
        "in",
        "ft"
      ],
      "type": "string"
    },
    "DesignUnits": {
      "description": "The units the design shows lengths in.",
      "enum": [
        "mm",
        "cm",
        "m",
        "in",
        "ft"
      ],
      "type": "string"
    },
    "DrawingAlign": {
      "description": "What `at` places: \"origin\" (the file's origin goes there) or \"center\" (the drawing's middle goes there, and it turns and scales about it). Lower case only.",
      "enum": [
        "origin",
        "center"
      ],
      "type": "string"
    },
    "GeometryParam": {
      "description": "For an OpenUSD file: meshes (the default) reads its meshes as mesh bodies; exact reads its exact B-rep where it has one as B-rep bodies of an Import feature, and only its meshes with no B-rep as mesh bodies. Matching ignores case and surrounding spaces.",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([mM][eE][sS][hH][eE][sS]|[eE][xX][aA][cC][tT])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    "HistoryParam": {
      "description": "`history` of `doc.open`: rebuild a FreeCAD file's sketches and features, or bring in only\nits solids.",
      "oneOf": [
        {
          "const": "features",
          "description": "The file's sketches and features, when every one rebuilds and they build what the file\nholds; otherwise the solids come in with a warning.",
          "type": "string"
        },
        {
          "const": "solids",
          "description": "Only the file's solids, as one Import feature.",
          "type": "string"
        }
      ]
    },
    "MaxPoints": {
      "description": "Most points kept; a larger file is thinned evenly.",
      "maximum": 20000000,
      "minimum": 1,
      "type": "integer"
    },
    "NamesParam": {
      "description": "auto (the default) keeps meaningful solid names and replaces placeholders with the nearest named product, else the instance's; solid is the solid's own name; product the part's name; instance the occurrence's name, else the product's. Matching ignores case and surrounding spaces.",
      "enum": [
        "auto",
        "solid",
        "product",
        "instance"
      ],
      "type": "string"
    },
    "OpenPath": {
      "description": "A file path: text with a character that is not white space, under 4096 bytes long (the schema's maxLength counts characters).",
      "maxLength": 4095,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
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
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
    },
    "ReaderParam": {
      "description": "solidcraft (the default) is SolidCraft's own STEP or IGES reader, which keeps the STEP text (an IGES file is restated as STEP; a FreeCAD or Rhino file is restated as STEP by cadmpeg's STEP writer first); cadmpeg reads cadmpeg's model straight into B-rep records, with no STEP text in between (a STEP or IGES file decoded by cadmpeg's STEP or IGES decoder), to compare the two. A Creo file is always read by cadmpeg straight into B-rep records. Matching ignores case and surrounding spaces.",
      "enum": [
        "solidcraft",
        "cadmpeg"
      ],
      "type": "string"
    },
    "SvgPlacement": {
      "additionalProperties": false,
      "description": "The placement and reading options shared with `sketch.insert_svg`.",
      "properties": {
        "align": {
          "anyOf": [
            {
              "$ref": "#/$defs/DrawingAlign"
            },
            {
              "type": "null"
            }
          ],
          "description": "The anchor: the file's origin or the drawing's middle. Default: origin."
        },
        "angle": {
          "anyOf": [
            {
              "$ref": "#/$defs/AngleDegrees"
            },
            {
              "type": "null"
            }
          ],
          "description": "Counter-clockwise rotation about the anchor, in degrees. Default: 0."
        },
        "at": {
          "anyOf": [
            {
              "$ref": "#/$defs/Point2"
            },
            {
              "type": "null"
            }
          ],
          "description": "Where the anchor goes, in millimetres. Default: [0, 0]."
        },
        "dpi": {
          "description": "The resolution used to interpret SVG pixels. Default: 96 dpi.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "flip_x": {
          "description": "Mirror left to right about the anchor before turning. Default: false.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "flip_y": {
          "description": "Mirror top to bottom about the anchor before turning. Default: false.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "scale": {
          "description": "Size factor. Default: 1.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "simplify": {
          "description": "How far in millimetres simplification may deviate from the outline. Default: 0.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "UpParam": {
      "description": "z keeps the file's axes (the default); y says the file has Y up, so what it brings is turned a quarter turn about X, its Y becoming Z. Matching ignores case and surrounding spaces.",
      "enum": [
        "z",
        "y"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Open a file as the design: a SolidCraft design (`.sc`, or a `.solidcraft` design from an\nearlier release), a `.dxf` or `.svg` drawing (a new, unsaved design with an XY sketch, with\nthe units and defaults of `sketch.insert_dxf` and `sketch.insert_svg`), a STEP, IGES,\nFreeCAD, Rhino, 3MF, STL, OBJ, SprutCAM OSD or glTF file (a new design holding the file as a component\nnamed after it, as `file.insert_step` and `file.insert_mesh` make), or a `.ply`, `.pcd`,\n`.e57`, `.xyz`, `.pts` or `.asc` point cloud (a new design holding it, as `pointcloud.insert`\nmakes). The open design is replaced, unless it is not empty: the window opens the file in a\ntab of its own then, and `new_tab` requests one even for an empty design. When the\nwindow reuses an existing tab the reply says `already_open: true`, `reloaded: false`,\nand whether the tab has unsaved changes (`dirty`).",
  "properties": {
    "body_index": {
      "default": null,
      "description": "For a STEP file (`.step`, `.stp`) read by SolidCraft's own reader: import only the body\noccurrence with this zero-based index, in the reader's order. A body that cannot be read\nkeeps its index, and each placement of a repeated part has an index of its own. An index\npast the last, or a file or reader that cannot select, is refused. Default: every body.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "color": {
      "anyOf": [
        {
          "description": "#rrggbb",
          "type": "string"
        },
        {
          "items": {
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      ],
      "description": "For a KiCad board only (ignored for other files): the substrate colour."
    },
    "component_bodies": {
      "description": "For a KiCad board only: mesh (default) or solid STEP component models.",
      "enum": [
        "mesh",
        "solid"
      ],
      "type": "string"
    },
    "components": {
      "description": "For a KiCad board only (ignored for other files): the components' 3D models. Default: true.",
      "type": "boolean"
    },
    "copper": {
      "anyOf": [
        {
          "enum": [
            "none",
            "overlay",
            "mesh"
          ],
          "type": "string"
        },
        {
          "type": "boolean"
        }
      ],
      "description": "For a KiCad board only (ignored for other files): the copper, `overlay`, `none` or `mesh`.\nDefault: overlay."
    },
    "design_units": {
      "anyOf": [
        {
          "$ref": "#/$defs/DesignUnits"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a file of another kind that SolidCraft reads itself: the units the new design it opens as\nshows lengths in and reads a bare number in; the bodies keep their size. Refused for a\ndesign, its backup or a drawing, which keep their own, for a file an importer plugin opens,\nand with `split_to_files`. Default: mm."
    },
    "folder": {
      "default": null,
      "description": "For a STEP, IGES, FreeCAD or Rhino file (ignored for other files): true puts an import that\nbrings more than one item into the history (its Import feature and the rigid joints holding\nits parts) into a new history folder named `Group #N`. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "format": {
      "default": null,
      "description": "An installed importer plugin to open the file with, as `plugin_id.entry` (see `plugin.list`'s\n`importers`). Default: SolidCraft's own reader when it reads the file, else the installed\nimporter that claims its extension.",
      "type": [
        "string",
        "null"
      ]
    },
    "geometry": {
      "anyOf": [
        {
          "$ref": "#/$defs/GeometryParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "For an OpenUSD file only (refused for any other): what it brings in, `meshes` (its meshes\nas mesh bodies) or `exact` (its exact B-rep where it has one as B-rep bodies of an Import\nfeature, its other meshes as mesh bodies). Default: meshes."
    },
    "history": {
      "anyOf": [
        {
          "$ref": "#/$defs/HistoryParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a FreeCAD file only (ignored for other files): its sketches and features rebuilt as\nSolidCraft features, or only its solids as one Import feature. Default: features."
    },
    "holes": {
      "description": "For a KiCad board only (ignored for other files): which drilled holes come in. Default:\nmounting.",
      "enum": [
        "none",
        "mounting",
        "pads",
        "all"
      ],
      "type": "string"
    },
    "linked_bodies": {
      "description": "For a design saved without the bodies of its linked designs (`file.save`'s\n`linked_bodies: false`): which linked design files are read for those bodies as it opens.\nall (the default): every one the caller may read. folder: only those in the design's own\nfolder or below it; the other links have no bodies until `component.update_links` reads\nthem. The reply's warnings name each link that was not read.",
      "enum": [
        "all",
        "folder"
      ],
      "type": "string"
    },
    "max_points": {
      "anyOf": [
        {
          "$ref": "#/$defs/MaxPoints"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a point cloud file only (ignored for other files): the most points kept. Default:\n5000000."
    },
    "names": {
      "anyOf": [
        {
          "$ref": "#/$defs/NamesParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a STEP, IGES, FreeCAD or Rhino file only (refused for any other): what the bodies are\nnamed after. Default: auto."
    },
    "new_tab": {
      "default": null,
      "description": "true opens the file in a tab of its own, after the active one, and shows it, even when the\nactive design is empty: the design that was open stays open, as it was. A design that is\nalready open in a tab is shown instead, as the same file opened twice is. A person at the\nwindow who is in the middle of something (a dialog, a tool) gets the tab behind the active\none: `document.list` says which design is active. Only a window with design tabs has them:\nthe command line and headless servers refuse it. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "options": {
      "default": null,
      "description": "For a file an importer plugin opens: its declared options. Default: its defaults."
    },
    "origin": {
      "default": null,
      "description": "For a 3MF, STL, OBJ or glTF file only (refused for any other): true moves the mesh so its\nbox is centred on X and Y with its base on Z = 0. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "overwrite": {
      "default": null,
      "description": "With `split_to_files`: replace an existing `.sc` at the same path. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "path": {
      "$ref": "#/$defs/OpenPath",
      "description": "The file to open; the kind of file is read from its extension."
    },
    "pmi": {
      "default": null,
      "description": "For a STEP file (`.step`, `.stp`) read by SolidCraft's own reader (ignored for other files):\ntrue brings in its semantic PMI, datums and geometric tolerances, as model annotations on a\nnew annotation plane, as `file.insert_step` does. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "read_only": {
      "default": null,
      "description": "For a design: saving to its own file is refused (`file.save_as` keeps the changes\nelsewhere); `read_only: true` sets a clean already-open tab read-only when reused, or opens\na separate tab if it has unsaved edits. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "reader": {
      "anyOf": [
        {
          "$ref": "#/$defs/ReaderParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a STEP (`.step`, `.stp`), IGES (`.igs`, `.iges`), FreeCAD or Rhino file (ignored for\nother files): which reader reads it.\nDefault: solidcraft."
    },
    "representation": {
      "description": "For a KiCad board only (ignored for other files): `mesh`.",
      "type": "string"
    },
    "reuse_import": {
      "default": null,
      "description": "For a STEP or IGES file: false recomputes the import without reading or writing the local\nsaved-model cache. For a design whose file keeps no model this build takes: false rebuilds\nit without reading or writing the model this build kept for it. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "silkscreen": {
      "description": "For a KiCad board only (ignored for other files): the silkscreen. Default: true.",
      "type": "boolean"
    },
    "solder_mask": {
      "description": "For a KiCad board only: `none` (default) or `mesh`, front and back solder mask with openings.",
      "enum": [
        "none",
        "mesh"
      ],
      "type": "string"
    },
    "split_folder": {
      "default": null,
      "description": "With `split_to_files`: folder for the written `.sc` files. Default: the STEP file's directory.",
      "type": [
        "string",
        "null"
      ]
    },
    "split_to_files": {
      "default": null,
      "description": "For a STEP file (`.step` / `.stp`): write each leaf product and assembly node as its\nown `.sc` under `split_folder`, then open the top assembly. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "stackup": {
      "description": "For a KiCad board: off (default) or exact stackup dimensions.",
      "enum": [
        "off",
        "exact"
      ],
      "type": "string"
    },
    "structure": {
      "default": null,
      "description": "With `split_to_files`: keep each linked assembly's components (`structure: true`, the\ndefault when splitting). False: each linked assembly is one component holding all its\nbodies. Refused without `split_to_files`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "svg_placement": {
      "anyOf": [
        {
          "$ref": "#/$defs/SvgPlacement"
        },
        {
          "type": "null"
        }
      ],
      "description": "For an SVG opened with SolidCraft's reader: placement in the new XY sketch."
    },
    "tab": {
      "default": null,
      "description": "The desktop app only (ignored elsewhere): open the file as a design in a new tab at this\nplace among the tabs (0 the first, past the last at the end), never in place of the design\nshown; a design already open shows its tab instead. Given with `new_tab`, the place wins.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "thickness": {
      "description": "For a KiCad board only (ignored for other files): its thickness in mm. Default: the board's.",
      "exclusiveMinimum": 0,
      "maximum": 1000,
      "type": "number"
    },
    "units": {
      "anyOf": [
        {
          "$ref": "#/$defs/CloudUnits"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a point cloud, STL, OBJ or PLY file: the unit its coordinates are in, scaled to\nmillimetres as it is read (refused for a 3MF or glTF file, which states its own; ignored\nfor other files). Default: mm."
    },
    "unlocked": {
      "default": null,
      "description": "For an imported assembly (a STEP, IGES, glTF file and the like): true leaves its parts free,\nas `component.unlock` does, so each can be moved at once. Ignored for other files and with\n`split_to_files`. Default: false: a rigid group holds them where the file has them.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "up": {
      "anyOf": [
        {
          "$ref": "#/$defs/UpParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a STEP, IGES, FreeCAD, Rhino or glTF file only (refused for any other): which way is up\nin the file. Default: z for STEP, IGES, FreeCAD and Rhino, y for glTF."
    },
    "verify": {
      "default": null,
      "description": "For a design: verify its signature (if it has one) and report it. Default: false: the\ndesign opens without spending the time a full verification takes.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "path"
  ],
  "title": "OpenParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`doc.open\` replies: what it opened and, in the desktop window, whether the design opened behind the one shown. The engine never adds \`background\` or \`note\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` background ` | ` boolean ` | No | True when the window opened the design behind the one shown: the in-app Assistant, with Follow tabs opened by the Assistant off, goes on with it in its background tab, where commands that need the design on screen are refused. Left out when the design is shown. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | With \`background\`: why the design is not shown and what that means for the next commands. |  |


### Referenced types

#### Output JSON Schema type ImportedDesign

` object `

What an importer made: the new design, and what it could not carry over.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes | How many bodies it has. | minimum: ` 0 `; format: ` "uint" ` |
| ` errors ` | ` integer ` | Yes | How many of them failed to evaluate. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` integer ` | Yes | How many features the design has. | minimum: ` 0 `; format: ` "uint" ` |
| ` format ` | ` string ` | Yes | The importer that read it, as \`plugin\_id.entry\`. |  |
| ` loss_report ` | [` LossReport `](#output-json-schema-type-lossreport) | Yes | What could not be carried over: a summary and one item per loss. |  |
| ` name ` | ` string ` | Yes | The new design's name. |  |
| ` path ` | ` string ` | Yes | The file imported. |  |
| ` plugin ` | ` string ` | Yes | That importer plugin's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


#### Output JSON Schema type LossItem

` object `

One thing an importer could not carry over as it was.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` message ` | ` string ` | Yes |  |  |
| ` severity ` | [` LossSeverity `](#output-json-schema-type-lossseverity) | Yes |  |  |
| ` subject ` | ` string ` | Yes | What it is about: a feature, body or part name. May be empty. | default: ` "" ` |
| ` code ` | ` string ` | No | The importer's stable code for this kind of loss, for bug reports. Shown under Details. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` title ` | ` string ` | No | What kind of loss it is, in the user's words, the same for every item of that kind ("Parts of the file kept as they are"): the host shows one line per title with its count. May be empty; the item then stands on its own. |  |


#### Output JSON Schema type LossReport

` object `

What an importer returns besides the design: what it could not carry over. The host shows the summary and items to the user; \`details\` is the importer's own data, kept for programs.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` items ` | ` array ` of ([` LossItem `](#output-json-schema-type-lossitem)) | Yes |  | default: ` [] ` |
| ` summary ` | ` string ` | Yes |  | default: ` "" ` |
| ` details ` | ` any ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LossSeverity

` string `

How bad one loss is: kept with a note, carried over in a lesser form, or left out. enum: ` ["info", "degraded", "dropped"] `


#### Output JSON Schema type NewerFileReport

` object `

What \`doc.open\` says about a design a newer SolidCraft saved.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` format ` | ` integer ` | Yes | The design file format it was saved in. | minimum: ` 0 `; format: ` "uint32" ` |
| ` not_understood ` | ` array ` of (` string `) | Yes | What this version couldn't read, by name; saving keeps it. |  |
| ` notice ` | ` string ` | Yes | What to tell the user. |  |
| ` reads_up_to ` | ` integer ` | Yes | The newest format this version reads. | minimum: ` 0 `; format: ` "uint32" ` |
| ` unknown_changes ` | ` array ` of (` string `) | Yes | The format changes it names that this version doesn't know. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type OpenElsewhere

` object `

Another SolidCraft that has the design open, from its lock file.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` app ` | ` string ` | Yes | The SolidCraft version that holds the lock. |  |
| ` host ` | ` string ` | Yes | The computer's name. |  |
| ` opened ` | ` integer ` | Yes | When it opened the design (Unix seconds). | minimum: ` 0 `; format: ` "uint64" ` |
| ` user ` | ` string ` | Yes | The user's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type OpenFileResult

` object `

What \`drawing.open\_file\` returns, and \`doc.open\` with a drawing file as \`drawing\_file\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` design ` | ` string ` | Yes | The design file it draws. |  |
| ` drawing ` | ` string ` | Yes | The drawing's id in the design, now the drawing open. |  |
| ` name ` | ` string ` | Yes | The drawing's name. |  |
| ` path ` | ` string ` | Yes | The drawing file. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


#### Output JSON Schema type OpenedDesign

` object `

What \`doc.open\` returns when it loads a design from its file.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` errors ` | ` integer ` | Yes | How many of them failed to evaluate. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` integer ` | Yes | How many features the design has. | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes | The design's name. |  |
| ` path ` | ` string ` | Yes | The file opened. |  |
| ` print_faces_left_out ` | ` array ` of (` string `) | Yes | The bodies the opened design shows, by their shown names (each placement of a component by its own), whose print faces (\`body.print\_face\`) the file held and the design opened without, because print faces are not kept (#11512). Empty when there were none or they are kept. |  |
| ` drawing_file ` | [` OpenFileResult `](#output-json-schema-type-openfileresult) \| ` null ` | No | Only when a drawing file (\`.scdwg\`) was opened: the drawing, now open on the design it draws. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` link_warning ` | ` string \| null ` | No | The component dependency check's warning, also included in \`warnings\`. |  |
| ` newer_file ` | [` NewerFileReport `](#output-json-schema-type-newerfilereport) \| ` null ` | No | Only when a newer SolidCraft saved the design: it opened all the same, and what this version can't read is named here and kept by saving. |  |
| ` open_elsewhere ` | [` OpenElsewhere `](#output-json-schema-type-openelsewhere) \| ` null ` | No | Only when another SolidCraft has the design open (its lock file is fresh). |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` read_only ` | ` boolean \| null ` | No | Only with \`read\_only\`, or when the file is read-only on disk: true. |  |
| ` read_only_on_disk ` | ` boolean \| null ` | No | Only when the design opened read-only because its file is read-only on disk (a file a PDM checked in, mode 444, or the read-only attribute on Windows): true. |  |
| ` signature ` | [` SignatureReport `](#output-json-schema-type-signaturereport) \| ` null ` | No | With \`verify: true\`, when the file carries a signature: what verification found. |  |
| ` warnings ` | ` array \| null ` | No | Notices about component link cycles, then with \`newer\_file\` its notice and a line for each part this version didn't read. Also what reading a linked design said, and, when a lock file left by an app that is gone (its process ended, its process id now belongs to another program, or it was not refreshed for three minutes) stood beside the design, a line saying so and whether it was removed (it is left in place when the design opens read-only). |  |


#### Output JSON Schema type OpenedDrawing

` object `

What \`doc.open\` returns for a \`.dxf\` or \`.svg\` drawing: what \`sketch.insert\_dxf\` or \`sketch.insert\_svg\` returned for it, and the new design's.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` created_sketch ` | ` integer \| null ` | Yes | The sketch made for it; null when one was already being edited. | minimum: ` 0 `; format: ` "uint64" ` |
| ` curves ` | ` integer ` | Yes | How many curves were added. | minimum: ` 0 `; format: ` "uint" ` |
| ` errors ` | ` integer ` | Yes | How many of them failed to evaluate. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` integer ` | Yes | How many features the design has. | minimum: ` 0 `; format: ` "uint" ` |
| ` info ` | ` not specified ` | Yes | The sketch's solve report, \`\{solved, dof\}\`, or null when it has none. |  |
| ` name ` | ` string ` | Yes | The design's name. |  |
| ` path ` | ` string ` | Yes | The file opened. |  |
| ` sketch ` | ` integer ` | Yes | The sketch that holds the drawing. | minimum: ` 0 `; format: ` "uint64" ` |
| ` texts ` | ` integer ` | Yes | How many texts were added. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of (` string `) | No | Warnings from the drawing importer (for example, unmirrored text letters on a single flip). |  |


#### Output JSON Schema type OpenedFile

` object `

What \`doc.open\` returns for a STEP, IGES, FreeCAD, Rhino, 3MF, STL, OBJ or glTF file.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies the file made, by name. |  |
| ` component ` | ` integer ` | Yes | The component made for the file (its id); it is the one being worked in. | minimum: ` 0 `; format: ` "uint64" ` |
| ` component_name ` | ` string ` | Yes | The component's name. |  |
| ` errors ` | ` integer ` | Yes | How many of them failed to evaluate. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` integer ` | Yes | How many features the design has. | minimum: ` 0 `; format: ` "uint" ` |
| ` occurrence ` | ` integer \| null ` | Yes | The component's occurrence in the design; null when it has none. | minimum: ` 0 `; format: ` "uint64" ` |
| ` path ` | ` string ` | Yes | The file opened. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What the reading could not carry over, then each part SMLib's check of the parts finds needs repair (when the session waits for that check). |  |
| ` board_path ` | ` string \| null ` | No | A KiCad PCB opened from a project file: the board file that was read. |  |
| ` board_solid ` | ` boolean \| null ` | No | A KiCad PCB whose substrate came in as a solid rather than a mesh. |  |
| ` content_sha256 ` | ` string \| null ` | No | STEP and IGES only: the SHA-256 of the file's exact bytes, as lower-case hex. |  |
| ` exporter ` | ` string \| null ` | No | STEP and IGES only, when the program that wrote the file is known to have a fixed up direction: its name. |  |
| ` exporter_up ` | ` string \| null ` | No | With \`exporter\`: the direction that program's files have up, \`z\` or \`y\`. |  |
| ` features_added ` | ` array \| null ` | No | A FreeCAD file only, with \`history\`: the ids of the features the rebuild added (with \`sketches\`, the sketches). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` history ` | ` string \| null ` | No | A FreeCAD file only: \`"features"\` when its sketches and features were rebuilt; \`"sketches"\` when its sketches came in beside its solids, or alone when it has none; absent when its solids came in alone as one Import feature. |  |
| ` import_reused ` | ` boolean \| null ` | No | STEP and IGES only: true when an unchanged earlier import was reused from the local saved-model cache, false when the file was imported afresh. |  |
| ` moved_to_origin ` | ` array \| null ` | No | A mesh file opened with \`origin\`: the shift \[x, y, z\] that moved it to the origin. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` pmi ` | [` PmiRead `](#output-json-schema-type-pmiread) \| ` null ` | No | A STEP file opened with \`pmi: true\`: what of its semantic PMI came in. |  |
| ` representations ` | ` array ` of ([` StepRepresentation `](#output-json-schema-type-steprepresentation)) | No | A STEP file that gives several shapes of a part, naming all but one as alternatives: every shape of each such part, and which one its bodies come from. |  |
| ` rigid_members ` | ` integer \| null ` | No | How many occurrences the import's rigid group holds together; only when there are subcomponents. | minimum: ` 0 `; format: ` "uint" ` |
| ` stand_up ` | ` integer \| null ` | No | Only when \`up\` turned the file Y up to Z up: the occurrence that was turned. | minimum: ` 0 `; format: ` "uint64" ` |
| ` step_tasks ` | ` array ` of ([` StepTask `](#output-json-schema-type-steptask)) | No | Source work instructions from an AP242 Edition 4 text file. See \`file.insert\_step\`. |  |
| ` subcomponents ` | ` integer \| null ` | No | How many components below it an assembly's parts and sub-assemblies made; only when there are some. | minimum: ` 0 `; format: ` "uint" ` |
| ` system ` | ` string \| null ` | No | STEP and IGES only: the system that wrote the file, as its header says. |  |


#### Output JSON Schema type OpenedPointCloud

` object `

What \`doc.open\` returns for a point cloud file.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bounds ` | ` array \| null ` | Yes | The box round the cloud in the design, \`\[\[x, y, z\], \[x, y, z\]\]\` in mm; null for no points. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` cloud ` | ` integer ` | Yes | The cloud's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` errors ` | ` integer ` | Yes | Always 0. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` integer ` | Yes | Always 0: a point cloud is not a feature. | minimum: ` 0 `; format: ` "uint" ` |
| ` path ` | ` string ` | Yes | The file opened. |  |
| ` points ` | ` integer ` | Yes | How many points were kept. | minimum: ` 0 `; format: ` "uint" ` |
| ` source_points ` | ` integer ` | Yes | How many points the file has. | minimum: ` 0 `; format: ` "uint64" ` |
| ` warnings ` | ` array ` of (` string `) | Yes | What the reading could not carry over. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


#### Output JSON Schema type PmiRead

` object `

What \`file.insert\_step\` with \`pmi: true\` brought in of the file's semantic PMI.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` datums ` | ` integer ` | Yes | Datums added, each on its datum feature's faces or edges. | minimum: ` 0 `; format: ` "uint" ` |
| ` tolerances ` | ` integer ` | Yes | Feature control frames added. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` not_read ` | ` array ` of (` string `) | No | Each datum, tolerance or dimension of the file not brought in, with why. |  |
| ` plane ` | ` integer \| null ` | No | The annotation plane they were put on, on the component of the bodies they are on (the first of \`planes\` when several components have some); none when nothing came in. | minimum: ` 0 `; format: ` "uint64" ` |
| ` planes ` | ` array ` of (` integer `) | No | Every annotation plane made, one on each component that has some. Only when there are several. |  |
| ` table_sources ` | ` array ` of ([` PmiTableSource `](#output-json-schema-type-pmitablesource)) | No | Source records of STEP tables, without applying defaults or adding annotations. |  |


#### Output JSON Schema type PmiTableLink

` object `

One link. A target outside the table records may name a dimension, unit, view or shape.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` role ` | ` string ` | Yes | Role within its owner, such as row, cell, dimension or range. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` problem ` | ` string \| null ` | No | Why this reference is unresolved. |  |
| ` target ` | ` integer \| null ` | No | File instance number when the slot contains a reference. | minimum: ` 0 `; format: ` "uint64" ` |


#### Output JSON Schema type PmiTableMeasure

` object `

A measure in the original file, with its own unit.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` quantity ` | ` string ` | Yes | Type of the measure. |  |
| ` unit ` | ` string ` | Yes | Stated unit name or SI prefix and base. |  |
| ` unit_id ` | ` integer ` | Yes | Source record of the unit. | minimum: ` 0 `; format: ` "uint64" ` |
| ` value ` | ` number ` | Yes | Number before unit conversion. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PmiTableSource

` object `

One instance of the source file. IDs are local to this file, not model IDs.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | STEP instance number. | minimum: ` 0 `; format: ` "uint64" ` |
| ` kind ` | ` string ` | Yes | Long STEP entity name. |  |
| ` links ` | ` array ` of ([` PmiTableLink `](#output-json-schema-type-pmitablelink)) | Yes | Outgoing references, preserving the slots of missing members. |  |
| ` referenced_by ` | ` array ` of (` integer `) | Yes | Source records here that explicitly refer to this one. Empty without a known association. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` measure ` | [` PmiTableMeasure `](#output-json-schema-type-pmitablemeasure) \| ` null ` | No | A value in its source unit, never an effective tolerance. |  |
| ` name ` | ` string \| null ` | No | Name of the item, representation or relationship. |  |
| ` ordered ` | ` boolean \| null ` | No | True for a list, false for a set. Absent when unknown or inapplicable. |  |
| ` problem ` | ` string \| null ` | No | Why the instance itself is incomplete or ambiguous. |  |
| ` text ` | ` string \| null ` | No | Description of a text item. |  |


#### Output JSON Schema type RepresentationKind

` "exact" ` \| ` "tessellated" `

What a shape of a STEP file is made of.

- ` oneOf 1 ` — ` "exact" `: Exact solids or surfaces.
- ` oneOf 2 ` — ` "tessellated" `: Triangles only.

#### Output JSON Schema type RepresentationStatus

` "used" ` \| ` "left_out" `

Whether a shape of a STEP file came in.

- ` oneOf 1 ` — ` "used" `: The part's bodies were made of it.
- ` oneOf 2 ` — ` "left_out" `: It shows the same part once more, and is not in the design.

#### Output JSON Schema type ReusedDesign

` object `

The desktop window reused an open tab. The counts describe the design in memory.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` already_open ` | ` boolean ` | Yes | True when the window found the design in an existing tab. |  |
| ` dirty ` | ` boolean ` | Yes | Whether this tab has unsaved changes. A clean tab can still differ from a file changed on disk. |  |
| ` errors ` | ` integer ` | Yes | How many of them failed to evaluate. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` integer ` | Yes | How many features the tab holds, including unsaved edits. | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes | The design's name in the tab. |  |
| ` path ` | ` string ` | Yes | The file the tab has open. |  |
| ` reloaded ` | ` boolean ` | Yes | False when the window kept the tab's design without loading the file again. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` read_only ` | ` boolean ` | No | True when the tab is read-only. Left out otherwise. |  |
| ` read_only_on_disk ` | ` boolean ` | No | True when the tab is read-only because its file is read-only on disk, not because the open asked for it. Left out otherwise. |  |


#### Output JSON Schema type SignatureRecord

` object `

One signed save, as a signature check reports it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` covered ` | ` boolean ` | Yes | This record covers the file's current content. |  |
| ` format ` | ` string ` | Yes | The design format that save wrote. |  |
| ` key_id ` | ` string ` | Yes | The OpenPGP signing key's fingerprint, or the COSE key's SHA-256, in hex. |  |
| ` method ` | ` string ` | Yes | \`ed25519\` for a COSE record, \`openpgp\` for a GnuPG one. |  |
| ` author ` | ` string \| null ` | No | The name the signer wrote, if any. |  |
| ` created ` | ` integer \| null ` | No | The signer's clock, in Unix seconds, if it wrote one; not authenticated. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` user_id ` | ` string \| null ` | No | The OpenPGP key's primary user id. |  |


#### Output JSON Schema type SignatureReport

` object `

What a signature check found: the reply of \`file.verify\`, and part of \`doc.open\`'s when it verified the design.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` records ` | ` array ` of ([` SignatureRecord `](#output-json-schema-type-signaturerecord)) | Yes | The records, oldest first; the last is the newest save. |  |
| ` status ` | ` string ` | Yes | \`unsigned\`, \`valid\`, \`not\_covered\`, \`invalid\` or \`unsupported\`. |  |
| ` truncated ` | ` boolean ` | Yes | Older records were dropped: the history is incomplete but the newest record names this file's first record. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | ` string \| null ` | No | Why the signature is invalid or unsupported. |  |


#### Output JSON Schema type StepRepresentation

` object `

One shape of a part a STEP file gives several shapes of.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | [` RepresentationKind `](#output-json-schema-type-representationkind) | Yes | What the shape is made of. |  |
| ` part ` | ` string ` | Yes | The part's name in the file. |  |
| ` status ` | [` RepresentationStatus `](#output-json-schema-type-representationstatus) | Yes | Whether it came in. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` name ` | ` string \| null ` | No | The shape's own name in the file (\`LOD\_1\`); left out when it has none. |  |


#### Output JSON Schema type StepTask

` object `

A supplied task, relationship, condition or target. References never denote design objects.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | Part 21 entity number within this file. | minimum: ` 0 `; format: ` "uint64" ` |
| ` issues ` | ` array ` of (` string `) | Yes | Missing and unsupported references or invalid records. Conditions are never evaluated. |  |
| ` kind ` | ` string ` | Yes | STEP entity type, including the distinction between concurrent and simultaneous groups. |  |
| ` references ` | ` object ` | Yes | Named references, each with one entity number or the members of a SET in id order. |  |
| ` text ` | ` object ` | Yes | Literal attributes, including relationship names and condition descriptions. |  |
| ` cycle ` | ` string \| null ` | No | For links in cycles: \`loop\_return\` leaving a loop element, or \`unmarked\` for a cycle without one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` source_file ` | ` string \| null ` | No | For STEP XML, the selected part file relative to the assembly. All references stay in that file. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ImportedDesign": {
      "description": "What an importer made: the new design, and what it could not carry over.",
      "properties": {
        "bodies": {
          "description": "How many bodies it has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "errors": {
          "description": "How many of them failed to evaluate.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "features": {
          "description": "How many features the design has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "format": {
          "description": "The importer that read it, as `plugin_id.entry`.",
          "type": "string"
        },
        "loss_report": {
          "$ref": "#/$defs/LossReport",
          "description": "What could not be carried over: a summary and one item per loss."
        },
        "name": {
          "description": "The new design's name.",
          "type": "string"
        },
        "param_warnings": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "path": {
          "description": "The file imported.",
          "type": "string"
        },
        "plugin": {
          "description": "That importer plugin's name.",
          "type": "string"
        }
      },
      "required": [
        "path",
        "format",
        "plugin",
        "name",
        "features",
        "errors",
        "bodies",
        "loss_report"
      ],
      "type": "object"
    },
    "LossItem": {
      "additionalProperties": false,
      "description": "One thing an importer could not carry over as it was.",
      "properties": {
        "code": {
          "description": "The importer's stable code for this kind of loss, for bug reports. Shown under Details.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "message": {
          "type": "string"
        },
        "severity": {
          "$ref": "#/$defs/LossSeverity"
        },
        "subject": {
          "default": "",
          "description": "What it is about: a feature, body or part name. May be empty.",
          "type": "string"
        },
        "title": {
          "description": "What kind of loss it is, in the user's words, the same for every item of that kind\n(\"Parts of the file kept as they are\"): the host shows one line per title with its count.\nMay be empty; the item then stands on its own.",
          "type": "string"
        }
      },
      "required": [
        "severity",
        "subject",
        "message"
      ],
      "type": "object"
    },
    "LossReport": {
      "additionalProperties": false,
      "description": "What an importer returns besides the design: what it could not carry over. The host shows\nthe summary and items to the user; `details` is the importer's own data, kept for programs.",
      "properties": {
        "details": true,
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "items": {
          "default": [],
          "items": {
            "$ref": "#/$defs/LossItem"
          },
          "type": "array"
        },
        "summary": {
          "default": "",
          "type": "string"
        }
      },
      "required": [
        "summary",
        "items"
      ],
      "type": "object"
    },
    "LossSeverity": {
      "description": "How bad one loss is: kept with a note, carried over in a lesser form, or left out.",
      "enum": [
        "info",
        "degraded",
        "dropped"
      ],
      "type": "string"
    },
    "NewerFileReport": {
      "description": "What `doc.open` says about a design a newer SolidCraft saved.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "format": {
          "description": "The design file format it was saved in.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "not_understood": {
          "description": "What this version couldn't read, by name; saving keeps it.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "notice": {
          "description": "What to tell the user.",
          "type": "string"
        },
        "reads_up_to": {
          "description": "The newest format this version reads.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "unknown_changes": {
          "description": "The format changes it names that this version doesn't know.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "format",
        "reads_up_to",
        "unknown_changes",
        "not_understood",
        "notice"
      ],
      "type": "object"
    },
    "OpenElsewhere": {
      "description": "Another SolidCraft that has the design open, from its lock file.",
      "properties": {
        "app": {
          "description": "The SolidCraft version that holds the lock.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "host": {
          "description": "The computer's name.",
          "type": "string"
        },
        "opened": {
          "description": "When it opened the design (Unix seconds).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "user": {
          "description": "The user's name.",
          "type": "string"
        }
      },
      "required": [
        "host",
        "user",
        "app",
        "opened"
      ],
      "type": "object"
    },
    "OpenFileResult": {
      "description": "What `drawing.open_file` returns, and `doc.open` with a drawing file as `drawing_file`.",
      "properties": {
        "design": {
          "description": "The design file it draws.",
          "type": "string"
        },
        "drawing": {
          "description": "The drawing's id in the design, now the drawing open.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The drawing's name.",
          "type": "string"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "path": {
          "description": "The drawing file.",
          "type": "string"
        }
      },
      "required": [
        "path",
        "drawing",
        "name",
        "design"
      ],
      "type": "object"
    },
    "OpenedDesign": {
      "description": "What `doc.open` returns when it loads a design from its file.",
      "properties": {
        "drawing_file": {
          "anyOf": [
            {
              "$ref": "#/$defs/OpenFileResult"
            },
            {
              "type": "null"
            }
          ],
          "description": "Only when a drawing file (`.scdwg`) was opened: the drawing, now open on the design it draws."
        },
        "errors": {
          "description": "How many of them failed to evaluate.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "features": {
          "description": "How many features the design has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "link_warning": {
          "description": "The component dependency check's warning, also included in `warnings`.",
          "type": [
            "string",
            "null"
          ]
        },
        "name": {
          "description": "The design's name.",
          "type": "string"
        },
        "newer_file": {
          "anyOf": [
            {
              "$ref": "#/$defs/NewerFileReport"
            },
            {
              "type": "null"
            }
          ],
          "description": "Only when a newer SolidCraft saved the design: it opened all the same, and what this\nversion can't read is named here and kept by saving."
        },
        "open_elsewhere": {
          "anyOf": [
            {
              "$ref": "#/$defs/OpenElsewhere"
            },
            {
              "type": "null"
            }
          ],
          "description": "Only when another SolidCraft has the design open (its lock file is fresh)."
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "path": {
          "description": "The file opened.",
          "type": "string"
        },
        "print_faces_left_out": {
          "description": "The bodies the opened design shows, by their shown names (each placement of a component\nby its own), whose print faces (`body.print_face`) the file held and the design opened\nwithout, because print faces are not kept (#11512). Empty when there were none or they\nare kept.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "read_only": {
          "description": "Only with `read_only`, or when the file is read-only on disk: true.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "read_only_on_disk": {
          "description": "Only when the design opened read-only because its file is read-only on disk (a file a PDM\nchecked in, mode 444, or the read-only attribute on Windows): true.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "signature": {
          "anyOf": [
            {
              "$ref": "#/$defs/SignatureReport"
            },
            {
              "type": "null"
            }
          ],
          "description": "With `verify: true`, when the file carries a signature: what verification found."
        },
        "warnings": {
          "description": "Notices about component link cycles, then with `newer_file` its notice and a line for each\npart this version didn't read. Also what reading a linked design said, and, when a lock\nfile left by an app that is gone (its process ended, its process id now belongs to another\nprogram, or it was not refreshed for three minutes) stood beside the design, a line saying\nso and whether it was removed (it is left in place when the design opens read-only).",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "path",
        "features",
        "errors",
        "name",
        "print_faces_left_out"
      ],
      "type": "object"
    },
    "OpenedDrawing": {
      "description": "What `doc.open` returns for a `.dxf` or `.svg` drawing: what `sketch.insert_dxf` or\n`sketch.insert_svg` returned for it, and the new design's.",
      "properties": {
        "created_sketch": {
          "description": "The sketch made for it; null when one was already being edited.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "curves": {
          "description": "How many curves were added.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "errors": {
          "description": "How many of them failed to evaluate.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "features": {
          "description": "How many features the design has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "info": {
          "description": "The sketch's solve report, `{solved, dof}`, or null when it has none."
        },
        "name": {
          "description": "The design's name.",
          "type": "string"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "path": {
          "description": "The file opened.",
          "type": "string"
        },
        "sketch": {
          "description": "The sketch that holds the drawing.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "texts": {
          "description": "How many texts were added.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "warnings": {
          "description": "Warnings from the drawing importer (for example, unmirrored text letters on a single flip).",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "sketch",
        "created_sketch",
        "curves",
        "texts",
        "info",
        "path",
        "name",
        "features",
        "errors"
      ],
      "type": "object"
    },
    "OpenedFile": {
      "description": "What `doc.open` returns for a STEP, IGES, FreeCAD, Rhino, 3MF, STL, OBJ or glTF file.",
      "properties": {
        "board_path": {
          "description": "A KiCad PCB opened from a project file: the board file that was read.",
          "type": [
            "string",
            "null"
          ]
        },
        "board_solid": {
          "description": "A KiCad PCB whose substrate came in as a solid rather than a mesh.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "bodies": {
          "description": "The bodies the file made, by name.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "component": {
          "description": "The component made for the file (its id); it is the one being worked in.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "component_name": {
          "description": "The component's name.",
          "type": "string"
        },
        "content_sha256": {
          "description": "STEP and IGES only: the SHA-256 of the file's exact bytes, as lower-case hex.",
          "type": [
            "string",
            "null"
          ]
        },
        "errors": {
          "description": "How many of them failed to evaluate.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "exporter": {
          "description": "STEP and IGES only, when the program that wrote the file is known to have a fixed up\ndirection: its name.",
          "type": [
            "string",
            "null"
          ]
        },
        "exporter_up": {
          "description": "With `exporter`: the direction that program's files have up, `z` or `y`.",
          "type": [
            "string",
            "null"
          ]
        },
        "features": {
          "description": "How many features the design has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "features_added": {
          "description": "A FreeCAD file only, with `history`: the ids of the features the rebuild added (with\n`sketches`, the sketches).",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "history": {
          "description": "A FreeCAD file only: `\"features\"` when its sketches and features were rebuilt;\n`\"sketches\"` when its sketches came in beside its solids, or alone when it has none;\nabsent when its solids came in alone as one Import feature.",
          "type": [
            "string",
            "null"
          ]
        },
        "import_reused": {
          "description": "STEP and IGES only: true when an unchanged earlier import was reused from the local\nsaved-model cache, false when the file was imported afresh.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "moved_to_origin": {
          "description": "A mesh file opened with `origin`: the shift [x, y, z] that moved it to the origin.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "occurrence": {
          "description": "The component's occurrence in the design; null when it has none.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "path": {
          "description": "The file opened.",
          "type": "string"
        },
        "pmi": {
          "anyOf": [
            {
              "$ref": "#/$defs/PmiRead"
            },
            {
              "type": "null"
            }
          ],
          "description": "A STEP file opened with `pmi: true`: what of its semantic PMI came in."
        },
        "representations": {
          "description": "A STEP file that gives several shapes of a part, naming all but one as alternatives: every\nshape of each such part, and which one its bodies come from.",
          "items": {
            "$ref": "#/$defs/StepRepresentation"
          },
          "type": "array"
        },
        "rigid_members": {
          "description": "How many occurrences the import's rigid group holds together; only when there are subcomponents.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "stand_up": {
          "description": "Only when `up` turned the file Y up to Z up: the occurrence that was turned.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "step_tasks": {
          "description": "Source work instructions from an AP242 Edition 4 text file. See `file.insert_step`.",
          "items": {
            "$ref": "#/$defs/StepTask"
          },
          "type": "array"
        },
        "subcomponents": {
          "description": "How many components below it an assembly's parts and sub-assemblies made; only when there\nare some.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "system": {
          "description": "STEP and IGES only: the system that wrote the file, as its header says.",
          "type": [
            "string",
            "null"
          ]
        },
        "warnings": {
          "description": "What the reading could not carry over, then each part SMLib's check of the parts finds\nneeds repair (when the session waits for that check).",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "path",
        "features",
        "errors",
        "bodies",
        "warnings",
        "component",
        "component_name",
        "occurrence"
      ],
      "type": "object"
    },
    "OpenedPointCloud": {
      "description": "What `doc.open` returns for a point cloud file.",
      "properties": {
        "bounds": {
          "description": "The box round the cloud in the design, `[[x, y, z], [x, y, z]]` in mm; null for no points.",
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
          "type": [
            "array",
            "null"
          ]
        },
        "cloud": {
          "description": "The cloud's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "errors": {
          "description": "Always 0.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "features": {
          "description": "Always 0: a point cloud is not a feature.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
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
        },
        "path": {
          "description": "The file opened.",
          "type": "string"
        },
        "points": {
          "description": "How many points were kept.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "source_points": {
          "description": "How many points the file has.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "warnings": {
          "description": "What the reading could not carry over.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "path",
        "features",
        "errors",
        "cloud",
        "points",
        "source_points",
        "bounds",
        "warnings"
      ],
      "type": "object"
    },
    "PmiRead": {
      "description": "What `file.insert_step` with `pmi: true` brought in of the file's semantic PMI.",
      "properties": {
        "datums": {
          "description": "Datums added, each on its datum feature's faces or edges.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "not_read": {
          "description": "Each datum, tolerance or dimension of the file not brought in, with why.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "plane": {
          "description": "The annotation plane they were put on, on the component of the bodies they are on (the first\nof `planes` when several components have some); none when nothing came in.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "planes": {
          "description": "Every annotation plane made, one on each component that has some. Only when there are several.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "table_sources": {
          "description": "Source records of STEP tables, without applying defaults or adding annotations.",
          "items": {
            "$ref": "#/$defs/PmiTableSource"
          },
          "type": "array"
        },
        "tolerances": {
          "description": "Feature control frames added.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "datums",
        "tolerances"
      ],
      "type": "object"
    },
    "PmiTableLink": {
      "description": "One link. A target outside the table records may name a dimension, unit, view or shape.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "problem": {
          "description": "Why this reference is unresolved.",
          "type": [
            "string",
            "null"
          ]
        },
        "role": {
          "description": "Role within its owner, such as row, cell, dimension or range.",
          "type": "string"
        },
        "target": {
          "description": "File instance number when the slot contains a reference.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "role"
      ],
      "type": "object"
    },
    "PmiTableMeasure": {
      "description": "A measure in the original file, with its own unit.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "quantity": {
          "description": "Type of the measure.",
          "type": "string"
        },
        "unit": {
          "description": "Stated unit name or SI prefix and base.",
          "type": "string"
        },
        "unit_id": {
          "description": "Source record of the unit.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "value": {
          "description": "Number before unit conversion.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "quantity",
        "value",
        "unit_id",
        "unit"
      ],
      "type": "object"
    },
    "PmiTableSource": {
      "description": "One instance of the source file. IDs are local to this file, not model IDs.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "STEP instance number.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "kind": {
          "description": "Long STEP entity name.",
          "type": "string"
        },
        "links": {
          "description": "Outgoing references, preserving the slots of missing members.",
          "items": {
            "$ref": "#/$defs/PmiTableLink"
          },
          "type": "array"
        },
        "measure": {
          "anyOf": [
            {
              "$ref": "#/$defs/PmiTableMeasure"
            },
            {
              "type": "null"
            }
          ],
          "description": "A value in its source unit, never an effective tolerance."
        },
        "name": {
          "description": "Name of the item, representation or relationship.",
          "type": [
            "string",
            "null"
          ]
        },
        "ordered": {
          "description": "True for a list, false for a set. Absent when unknown or inapplicable.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "problem": {
          "description": "Why the instance itself is incomplete or ambiguous.",
          "type": [
            "string",
            "null"
          ]
        },
        "referenced_by": {
          "description": "Source records here that explicitly refer to this one. Empty without a known association.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "text": {
          "description": "Description of a text item.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "kind",
        "links",
        "referenced_by"
      ],
      "type": "object"
    },
    "RepresentationKind": {
      "description": "What a shape of a STEP file is made of.",
      "oneOf": [
        {
          "const": "exact",
          "description": "Exact solids or surfaces.",
          "type": "string"
        },
        {
          "const": "tessellated",
          "description": "Triangles only.",
          "type": "string"
        }
      ]
    },
    "RepresentationStatus": {
      "description": "Whether a shape of a STEP file came in.",
      "oneOf": [
        {
          "const": "used",
          "description": "The part's bodies were made of it.",
          "type": "string"
        },
        {
          "const": "left_out",
          "description": "It shows the same part once more, and is not in the design.",
          "type": "string"
        }
      ]
    },
    "ReusedDesign": {
      "description": "The desktop window reused an open tab. The counts describe the design in memory.",
      "properties": {
        "already_open": {
          "description": "True when the window found the design in an existing tab.",
          "type": "boolean"
        },
        "dirty": {
          "description": "Whether this tab has unsaved changes. A clean tab can still differ from a file changed on disk.",
          "type": "boolean"
        },
        "errors": {
          "description": "How many of them failed to evaluate.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "features": {
          "description": "How many features the tab holds, including unsaved edits.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The design's name in the tab.",
          "type": "string"
        },
        "path": {
          "description": "The file the tab has open.",
          "type": "string"
        },
        "read_only": {
          "description": "True when the tab is read-only. Left out otherwise.",
          "type": "boolean"
        },
        "read_only_on_disk": {
          "description": "True when the tab is read-only because its file is read-only on disk, not because the open\nasked for it. Left out otherwise.",
          "type": "boolean"
        },
        "reloaded": {
          "description": "False when the window kept the tab's design without loading the file again.",
          "type": "boolean"
        }
      },
      "required": [
        "path",
        "features",
        "errors",
        "name",
        "already_open",
        "reloaded",
        "dirty"
      ],
      "type": "object"
    },
    "SignatureRecord": {
      "description": "One signed save, as a signature check reports it.",
      "properties": {
        "author": {
          "description": "The name the signer wrote, if any.",
          "type": [
            "string",
            "null"
          ]
        },
        "covered": {
          "description": "This record covers the file's current content.",
          "type": "boolean"
        },
        "created": {
          "description": "The signer's clock, in Unix seconds, if it wrote one; not authenticated.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "format": {
          "description": "The design format that save wrote.",
          "type": "string"
        },
        "key_id": {
          "description": "The OpenPGP signing key's fingerprint, or the COSE key's SHA-256, in hex.",
          "type": "string"
        },
        "method": {
          "description": "`ed25519` for a COSE record, `openpgp` for a GnuPG one.",
          "type": "string"
        },
        "user_id": {
          "description": "The OpenPGP key's primary user id.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "method",
        "key_id",
        "format",
        "covered"
      ],
      "type": "object"
    },
    "SignatureReport": {
      "description": "What a signature check found: the reply of `file.verify`, and part of `doc.open`'s when it\nverified the design.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "description": "Why the signature is invalid or unsupported.",
          "type": [
            "string",
            "null"
          ]
        },
        "records": {
          "description": "The records, oldest first; the last is the newest save.",
          "items": {
            "$ref": "#/$defs/SignatureRecord"
          },
          "type": "array"
        },
        "status": {
          "description": "`unsigned`, `valid`, `not_covered`, `invalid` or `unsupported`.",
          "type": "string"
        },
        "truncated": {
          "description": "Older records were dropped: the history is incomplete but the newest record names this\nfile's first record.",
          "type": "boolean"
        }
      },
      "required": [
        "status",
        "truncated",
        "records"
      ],
      "type": "object"
    },
    "StepRepresentation": {
      "description": "One shape of a part a STEP file gives several shapes of.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "$ref": "#/$defs/RepresentationKind",
          "description": "What the shape is made of."
        },
        "name": {
          "description": "The shape's own name in the file (`LOD_1`); left out when it has none.",
          "type": [
            "string",
            "null"
          ]
        },
        "part": {
          "description": "The part's name in the file.",
          "type": "string"
        },
        "status": {
          "$ref": "#/$defs/RepresentationStatus",
          "description": "Whether it came in."
        }
      },
      "required": [
        "part",
        "kind",
        "status"
      ],
      "type": "object"
    },
    "StepTask": {
      "description": "A supplied task, relationship, condition or target. References never denote design objects.",
      "properties": {
        "cycle": {
          "description": "For links in cycles: `loop_return` leaving a loop element, or `unmarked` for a cycle without one.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Part 21 entity number within this file.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "issues": {
          "description": "Missing and unsupported references or invalid records. Conditions are never evaluated.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "kind": {
          "description": "STEP entity type, including the distinction between concurrent and simultaneous groups.",
          "type": "string"
        },
        "references": {
          "additionalProperties": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "description": "Named references, each with one entity number or the members of a SET in id order.",
          "type": "object"
        },
        "source_file": {
          "description": "For STEP XML, the selected part file relative to the assembly. All references stay in that file.",
          "type": [
            "string",
            "null"
          ]
        },
        "text": {
          "additionalProperties": {
            "type": "string"
          },
          "description": "Literal attributes, including relationship names and condition descriptions.",
          "type": "object"
        }
      },
      "required": [
        "id",
        "kind",
        "text",
        "references",
        "issues"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/OpenedDesign",
      "description": "A SolidCraft design."
    },
    {
      "$ref": "#/$defs/ReusedDesign",
      "description": "The desktop window reused the design already open in a tab."
    },
    {
      "$ref": "#/$defs/OpenedDrawing",
      "description": "A `.dxf` or `.svg` drawing."
    },
    {
      "$ref": "#/$defs/OpenedPointCloud",
      "description": "A point cloud."
    },
    {
      "$ref": "#/$defs/OpenedFile",
      "description": "A STEP, IGES, FreeCAD, Rhino or mesh file."
    },
    {
      "$ref": "#/$defs/ImportedDesign",
      "description": "A file an importer plugin made into a new, unsaved design, with its loss report."
    }
  ],
  "description": "What `doc.open` replies: what it opened and, in the desktop window, whether the design opened\nbehind the one shown. The engine never adds `background` or `note`.",
  "properties": {
    "background": {
      "description": "True when the window opened the design behind the one shown: the in-app Assistant, with\nFollow tabs opened by the Assistant off, goes on with it in its background tab, where\ncommands that need the design on screen are refused. Left out when the design is shown.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "note": {
      "description": "With `background`: why the design is not shown and what that means for the next commands.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "OpenReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: .sc design, a .scprt part or .scasm assembly (the same design file under another name; or a .solidcraft design from an earlier release), a .scdwg drawing file (opens the design it draws with the drawing open, as drawing.open_file; the reply's drawing_file names it), .dxf/.svg drawing (opens as a new, unsaved design with an XY sketch, using sketch.insert_dxf/sketch.insert_svg units and defaults), or a .step/.stp/.stpZ/.step.gz/.stpx/.igs/.fcstd/.3dm/.prt/.asm/.3mf/.stl/.obj/.osd/.glb/.gltf/.kicad_pro/.kicad_pcb file (STEP, STEP XML (an AP242 Edition 3 assembly: its part files are read from its folder), IGES, FreeCAD, Rhino, Creo (also a versioned part.prt.3; an assembly's parts are read from its folder), 3MF, STL, OBJ, SprutCAM OSD, glTF or KiCad PCB; opens as a new design holding the file as a component named after it, as file.insert_step and file.insert_mesh make), or a .ply/.pcd/.e57/.xyz/.pts/.asc point cloud (opens as a new design holding it, as pointcloud.insert makes; its `units` and `max_points` as there); svg_placement?: {at?, scale?, angle?, align?, dpi?, simplify?, flip_x?, flip_y?} for SolidCraft's SVG reader (see sketch.insert_svg); new_tab?: bool (true opens the file in a tab of its own after the active one and shows it, even when the active design is empty, so the design that was open stays open; default false: a design that is not empty is kept in its tab and the file gets one, an empty one is replaced; a design already open in a tab is shown instead; a person in the middle of a dialog or tool at the window gets the tab behind the active one, so check document.list; sent by the in-app Assistant while Follow tabs opened by the Assistant is off, the design opens behind the one shown and the reply adds background: true and a note: the turn goes on with it there; the desktop window only); tab?: whole number (the desktop app: open it as a design in a new tab at this place among the tabs, 0 the first, past the last at the end, never in place of the design shown; a design already open shows its tab instead; given with `new_tab`, the place wins; elsewhere ignored); up?: z|y for a STEP, IGES, FreeCAD, Rhino, Creo or glTF file (see file.insert_step and file.insert_mesh); names?: auto|solid|product|instance for a STEP, IGES, FreeCAD, Rhino or Creo file (see file.insert_step); units?: for an STL or OBJ file (see file.insert_mesh); origin?: bool for a mesh file (see file.insert_mesh); folder?: bool for a STEP, IGES, FreeCAD, Rhino or Creo file (see file.insert_step); AP242 Edition 4 text files with work instructions → step_tasks (see file.insert_step); pmi?: bool for a STEP file (see file.insert_step; → pmi: {plane?, planes?, datums, tolerances, table_sources?, not_read?}); a STEP file with alternative shapes of a part → representations: [{part, name?, kind, status}] (see file.insert_step); split_to_files?: bool for a STEP file (see file.insert_step; opens the written top `.sc`); split_folder?: folder path with `split_to_files` (default: the file's directory); overwrite?: bool with `split_to_files` (default false: refuse when a target `.sc` already exists); structure?: bool with `split_to_files` (default true: each linked assembly keeps its components, as component.insert_design with structure; false: each linked assembly is one component holding all its bodies); refused without `split_to_files`); unlocked?: bool for an imported assembly (default false: a rigid group holds its parts where the file has them; true: nothing holds them, as after component.unlock, so each can be moved at once; ignored for other files and with `split_to_files`); reuse_import?: bool (STEP/IGES: reuse an unchanged import from the local saved-model cache, default true; false recomputes without reading or writing the cache; → import_reused: bool, content_sha256: exact source digest. A design whose file keeps no model this build takes: false rebuilds it without reading or writing the model this build kept for it); history?: features|solids for a FreeCAD file (see file.insert_step); reader?: solidcraft|cadmpeg for a STEP, IGES, FreeCAD or Rhino file (see file.insert_step); body_index?: zero-based body occurrence of a .step/.stp file, in the reader's order (SolidCraft reader only; see file.insert_step); geometry?: meshes|exact for an OpenUSD file (see file.insert_mesh); for a KiCad PCB: thickness?: board thickness in mm (default from the board); components?: bool (default true); copper?: "overlay" (default: flat copper just above the board), "none" (leave the traces out) or "mesh" (modelled with thickness; true also means mesh; pads are included whenever copper is enabled); silkscreen?: bool (default true: the silk shapes and text); stackup?: off|exact (default off: exact uses complete stackup dielectric dimensions); holes?: none|mounting|pads|all (default mounting: the board's mounting holes, every unplated hole and each hole of a MountingHole footprint; pads adds the plated holes of through-hole pads, all adds vias; a hole left out is solid board and closed copper, and a hole that reaches the board's edge or a cutout is always kept); color?: "#rrggbb" or [r, g, b] (board substrate colour); solder_mask?: none|mesh (front and back solder mask with openings over pads; default none); component_bodies?: mesh|solid (STEP component models; default mesh; solid keeps them as exact bodies, and VRML stays mesh); representation?: mesh|brep (the board itself; default brep: a solid whose faces can be picked); read_only?: bool (a design: saving to its own file is refused, file.save_as keeps the changes elsewhere; read_only: true sets a clean already-open tab read-only when reused, or opens a separate tab if it has unsaved edits; a design whose file is read-only on disk opens read-only too, and the reply says read_only_on_disk); linked_bodies?: all|folder (a design saved without the bodies of its linked designs and STEP files, file.save's `linked_bodies: false`: which linked files are read for them as it opens; default all; folder: only files in the design's own folder or below it, and the other links have no bodies until component.update_links reads them; warnings name each link not read); verify?: bool (default false: a design's signature is checked and reported, `signature`) → open_elsewhere: {host, user, app, opened} when another SolidCraft has the design open (its lock file is fresh); newer_file: {format, reads_up_to, unknown_changes, not_understood, notice} and warnings when a newer SolidCraft saved it: it opens all the same, and what this version can't read is named there and kept by saving; print_faces_left_out: the bodies the opened design shows, by their shown names, whose print faces (body.print_face) the file held and the design opened without, because they are not kept (the app's Keep print faces preference, off by default); empty otherwise. When the desktop window reuses a tab it returns already_open: true, reloaded: false and dirty (whether the tab has unsaved changes). The counts describe the open design, which may differ from the file on disk.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "open",
  "id": "doc.open",
  "label": "Open",
  "panel": "",
  "params": "path: .sc design, a .scprt part or .scasm assembly (the same design file under another name; or a .solidcraft design from an earlier release), a .scdwg drawing file (opens the design it draws with the drawing open, as drawing.open_file; the reply's drawing_file names it), .dxf/.svg drawing (opens as a new, unsaved design with an XY sketch, using sketch.insert_dxf/sketch.insert_svg units and defaults), or a .step/.stp/.stpZ/.step.gz/.stpx/.igs/.fcstd/.3dm/.prt/.asm/.3mf/.stl/.obj/.osd/.glb/.gltf/.kicad_pro/.kicad_pcb file (STEP, STEP XML (an AP242 Edition 3 assembly: its part files are read from its folder), IGES, FreeCAD, Rhino, Creo (also a versioned part.prt.3; an assembly's parts are read from its folder), 3MF, STL, OBJ, SprutCAM OSD, glTF or KiCad PCB; opens as a new design holding the file as a component named after it, as file.insert_step and file.insert_mesh make), or a .ply/.pcd/.e57/.xyz/.pts/.asc point cloud (opens as a new design holding it, as pointcloud.insert makes; its `units` and `max_points` as there); svg_placement?: {at?, scale?, angle?, align?, dpi?, simplify?, flip_x?, flip_y?} for SolidCraft's SVG reader (see sketch.insert_svg); new_tab?: bool (true opens the file in a tab of its own after the active one and shows it, even when the active design is empty, so the design that was open stays open; default false: a design that is not empty is kept in its tab and the file gets one, an empty one is replaced; a design already open in a tab is shown instead; a person in the middle of a dialog or tool at the window gets the tab behind the active one, so check document.list; sent by the in-app Assistant while Follow tabs opened by the Assistant is off, the design opens behind the one shown and the reply adds background: true and a note: the turn goes on with it there; the desktop window only); tab?: whole number (the desktop app: open it as a design in a new tab at this place among the tabs, 0 the first, past the last at the end, never in place of the design shown; a design already open shows its tab instead; given with `new_tab`, the place wins; elsewhere ignored); up?: z|y for a STEP, IGES, FreeCAD, Rhino, Creo or glTF file (see file.insert_step and file.insert_mesh); names?: auto|solid|product|instance for a STEP, IGES, FreeCAD, Rhino or Creo file (see file.insert_step); units?: for an STL or OBJ file (see file.insert_mesh); origin?: bool for a mesh file (see file.insert_mesh); folder?: bool for a STEP, IGES, FreeCAD, Rhino or Creo file (see file.insert_step); AP242 Edition 4 text files with work instructions → step_tasks (see file.insert_step); pmi?: bool for a STEP file (see file.insert_step; → pmi: {plane?, planes?, datums, tolerances, table_sources?, not_read?}); a STEP file with alternative shapes of a part → representations: [{part, name?, kind, status}] (see file.insert_step); split_to_files?: bool for a STEP file (see file.insert_step; opens the written top `.sc`); split_folder?: folder path with `split_to_files` (default: the file's directory); overwrite?: bool with `split_to_files` (default false: refuse when a target `.sc` already exists); structure?: bool with `split_to_files` (default true: each linked assembly keeps its components, as component.insert_design with structure; false: each linked assembly is one component holding all its bodies); refused without `split_to_files`); unlocked?: bool for an imported assembly (default false: a rigid group holds its parts where the file has them; true: nothing holds them, as after component.unlock, so each can be moved at once; ignored for other files and with `split_to_files`); reuse_import?: bool (STEP/IGES: reuse an unchanged import from the local saved-model cache, default true; false recomputes without reading or writing the cache; → import_reused: bool, content_sha256: exact source digest. A design whose file keeps no model this build takes: false rebuilds it without reading or writing the model this build kept for it); history?: features|solids for a FreeCAD file (see file.insert_step); reader?: solidcraft|cadmpeg for a STEP, IGES, FreeCAD or Rhino file (see file.insert_step); body_index?: zero-based body occurrence of a .step/.stp file, in the reader's order (SolidCraft reader only; see file.insert_step); geometry?: meshes|exact for an OpenUSD file (see file.insert_mesh); for a KiCad PCB: thickness?: board thickness in mm (default from the board); components?: bool (default true); copper?: \"overlay\" (default: flat copper just above the board), \"none\" (leave the traces out) or \"mesh\" (modelled with thickness; true also means mesh; pads are included whenever copper is enabled); silkscreen?: bool (default true: the silk shapes and text); stackup?: off|exact (default off: exact uses complete stackup dielectric dimensions); holes?: none|mounting|pads|all (default mounting: the board's mounting holes, every unplated hole and each hole of a MountingHole footprint; pads adds the plated holes of through-hole pads, all adds vias; a hole left out is solid board and closed copper, and a hole that reaches the board's edge or a cutout is always kept); color?: \"#rrggbb\" or [r, g, b] (board substrate colour); solder_mask?: none|mesh (front and back solder mask with openings over pads; default none); component_bodies?: mesh|solid (STEP component models; default mesh; solid keeps them as exact bodies, and VRML stays mesh); representation?: mesh|brep (the board itself; default brep: a solid whose faces can be picked); read_only?: bool (a design: saving to its own file is refused, file.save_as keeps the changes elsewhere; read_only: true sets a clean already-open tab read-only when reused, or opens a separate tab if it has unsaved edits; a design whose file is read-only on disk opens read-only too, and the reply says read_only_on_disk); linked_bodies?: all|folder (a design saved without the bodies of its linked designs and STEP files, file.save's `linked_bodies: false`: which linked files are read for them as it opens; default all; folder: only files in the design's own folder or below it, and the other links have no bodies until component.update_links reads them; warnings name each link not read); verify?: bool (default false: a design's signature is checked and reported, `signature`) → open_elsewhere: {host, user, app, opened} when another SolidCraft has the design open (its lock file is fresh); newer_file: {format, reads_up_to, unknown_changes, not_understood, notice} and warnings when a newer SolidCraft saved it: it opens all the same, and what this version can't read is named there and kept by saving; print_faces_left_out: the bodies the opened design shows, by their shown names, whose print faces (body.print_face) the file held and the design opened without, because they are not kept (the app's Keep print faces preference, off by default); empty otherwise. When the desktop window reuses a tab it returns already_open: true, reloaded: false and dirty (whether the tab has unsaved changes). The counts describe the open design, which may differ from the file on disk.",
  "ribbon": [],
  "shortcut": "Ctrl+O",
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
| 0.77.0 | metadata changed | output: modified |
| 0.76.0 | metadata changed | output: modified |
| 0.75.0 | metadata changed | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified |
| 0.57.0 | metadata changed | input: modified, output: modified |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | input: modified, output: modified |
| 0.53.0 | metadata changed | input: modified, output: modified |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | metadata changed | input: modified |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | metadata changed | input: modified, output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
