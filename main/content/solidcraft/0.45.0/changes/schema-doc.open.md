{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "doc.open — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-doc.open.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/doc.open.md)

[Current command](../commands/doc.open.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/ReaderParam ` | See value pair 1 | See value pair 1 |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/format ` | See value pair 3 | See value pair 3 |
| ` /properties/options ` | **Not present** | ` {"default": null, "description": "For a file an importer plugin opens: its declared options. Default: its defaults."} ` |
| ` /properties/reader ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/ReaderParam"}, {"type": "null"}], "description": "For a STEP (`.step`, `.stp`), FreeCAD or Rhino file (ignored for other files): which\nreader reads it.\nDefault: solidcraft."} `` |

#### Value pair 1: ` /$defs/ReaderParam `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "solidcraft (the default) is SolidCraft's own STEP reader, which keeps the STEP text (a FreeCAD or Rhino file is restated as STEP by cadmpeg's STEP writer first); cadmpeg reads cadmpeg's model straight into B-rep records, with no STEP text in between (a STEP file decoded by cadmpeg's STEP decoder), to compare the two. Matching ignores case and surrounding spaces.",
  "enum": [
    "solidcraft",
    "cadmpeg"
  ],
  "type": "string"
}
```

#### Value pair 2: ` /description `

**0.43.0**

```json
"Open a file as the design: a SolidCraft design (`.sc`, or a `.solidcraft` design from an\nearlier release), a `.dxf` or `.svg` drawing (a new, unsaved design with an XY sketch, with\nthe units and defaults of `sketch.insert_dxf` and `sketch.insert_svg`), a STEP, IGES,\nFreeCAD, Rhino, 3MF, STL, OBJ or glTF file (a new design holding the file as a component\nnamed after it, as `file.insert_step` and `file.insert_mesh` make), or a `.ply`, `.xyz` or\n`.pts` point cloud (a new design holding it, as `pointcloud.insert` makes). The open design\nis replaced."
```

**0.45.0**

```json
"Open a file as the design: a SolidCraft design (`.sc`, or a `.solidcraft` design from an\nearlier release), a `.dxf` or `.svg` drawing (a new, unsaved design with an XY sketch, with\nthe units and defaults of `sketch.insert_dxf` and `sketch.insert_svg`), a STEP, IGES,\nFreeCAD, Rhino, 3MF, STL, OBJ or glTF file (a new design holding the file as a component\nnamed after it, as `file.insert_step` and `file.insert_mesh` make), or a `.ply`, `.pcd`,\n`.xyz`, `.pts` or `.asc` point cloud (a new design holding it, as `pointcloud.insert` makes).\nThe open design is replaced."
```

#### Value pair 3: ` /properties/format `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "default": null,
  "description": "An installed importer plugin to open the file with, as `plugin_id.entry` (see `plugin.list`'s\n`importers`). Default: SolidCraft's own reader when it reads the file, else the installed\nimporter that claims its extension.",
  "type": [
    "string",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/ImportedDesign ` | See value pair 1 | See value pair 1 |
| ` /$defs/LossItem ` | See value pair 2 | See value pair 2 |
| ` /$defs/LossReport ` | See value pair 3 | See value pair 3 |
| ` /$defs/LossSeverity ` | **Not present** | ` {"description": "How bad one loss is: kept with a note, carried over in a lesser form, or left out.", "enum": ["info", "degraded", "dropped"], "type": "string"} ` |
| ` /$defs/OpenedFile/properties/rigid_joints ` | ` {"description": "How many rigid joints hold those together; only when there are subcomponents.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} ` | **Not present** |
| ` /$defs/OpenedFile/properties/rigid_members ` | **Not present** | ` {"description": "How many occurrences the import's rigid group holds together; only when there are subcomponents.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} ` |
| ` /anyOf ` | See value pair 7 | See value pair 7 |

#### Value pair 1: ` /$defs/ImportedDesign `

**0.43.0**

Not present.

**0.45.0**

```json
{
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
}
```

#### Value pair 2: ` /$defs/LossItem `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "additionalProperties": false,
  "description": "One thing an importer could not carry over as it was.",
  "properties": {
    "code": {
      "description": "The importer's stable code for this kind of loss, for bug reports. Shown under Details.",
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
}
```

#### Value pair 3: ` /$defs/LossReport `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "additionalProperties": false,
  "description": "What an importer returns besides the design: what it could not carry over. The host shows\nthe summary and items to the user; `details` is the importer's own data, kept for programs.",
  "properties": {
    "details": true,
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
}
```

#### Value pair 7: ` /anyOf `

**0.43.0**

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
  }
]
```

**0.45.0**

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

Native metadata comparison only; runtime compatibility is not verified.
