{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "doc.open — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-doc.open.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/doc.open.md)

[Current command](../commands/doc.open.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/GeometryParam ` | See value pair 1 | See value pair 1 |
| ` /$defs/ReaderParam/description ` | See value pair 2 | See value pair 2 |
| ` /description ` | See value pair 3 | See value pair 3 |
| ` /properties/geometry ` | See value pair 4 | See value pair 4 |
| ` /properties/new_tab ` | See value pair 5 | See value pair 5 |
| ` /properties/reader/description ` | `` "For a STEP (`.step`, `.stp`), FreeCAD or Rhino file (ignored for other files): which\nreader reads it.\nDefault: solidcraft." `` | `` "For a STEP (`.step`, `.stp`), IGES (`.igs`, `.iges`), FreeCAD or Rhino file (ignored for\nother files): which reader reads it.\nDefault: solidcraft." `` |

#### Value pair 1: ` /$defs/GeometryParam `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "description": "For an OpenUSD file: meshes (the default) reads its meshes as mesh bodies; exact reads its exact B-rep where it has one as B-rep bodies of an Import feature, and only its meshes with no B-rep as mesh bodies. Matching ignores case and surrounding spaces.",
  "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([mM][eE][sS][hH][eE][sS]|[eE][xX][aA][cC][tT])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
  "type": "string"
}
```

#### Value pair 2: ` /$defs/ReaderParam/description `

**0.45.0**

```json
"solidcraft (the default) is SolidCraft's own STEP reader, which keeps the STEP text (a FreeCAD or Rhino file is restated as STEP by cadmpeg's STEP writer first); cadmpeg reads cadmpeg's model straight into B-rep records, with no STEP text in between (a STEP file decoded by cadmpeg's STEP decoder), to compare the two. Matching ignores case and surrounding spaces."
```

**0.48.1**

```json
"solidcraft (the default) is SolidCraft's own STEP or IGES reader, which keeps the STEP text (an IGES file is restated as STEP; a FreeCAD or Rhino file is restated as STEP by cadmpeg's STEP writer first); cadmpeg reads cadmpeg's model straight into B-rep records, with no STEP text in between (a STEP or IGES file decoded by cadmpeg's STEP or IGES decoder), to compare the two. Matching ignores case and surrounding spaces."
```

#### Value pair 3: ` /description `

**0.45.0**

```json
"Open a file as the design: a SolidCraft design (`.sc`, or a `.solidcraft` design from an\nearlier release), a `.dxf` or `.svg` drawing (a new, unsaved design with an XY sketch, with\nthe units and defaults of `sketch.insert_dxf` and `sketch.insert_svg`), a STEP, IGES,\nFreeCAD, Rhino, 3MF, STL, OBJ or glTF file (a new design holding the file as a component\nnamed after it, as `file.insert_step` and `file.insert_mesh` make), or a `.ply`, `.pcd`,\n`.xyz`, `.pts` or `.asc` point cloud (a new design holding it, as `pointcloud.insert` makes).\nThe open design is replaced."
```

**0.48.1**

```json
"Open a file as the design: a SolidCraft design (`.sc`, or a `.solidcraft` design from an\nearlier release), a `.dxf` or `.svg` drawing (a new, unsaved design with an XY sketch, with\nthe units and defaults of `sketch.insert_dxf` and `sketch.insert_svg`), a STEP, IGES,\nFreeCAD, Rhino, 3MF, STL, OBJ or glTF file (a new design holding the file as a component\nnamed after it, as `file.insert_step` and `file.insert_mesh` make), or a `.ply`, `.pcd`,\n`.e57`, `.xyz`, `.pts` or `.asc` point cloud (a new design holding it, as `pointcloud.insert`\nmakes). The open design is replaced, unless it is not empty: the window opens the file in a\ntab of its own then, and with `new_tab` it always does."
```

#### Value pair 4: ` /properties/geometry `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/GeometryParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "For an OpenUSD file only (refused for any other): what it brings in, `meshes` (its meshes\nas mesh bodies) or `exact` (its exact B-rep where it has one as B-rep bodies of an Import\nfeature, its other meshes as mesh bodies). Default: meshes."
}
```

#### Value pair 5: ` /properties/new_tab `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "default": null,
  "description": "true opens the file in a tab of its own, after the active one, and shows it, even when the\nactive design is empty: the design that was open stays open, as it was. A design that is\nalready open in a tab is shown instead, as the same file opened twice is. A person at the\nwindow who is in the middle of something (a dialog, a tool) gets the tab behind the active\none: `document.list` says which design is active. Only a window with design tabs has them:\nthe command line and headless servers refuse it. Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/ImportedDesign/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/LossItem/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/LossReport/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/NewerFileReport/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/OpenElsewhere/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/OpenedDesign/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/OpenedDrawing/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/OpenedFile/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/OpenedPointCloud/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SignatureRecord/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SignatureReport/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
