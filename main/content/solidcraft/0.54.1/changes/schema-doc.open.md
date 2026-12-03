{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "doc.open — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-doc.open.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/doc.open.md)

[Current command](../commands/doc.open.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/body_index ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/body_index `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "default": null,
  "description": "For a STEP file (`.step`, `.stp`) read by SolidCraft's own reader: import only the body\noccurrence with this zero-based index, in the reader's order. A body that cannot be read\nkeeps its index, and each placement of a repeated part has an index of its own. An index\npast the last, or a file or reader that cannot select, is refused. Default: every body.",
  "format": "uint",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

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
