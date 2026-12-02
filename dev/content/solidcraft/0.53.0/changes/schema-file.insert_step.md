{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "file.insert_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-file.insert_step.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/file.insert_step.md)

[Current command](../commands/file.insert_step.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/overwrite ` | **Not present** | `` {"description": "With `split_to_files`: replace an existing `.sc` at the same path. Default: false (refused).", "type": ["boolean", "null"]} `` |
| ` /properties/split_folder ` | **Not present** | `` {"default": null, "description": "With `split_to_files`: folder for the written `.sc` files. Default: the STEP file's directory.", "type": ["string", "null"]} `` |
| ` /properties/split_to_files ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /properties/split_to_files `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "On a STEP file (`.step` / `.stp`): true writes each leaf product once as a `.sc` and each\nassembly as a `.sc` that links its children, under `split_folder`, then inserts the top\nassembly. Mutually exclusive with `flatten`. Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/split_files ` | **Not present** | `` {"description": "With `split_to_files`: every `.sc` written, including `split_root`.", "items": {"type": "string"}, "type": ["array", "null"]} `` |
| ` /properties/split_root ` | **Not present** | `` {"description": "With `split_to_files`: the top assembly (or part) `.sc` that was written and inserted.", "type": ["string", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
