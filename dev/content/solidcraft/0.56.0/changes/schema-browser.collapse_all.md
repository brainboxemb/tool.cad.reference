{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "browser.collapse_all — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-browser.collapse_all.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/browser.collapse_all.md)

[Current command](../commands/browser.collapse_all.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/FoldFolder ` | **Not present** | ` {"description": "A component folder whose branch is expanded or collapsed.", "enum": ["bodies", "sketches", "construction"], "type": "string"} ` |
| ` /$defs/FoldGroup ` | **Not present** | ` {"description": "A browser group's id.", "minimum": 0, "type": "integer"} ` |
| ` /description ` | See value pair 3 | See value pair 3 |
| ` /properties/folder ` | **Not present** | `` {"$ref": "#/$defs/FoldFolder", "description": "A folder (`bodies`, `sketches` or `construction`) to fold, scoped by `path` or `component`."} `` |
| ` /properties/group ` | **Not present** | `` {"$ref": "#/$defs/FoldGroup", "description": "A browser group to fold along with its nested subgroups, optionally scoped by `path` or `component`."} `` |

#### Value pair 3: ` /description `

**0.54.1**

```json
"Open every row of the Browser below a row (`browser.expand_all`) or close them, the row\nitself staying open (`browser.collapse_all`). Display only: not saved with the design and not\nan undo step. Give `path` or `component`, not both; neither takes the whole tree."
```

**0.56.0**

```json
"Open every row of the Browser below a row (`browser.expand_all`) or close them, the row\nitself staying open (`browser.collapse_all`). Display only: not saved with the design and not\nan undo step. Give `path` or `component`, not both; and `folder` or `group`, not both."
```

Native metadata comparison only; runtime compatibility is not verified.
