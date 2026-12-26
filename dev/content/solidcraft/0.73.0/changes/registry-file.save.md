{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "file.save — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-file.save.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.save.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"path? (default: current file; a name that opens as another kind of file, such as .step, .stl or .dxf, is refused: file.export writes those); format?: container|json (default: json for .json, otherwise container); compression?: fast|compact (default: fast); cache_level?: 1..9 (how hard the saved model is compressed, for this save: 1 is fastest, 9 is smallest; default: the design's own level, the `cache_level` of document.metadata.set, else 6; a container only); cache?: bool (the evaluated model, so the design opens without rebuilding; default: true; left out, without waiting, while an imported file's check of its parts still runs); linked_bodies?: bool (the bodies of linked designs and linked STEP files, with a linked design's mesh bodies; false: the file keeps each link without its bodies, opening the design reads them from the linked files again, and a container has no saved model; a link whose file cannot be read now keeps its bodies and is named in warnings; default: as the design was last saved or opened, true for a new design); preview?: bool (saved display meshes, default: false); overwrite?: bool (replace the design's file even though another program or computer changed it since it was opened or saved; without it that save is refused); sign?: bool (the app's own Save only: sign the save with GnuPG, appending a provenance record; container only; a script or agent is refused); signing_key?: fingerprint or user id (default: GnuPG's default signing key) → signature: {method, fingerprint, user_id?} when signed"
```

**0.73.0**

```json
"path? (default: current file; a name that opens as another kind of file, such as .step, .stl or .dxf, is refused: file.export writes those); format?: container|json (default: json for .json, otherwise container); compression?: fast|compact (default: fast); cache_level?: 1..9 (how hard the saved model is compressed, for this save: 1 is fastest, 9 is smallest; default: the design's own level, the `cache_level` of document.metadata.set, else 6; a container only); cache?: bool (the evaluated model, so the design opens without rebuilding; default: true; left out, without waiting, while an imported file's check of its parts still runs); linked_bodies?: bool (the bodies of linked designs and linked STEP files, with a linked design's mesh bodies; false: the file keeps each link without its bodies, opening the design reads them from the linked files again, and a container has no saved model; a link whose file cannot be read now keeps its bodies and is named in warnings; default: as the design was last saved or opened, true for a new design); preview?: bool (saved display meshes, default: false); overwrite?: bool (replace the design's file even though another program or computer changed it since it was opened or saved; without it that save is refused); sign?: bool (the app's own Save only: sign the save with GnuPG, appending a provenance record; container only; a script or agent is refused); signing_key?: fingerprint or user id (default: GnuPG's default signing key) → signature: {method, fingerprint, user_id?} when signed; also_export?: [stl|3mf|step] (once the design is written, also export it beside the design file with the same base name, part.sc → part.stl, part.3mf, part.step, as file.export with nothing selected and its default options; an existing file of that name is replaced, each written atomically; default: the design's own choice, its `also_export` property set in Design Properties or with document.metadata.set, none when it has none; [] writes none; an export that fails does not fail the save → also_exported: [{format, path, error?}]; a design with no bodies writes none); → print_faces_left_out: the bodies the design shows, by their shown names, whose print faces the file was written without, because they are not kept (the app's Keep print faces preference, off by default; the design keeps them); empty otherwise; drawings_moved_in as file.save_as"
```

Native metadata comparison only; runtime compatibility is not verified.
