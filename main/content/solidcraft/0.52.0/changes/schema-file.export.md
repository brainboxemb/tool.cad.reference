{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "file.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-file.export.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/file.export.md)

[Current command](../commands/file.export.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/overwrite ` | **Not present** | ` {"default": null, "description": "Multi-file plugin folder output only: allow replacement of existing files (default false).", "type": ["boolean", "null"]} ` |
| ` /properties/path/description ` | ` "The file to write." ` | ` "The file to write. A multi-file plugin writes a zip for a .zip ending, otherwise a folder." ` |

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/ExportedFile/properties/bytes/description ` | ` "Its size in bytes." ` | ` "The returned buffer size in bytes (the zip size for multiple files)." ` |
| ` /$defs/ExportedFile/properties/files ` | **Not present** | ` {"description": "Every file written: the zip target itself, or the paths inside the destination folder.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/ExportedFile/properties/path/description ` | ` "The file written." ` | ` "The file or destination folder written." ` |
| ` /$defs/ExportedFile/required ` | ` ["path", "bytes", "format", "plugin"] ` | ` ["files", "path", "bytes", "format", "plugin"] ` |

Native metadata comparison only; runtime compatibility is not verified.
