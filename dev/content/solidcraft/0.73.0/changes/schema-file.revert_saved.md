{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "file.revert_saved — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-file.revert_saved.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.revert_saved.md)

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

Native metadata comparison only; runtime compatibility is not verified.
