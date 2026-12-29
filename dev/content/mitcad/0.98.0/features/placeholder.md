{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "placeholder",
  "type": "reference",
  "url": "/mitcad/0.98.0/features/placeholder.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.98.0/features/placeholder.json)

Import and export \> The import's outcomes on the timeline \> Placeholders: placeholder

## Native reference text

#### Placeholders: placeholder

An item skipped because it was suppressed or failed in the file (the
`.f3d` import's `suppressed in the file`, `the file keeps no result for
it ...`, `failed in the file: ...`; FreeCAD's `suppressed in FreeCAD`)
becomes a placeholder at its place, suppressed, named after the item
(when the name is free, else `Placeholder<n>`), its note the report's
note:

```json
{"type": "placeholder", "item_type": "ExtrudeFeature"}
```

It builds nothing; unsuppressed, it warns that it builds nothing. A
placeholder of an item the file suppressed only through an item it
depends on has a note ending `(suppressed through an item it depends
on)`.

Tests: `core.model` (`document::import_notes`: status, message, save and
reopen, an edit clearing the note), `core.import` (`timeline_note_tests`:
fallbacks, partial sketches and placeholders of an `.f3d` design), and
[tools/ui-import-status-test.sh](../../../../tools/ui-import-status-test.sh).
