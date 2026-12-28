{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "file.export_step — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-file.export_step.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.export_step.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"path; bodies?: [names] (default: every body; a design with components then exports as a STEP assembly); visible_only?: bool (default false: true writes only the bodies the view shows, leaving hidden bodies out, and a design with components keeps the components of the bodies shown, unless structure is products; refused with bodies, and when no body is visible); structure?: products (one product per placed body under one assembly, without instance_suffix: false) or component (use the sole top-level occurrence as the root, with no root bodies, translation, rotation, bodies selection or body hidden under visible_only); both omit face names, named selections and PMI; face_names?: {body: {persistent_face_name: export_name}}; persistent_face_names?: bool (default false; true: every face not in face_names is named by its persistent name, the one model.faces lists); named_selections?: bool (default false; true: use saved face-only selections as names and write a flat STEP file, refusing missing faces or conflicting names); for other named-face exports, a design with components and several bodies lists the placed bodies for flat export; stamp?: bool (default false: the header as before; true: the design's provenance stamp as extra FILE_DESCRIPTION strings, solidcraft:design-hash=<hex> and the like, for file.verify_export, and stamp in the reply); instance_suffix?: bool (default true: keep :1, :2 occurrence index suffixes in STEP assembly exports; false: omit the :n suffix to preserve clean base names); ap242_edition?: 1|3|4 (default 1: the edition of AP242 the file declares, for a receiver that asks for Edition 3 or 4; the model and PMI records are the same) → {path, bytes, format, ap242_edition?, warnings?, skipped?}: STEP, whatever the path's extension"
```

**0.75.0**

```json
"path; bodies?: [names] (default: every body; a design with components then exports as a STEP assembly); visible_only?: bool (default false: true writes only the bodies the view shows, leaving hidden bodies out, and a design with components keeps the components of the bodies shown, unless structure is products; refused with bodies, and when no body is visible); structure?: products (one product per placed body under one assembly, without instance_suffix: false) or component (use the sole top-level occurrence as the root, with no root bodies, translation, rotation, bodies selection or body hidden under visible_only); both omit face names, named selections and PMI; face_names?: {body: {persistent_face_name: export_name}}; persistent_face_names?: bool (default false; true: every face not in face_names is named by its persistent name, the one model.faces lists); named_selections?: bool (default false; true: use saved face-only selections as names and write a flat STEP file, refusing missing faces or conflicting names); for other named-face exports, a design with components and several bodies lists the placed bodies for flat export; stamp?: bool (default false: the header as before; true: the design's provenance stamp as extra FILE_DESCRIPTION strings, solidcraft:design-hash=<hex> and the like, for file.verify_export, and stamp in the reply); instance_suffix?: bool (default true: keep :1, :2 occurrence index suffixes in STEP assembly exports; false: omit the :n suffix to preserve clean base names); ap242_edition?: 1|3|4 (default 1: the edition of AP242 the file declares, for a receiver that asks for Edition 3 or 4; the model and PMI records are the same) → {path, bytes, format, ap242_edition?, warnings?, skipped?}: STEP, whatever the path's extension, but .stpx is refused: it names STEP as XML, which is not written"
```

Native metadata comparison only; runtime compatibility is not verified.
