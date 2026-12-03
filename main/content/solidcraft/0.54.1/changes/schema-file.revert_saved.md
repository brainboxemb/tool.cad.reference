{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "file.revert_saved — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-file.revert_saved.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/file.revert_saved.md)

[Current command](../commands/file.revert_saved.md)

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/OpenedDesign/properties/link_warning ` | **Not present** | `` {"description": "The component dependency check's warning, also included in `warnings`.", "type": ["string", "null"]} `` |
| ` /$defs/OpenedDesign/properties/warnings/description ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/OpenedDesign/properties/warnings/description `

**0.53.0**

```json
"With `newer_file`: its notice, then a line for each part this version didn't read. Also\nwhat reading a linked design said, and, when a lock file left by an app that is gone\n(its process ended, its process id now belongs to another program, or it was not\nrefreshed for three minutes) stood beside the design, a line saying so and whether it\nwas removed (it is left in place when the design opens read-only)."
```

**0.54.1**

```json
"Notices about component link cycles, then with `newer_file` its notice and a line for each\npart this version didn't read. Also what reading a linked design said, and, when a lock\nfile left by an app that is gone (its process ended, its process id now belongs to another\nprogram, or it was not refreshed for three minutes) stood beside the design, a line saying\nso and whether it was removed (it is left in place when the design opens read-only)."
```

Native metadata comparison only; runtime compatibility is not verified.
