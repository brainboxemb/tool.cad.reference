{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "browser.visibility — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-browser.visibility.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/browser.visibility.md)

[Current command](../commands/browser.visibility.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/unisolate ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /description `

**0.49.0**

```json
"Show or hide what is in the Browser: name one kind of target (`items`, `joints`, `features`,\n`folder`, `tree_folders` or `paths`). Saved with the design and undone like any other\nchange; the camera is not. With `isolate`, everything else is hidden."
```

**0.50.0**

```json
"Show or hide what is in the Browser: name one kind of target (`items`, `joints`, `features`,\n`folder`, `tree_folders` or `paths`). Saved with the design and undone like any other\nchange; the camera is not. With `isolate`, everything else is hidden; `unisolate` undoes that."
```

#### Value pair 2: ` /properties/unisolate `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "default": null,
  "description": "With `visible: true` and no target: put back what the Isolates since the last Unisolate\nhid, leaving changes made since alone; with none in effect, show everything. Default:\nfalse.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
