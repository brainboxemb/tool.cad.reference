{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "doc.open — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-doc.open.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/doc.open.md)

[Current command](../commands/doc.open.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/overwrite ` | **Not present** | `` {"default": null, "description": "With `split_to_files`: replace an existing `.sc` at the same path. Default: false.", "type": ["boolean", "null"]} `` |
| ` /properties/split_folder ` | **Not present** | `` {"default": null, "description": "With `split_to_files`: folder for the written `.sc` files. Default: the STEP file's directory.", "type": ["string", "null"]} `` |
| ` /properties/split_to_files ` | **Not present** | `` {"default": null, "description": "For a STEP file (`.step` / `.stp`): write each leaf product and assembly node as its\nown `.sc` under `split_folder`, then open the top assembly. Default: false.", "type": ["boolean", "null"]} `` |

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/OpenedDesign/properties/warnings/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/OpenedDesign/properties/warnings/description `

**0.52.0**

```json
"Only with `newer_file`: its notice, then a line for each part this version didn't read."
```

**0.53.0**

```json
"With `newer_file`: its notice, then a line for each part this version didn't read. Also\nwhat reading a linked design said, and, when a lock file left by an app that is gone\n(its process ended, its process id now belongs to another program, or it was not\nrefreshed for three minutes) stood beside the design, a line saying so and whether it\nwas removed (it is left in place when the design opens read-only)."
```

Native metadata comparison only; runtime compatibility is not verified.
