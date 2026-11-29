{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "file.export_stl — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-file.export_stl.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/file.export_stl.md)

[Current command](../commands/file.export_stl.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/SolidsParam ` | See value pair 1 | See value pair 1 |
| ` /properties/ascii ` | **Not present** | ` {"default": null, "description": "True writes ASCII STL instead of binary. Default: false.", "type": ["boolean", "null"]} ` |
| ` /properties/solids ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/SolidsParam `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "description": "What `solids` splits an STL export into.",
  "oneOf": [
    {
      "const": "body",
      "description": "One solid for the file, as always.",
      "type": "string"
    },
    {
      "const": "face",
      "description": "One named solid for each B-rep face (ASCII STL only).",
      "type": "string"
    }
  ]
}
```

#### Value pair 3: ` /properties/solids `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/SolidsParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "`body` (the default) writes one solid for the file; `face` writes one `solid <name>` block\nfor each B-rep face, named by the face's persistent name, for CFD meshers\n(docs/formats/stl-face-solids.md). `face` needs `ascii: true`."
}
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/format/description ` | `` "The format written: Step, StlBinary, ThreeMf or Obj (and for `file.export` and\n`file.save_mesh` also StlAscii or ThreeMfTagged, and for `file.export` also Design and Glb)." `` | `` "The format written: Step, StlBinary, ThreeMf or Obj (and for `file.export` and\n`file.save_mesh` also StlAscii or ThreeMfTagged, and for `file.export` also Design, Glb, Usd\nand Rhino)." `` |

Native metadata comparison only; runtime compatibility is not verified.
