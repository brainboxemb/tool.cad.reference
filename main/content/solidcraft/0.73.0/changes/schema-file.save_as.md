{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "file.save_as — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-file.save_as.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.save_as.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/also_export ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/also_export `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Once the design file is written, also export the design beside it with the same base\nname (`part.sc` → `part.stl`, `part.3mf`, `part.step`), as `file.export` writes it with\nnothing selected and its default options. A file already there is replaced; each is\nwritten atomically. An export that fails is listed in the reply's `also_exported` with\nits error and does not fail the save. A design with no bodies writes none. Default: the\ndesign's own choice (its `also_export` property), none when it has none; an empty list\nwrites none.",
  "items": {
    "enum": [
      "stl",
      "3mf",
      "step"
    ],
    "type": "string"
  },
  "type": "array",
  "uniqueItems": true
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/AlsoExported ` | See value pair 1 | See value pair 1 |
| ` /properties/also_exported ` | **Not present** | `` {"description": "With `also_export`: each file exported beside the design, and why one was not written.", "items": {"$ref": "#/$defs/AlsoExported"}, "type": ["array", "null"]} `` |
| ` /properties/drawings_moved_in ` | See value pair 3 | See value pair 3 |
| ` /properties/print_faces_left_out ` | See value pair 4 | See value pair 4 |
| ` /properties/warnings/description ` | ` "Save notices shown in the desktop app, including an omitted model cache." ` | `` "Save notices shown in the desktop app, including an omitted model cache, unless it was\nomitted only because a sketch is open (`cache_not_saved` alone says that)." `` |
| ` /required ` | ` ["path", "bytes", "name"] ` | ` ["path", "bytes", "name", "print_faces_left_out"] ` |

#### Value pair 1: ` /$defs/AlsoExported `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A file a save's `also_export` wrote beside the design, or failed to.",
  "properties": {
    "error": {
      "description": "Why it was not written; absent when it was. A file already at `path` is then as it was.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "description": "The format: `stl`, `3mf` or `step`.",
      "type": "string"
    },
    "path": {
      "description": "The file beside the design.",
      "type": "string"
    }
  },
  "required": [
    "format",
    "path"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /properties/drawings_moved_in `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Saving to another file: the drawings the design kept in drawing files (`.scdwg`) of their\nown, by name. The new file holds them itself; the drawing files are not changed and still\ndraw the original (#39388). Absent when there are none.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

#### Value pair 4: ` /properties/print_faces_left_out `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The bodies the design shows, by their shown names (each placement of a component by its\nown), whose print faces (`body.print_face`) the file was written without, because print\nfaces are not kept (#11512); the design on screen keeps them. Empty when it has none or\nthey are kept.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
