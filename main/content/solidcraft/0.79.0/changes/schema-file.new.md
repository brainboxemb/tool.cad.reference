{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "file.new — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-file.new.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.new.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.77.0**

```json
"Start a new, empty design and make it the current one. Without `new_tab` it replaces the\ndesign that is open (save it first: this does not ask). A name you give is kept by Save As.\nNot an undo step."
```

**0.79.0**

```json
"Start a new, empty design and make it the current one. It replaces the design that is open. In\nthe desktop window one with unsaved changes stays open instead, and the new design gets a tab of\nits own; the command line and headless servers hold one design, so there those changes are lost\n(save it first: this does not ask). A name you give is kept by Save As.\nNot an undo step."
```

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/kept_open ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/KeptOpen"}, {"type": "null"}], "description": "The design left open in its own tab because it has unsaved changes, where the new one\nwould have replaced it."} ` |
| ` /properties/warning ` | **Not present** | ` {"description": "Where there are no tabs: that the design replaced had unsaved changes, which are gone.", "type": ["string", "null"]} ` |

#### Value pair 1: ` /$defs `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "KeptOpen": {
    "description": "A design a command left open with its unsaved changes, and started another one beside.",
    "properties": {
      "document_id": {
        "description": "Its id, as `document.list` gives it: `document.activate` shows it.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "description": "Its name, as its tab shows it.",
        "type": "string"
      }
    },
    "required": [
      "document_id",
      "name"
    ],
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
