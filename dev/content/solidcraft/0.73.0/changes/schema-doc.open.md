{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "doc.open — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-doc.open.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/doc.open.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/AngleDegrees ` | **Not present** | ` {"description": "An angle in degrees.", "type": "number"} ` |
| ` /$defs/DrawingAlign ` | **Not present** | `` {"description": "What `at` places: \"origin\" (the file's origin goes there) or \"center\" (the drawing's middle goes there, and it turns and scales about it). Lower case only.", "enum": ["origin", "center"], "type": "string"} `` |
| ` /$defs/Point2 ` | See value pair 3 | See value pair 3 |
| ` /$defs/ReaderParam/description ` | See value pair 4 | See value pair 4 |
| ` /$defs/SvgPlacement ` | See value pair 5 | See value pair 5 |
| ` /description ` | See value pair 6 | See value pair 6 |
| ` /properties/component_bodies ` | **Not present** | ` {"description": "For a KiCad board only: mesh (default) or solid STEP component models.", "enum": ["mesh", "solid"], "type": "string"} ` |
| ` /properties/pmi ` | See value pair 8 | See value pair 8 |
| ` /properties/solder_mask ` | **Not present** | `` {"description": "For a KiCad board only: `none` (default) or `mesh`, front and back solder mask with openings.", "enum": ["none", "mesh"], "type": "string"} `` |
| ` /properties/stackup ` | **Not present** | ` {"description": "For a KiCad board: off (default) or exact stackup dimensions.", "enum": ["off", "exact"], "type": "string"} ` |
| ` /properties/svg_placement ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/SvgPlacement"}, {"type": "null"}], "description": "For an SVG opened with SolidCraft's reader: placement in the new XY sketch."} ` |

#### Value pair 3: ` /$defs/Point2 `

**0.61.0**

Not present.

**0.73.0**

```json
{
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
}
```

#### Value pair 4: ` /$defs/ReaderParam/description `

**0.61.0**

```json
"solidcraft (the default) is SolidCraft's own STEP or IGES reader, which keeps the STEP text (an IGES file is restated as STEP; a FreeCAD or Rhino file is restated as STEP by cadmpeg's STEP writer first); cadmpeg reads cadmpeg's model straight into B-rep records, with no STEP text in between (a STEP or IGES file decoded by cadmpeg's STEP or IGES decoder), to compare the two. Matching ignores case and surrounding spaces."
```

**0.73.0**

```json
"solidcraft (the default) is SolidCraft's own STEP or IGES reader, which keeps the STEP text (an IGES file is restated as STEP; a FreeCAD or Rhino file is restated as STEP by cadmpeg's STEP writer first); cadmpeg reads cadmpeg's model straight into B-rep records, with no STEP text in between (a STEP or IGES file decoded by cadmpeg's STEP or IGES decoder), to compare the two. A Creo file is always read by cadmpeg straight into B-rep records. Matching ignores case and surrounding spaces."
```

#### Value pair 5: ` /$defs/SvgPlacement `

**0.61.0**

Not present.

**0.73.0**

```json
{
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
}
```

#### Value pair 6: ` /description `

**0.61.0**

```json
"Open a file as the design: a SolidCraft design (`.sc`, or a `.solidcraft` design from an\nearlier release), a `.dxf` or `.svg` drawing (a new, unsaved design with an XY sketch, with\nthe units and defaults of `sketch.insert_dxf` and `sketch.insert_svg`), a STEP, IGES,\nFreeCAD, Rhino, 3MF, STL, OBJ or glTF file (a new design holding the file as a component\nnamed after it, as `file.insert_step` and `file.insert_mesh` make), or a `.ply`, `.pcd`,\n`.e57`, `.xyz`, `.pts` or `.asc` point cloud (a new design holding it, as `pointcloud.insert`\nmakes). The open design is replaced, unless it is not empty: the window opens the file in a\ntab of its own then, and with `new_tab` it always does."
```

**0.73.0**

```json
"Open a file as the design: a SolidCraft design (`.sc`, or a `.solidcraft` design from an\nearlier release), a `.dxf` or `.svg` drawing (a new, unsaved design with an XY sketch, with\nthe units and defaults of `sketch.insert_dxf` and `sketch.insert_svg`), a STEP, IGES,\nFreeCAD, Rhino, 3MF, STL, OBJ, SprutCAM OSD or glTF file (a new design holding the file as a component\nnamed after it, as `file.insert_step` and `file.insert_mesh` make), or a `.ply`, `.pcd`,\n`.e57`, `.xyz`, `.pts` or `.asc` point cloud (a new design holding it, as `pointcloud.insert`\nmakes). The open design is replaced, unless it is not empty: the window opens the file in a\ntab of its own then, and `new_tab` requests one even for an empty design. When the\nwindow reuses an existing tab the reply says `already_open: true`, `reloaded: false`,\nand whether the tab has unsaved changes (`dirty`)."
```

#### Value pair 8: ` /properties/pmi `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "For a STEP file (`.step`, `.stp`) read by SolidCraft's own reader (ignored for other files):\ntrue brings in its semantic PMI, datums and geometric tolerances, as model annotations on a\nnew annotation plane, as `file.insert_step` does. Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/OpenedDesign/description ` | `` "What `doc.open` returns for a design." `` | `` "What `doc.open` returns when it loads a design from its file." `` |
| ` /$defs/OpenedDesign/properties/print_faces_left_out ` | See value pair 2 | See value pair 2 |
| ` /$defs/OpenedDesign/properties/read_only/description ` | `` "Only with `read_only`: true." `` | `` "Only with `read_only`, or when the file is read-only on disk: true." `` |
| ` /$defs/OpenedDesign/properties/read_only_on_disk ` | **Not present** | ` {"description": "Only when the design opened read-only because its file is read-only on disk (a file a PDM\nchecked in, mode 444, or the read-only attribute on Windows): true.", "type": ["boolean", "null"]} ` |
| ` /$defs/OpenedDesign/required ` | ` ["path", "features", "errors", "name"] ` | ` ["path", "features", "errors", "name", "print_faces_left_out"] ` |
| ` /$defs/OpenedFile/properties/pmi ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/PmiRead"}, {"type": "null"}], "description": "A STEP file opened with `pmi: true`: what of its semantic PMI came in."} `` |
| ` /$defs/OpenedFile/properties/warnings/description ` | ` "What the reading could not carry over." ` | ` "What the reading could not carry over, then each part SMLib's check of the parts finds\nneeds repair (when the session waits for that check)." ` |
| ` /$defs/PmiRead ` | See value pair 8 | See value pair 8 |
| ` /$defs/ReusedDesign ` | See value pair 9 | See value pair 9 |
| ` /anyOf ` | See value pair 10 | See value pair 10 |
| ` /description ` | `` "What `doc.open` returns: the shape depends on the kind of file opened." `` | `` "What `doc.open` replies: what it opened and, in the desktop window, whether the design opened\nbehind the one shown. The engine never adds `background` or `note`." `` |
| ` /properties ` | See value pair 12 | See value pair 12 |
| ` /title ` | ` "OpenResult" ` | ` "OpenReply" ` |
| ` /type ` | **Not present** | ` "object" ` |

#### Value pair 2: ` /$defs/OpenedDesign/properties/print_faces_left_out `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The bodies the opened design shows, by their shown names (each placement of a component\nby its own), whose print faces (`body.print_face`) the file held and the design opened\nwithout, because print faces are not kept (#11512). Empty when there were none or they\nare kept.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

#### Value pair 8: ` /$defs/PmiRead `

**0.61.0**

Not present.

**0.73.0**

```json
{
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
      "description": "The annotation plane they were put on; none when nothing came in.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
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
}
```

#### Value pair 9: ` /$defs/ReusedDesign `

**0.61.0**

Not present.

**0.73.0**

```json
{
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
}
```

#### Value pair 10: ` /anyOf `

**0.61.0**

```json
[
  {
    "$ref": "#/$defs/OpenedDesign",
    "description": "A SolidCraft design."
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
]
```

**0.73.0**

```json
[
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
]
```

#### Value pair 12: ` /properties `

**0.61.0**

Not present.

**0.73.0**

```json
{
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
