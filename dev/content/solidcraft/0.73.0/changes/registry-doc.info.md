{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "doc.info — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-doc.info.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/doc.info.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"→ path (the design's file; null until it is first saved), read_only (a save to its own file is refused), unsaved (changes its file does not hold, as document.inspect's dirty), disk ({len, modified_ns}: size in bytes and modification time in nanoseconds since the Unix epoch as a decimal string, when it was opened or last saved; null without a file, in the browser, or when they could not be read), document_id (as document.revision). In a plugin run: the design the run started on, as it was before the run. Read-only"
```

**0.73.0**

```json
"→ path (the design's file; null until it is first saved), read_only (a save to its own file is refused), unsaved (changes its file does not hold, as document.inspect's dirty), disk ({len, modified_ns}: size in bytes and modification time in nanoseconds since the Unix epoch as a decimal string, when it was opened or last saved; null without a file, in the browser, or when they could not be read), document_id (as document.revision), version (the SolidCraft version that answers this, from its running build). In a plugin run: the design the run started on, as it was before the run. Read-only"
```

Native metadata comparison only; runtime compatibility is not verified.
