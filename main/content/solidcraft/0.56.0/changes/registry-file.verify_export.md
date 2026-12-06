{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "file.verify_export — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-file.verify_export.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/file.verify_export.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "shield",
  "id": "file.verify_export",
  "label": "Verify Export",
  "panel": "",
  "params": "path: an exported .pdf, .svg or .step file; design? (default: the design's current file) → {path, kind, design, status: match | changed | not_stamped, stamp?: {design, drawing?, revision?, design_hash, provenance_head?, signer?, signer_fingerprint?, version}, design_hash, provenance_head?, provenance_head_matches?, revision_in_design?, newest_revision?, signature: {status: unsigned | valid | not_covered | invalid | unsupported, reason?, covers_export, record?, signer?, fingerprint?}}. Checks the provenance stamp a drawing export (stamp, on by default for PDF) or a STEP export (stamp: true) carries against the design file: match when the export was made from exactly the file's content, changed when the design changed since; which drawing revision it shows and whether the design still lists it; and whether a verified signed save of the design signed the exported content. An unsigned design reports signature status unsigned, not an error. Reads local files only.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
