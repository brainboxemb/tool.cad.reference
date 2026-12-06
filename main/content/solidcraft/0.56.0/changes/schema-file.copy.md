{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "file.copy — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-file.copy.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/file.copy.md)

[Current command](../commands/file.copy.md)

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/warnings/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/warnings/description `

**0.54.1**

```json
"Set when the check for link cycles reached its limit before it finished: the file is\nfiled, and no cycle was found in the links checked."
```

**0.56.0**

```json
"Set when the check for link cycles reached its limit before it finished: the file is\nfiled, and no cycle was found in the links checked. A move also names here each saved\ndesign, in the moved file's old folder or the folder above it, whose component link to\nthe file is now missing."
```

Native metadata comparison only; runtime compatibility is not verified.
