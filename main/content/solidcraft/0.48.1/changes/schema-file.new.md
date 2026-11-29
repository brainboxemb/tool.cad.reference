{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "file.new — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-file.new.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/file.new.md)

[Current command](../commands/file.new.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /description ` | ` "Start a new, empty design and make it the current one, replacing the design that is open\n(save it first: this does not ask). A name you give is kept by Save As. Not an undo step." ` | `` "Start a new, empty design and make it the current one. Without `new_tab` it replaces the\ndesign that is open (save it first: this does not ask). A name you give is kept by Save As.\nNot an undo step." `` |
| ` /properties/new_tab ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/new_tab `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "default": null,
  "description": "true opens the new design in a tab of its own, after the active one, and shows it: the\ndesign that was open stays open, as it was, and every command after this one acts on the\nnew design. It always opens a tab, even when the active design is empty. Only a window with\ndesign tabs has them: the command line and headless servers refuse it. Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/document_id ` | **Not present** | `` {"description": "With `new_tab`: the new design's id, as `document.list` and `document.revision` give it.", "type": ["string", "null"]} `` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
