{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "file.insert_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-file.insert_step.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.insert_step.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /properties/path/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/path/description `

**0.75.0**

```json
"The file to insert: `.step`, `.stp`, `.stpz` or `.step.gz` (a packed STEP file), `.igs`,\n`.iges`, `.fcstd` or `.3dm` (any case), not blank and fewer than 4096 UTF-8 bytes; also\naccepts files an installed importer reads."
```

**0.76.0**

```json
"The file to insert: `.step`, `.stp`, `.stpz` or `.step.gz` (a packed STEP file), `.stpx`\n(STEP XML), `.igs`, `.iges`, `.fcstd` or `.3dm` (any case), not blank and fewer than 4096\nUTF-8 bytes; also accepts files an installed importer reads."
```

## Output: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /$defs/RepresentationKind ` | **Not present** | ` {"description": "What a shape of a STEP file is made of.", "oneOf": [{"const": "exact", "description": "Exact solids or surfaces.", "type": "string"}, {"const": "tessellated", "description": "Triangles only.", "type": "string"}]} ` |
| ` /$defs/RepresentationStatus ` | See value pair 2 | See value pair 2 |
| ` /$defs/StepInserted/properties/features_added/description ` | `` "FreeCAD only, with `history: features` or `sketches`: the ids of the features the rebuild\nadded (with `sketches`, the sketches)." `` | `` "FreeCAD, with `history: features` or `sketches`: the ids of the features the rebuild added\n(with `sketches`, the sketches). STEP XML with more than one part file: every Import feature." `` |
| ` /$defs/StepInserted/properties/representations ` | See value pair 4 | See value pair 4 |
| ` /$defs/StepRepresentation ` | See value pair 5 | See value pair 5 |

#### Value pair 2: ` /$defs/RepresentationStatus `

**0.75.0**

Not present.

**0.76.0**

```json
{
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
}
```

#### Value pair 4: ` /$defs/StepInserted/properties/representations `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "For each part the file gives several shapes of, naming all but one as alternatives (a mesh\n`LOD_1` beside the exact solid): every shape, and which one the part's bodies come from.\nOnly for a STEP file that names alternatives.",
  "items": {
    "$ref": "#/$defs/StepRepresentation"
  },
  "type": "array"
}
```

#### Value pair 5: ` /$defs/StepRepresentation `

**0.75.0**

Not present.

**0.76.0**

```json
{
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
