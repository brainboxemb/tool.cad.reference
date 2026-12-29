{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "file.revert_saved — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-file.revert_saved.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.revert_saved.md)

## Output: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /$defs/OpenedFile/properties/representations ` | **Not present** | ` {"description": "A STEP file that gives several shapes of a part, naming all but one as alternatives: every\nshape of each such part, and which one its bodies come from.", "items": {"$ref": "#/$defs/StepRepresentation"}, "type": "array"} ` |
| ` /$defs/RepresentationKind ` | **Not present** | ` {"description": "What a shape of a STEP file is made of.", "oneOf": [{"const": "exact", "description": "Exact solids or surfaces.", "type": "string"}, {"const": "tessellated", "description": "Triangles only.", "type": "string"}]} ` |
| ` /$defs/RepresentationStatus ` | See value pair 3 | See value pair 3 |
| ` /$defs/StepRepresentation ` | See value pair 4 | See value pair 4 |
| ` /description ` | `` "What `doc.open` returns: the shape depends on the kind of file opened." `` | `` "What `file.revert_saved` replies: what `doc.open` says of the file, and the design's new id." `` |
| ` /properties ` | See value pair 6 | See value pair 6 |
| ` /required ` | **Not present** | ` ["document_id"] ` |
| ` /title ` | ` "OpenResult" ` | ` "RevertedDesign" ` |
| ` /type ` | **Not present** | ` "object" ` |

#### Value pair 3: ` /$defs/RepresentationStatus `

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

#### Value pair 4: ` /$defs/StepRepresentation `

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

#### Value pair 6: ` /properties `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "document_id": {
    "description": "The id the design has from now on. The one it had before the revert names no open design.",
    "type": "string"
  },
  "finished_sketch": {
    "description": "Name of the sketch finished before this edit started.",
    "type": "string"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
