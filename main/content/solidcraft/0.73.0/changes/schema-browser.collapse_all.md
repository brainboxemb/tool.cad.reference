{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "browser.collapse_all — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-browser.collapse_all.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/browser.collapse_all.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.61.0**

```json
"Open every row of the Browser below a row (`browser.expand_all`) or close them, the row\nitself staying open (`browser.collapse_all`). Display only: not saved with the design and not\nan undo step. Give `path` or `component`, not both; and `folder` or `group`, not both."
```

**0.73.0**

```json
"Open every row of the Browser below a row (`browser.expand_all`), open only the visible\nbranches while closing hidden and non-visibility rows (`browser.expand_visible`), or close\nthem, the row itself staying open (`browser.collapse_all`). Display only: not saved with the\ndesign and not an undo step. Give `path` or `component`, not both; and `folder` or `group`,\nnot both."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | `` "What `browser.expand_all` and `browser.collapse_all` return: which Browser rows start open\nand which closed." `` | `` "What `browser.expand_all`, `browser.expand_visible`, and `browser.collapse_all` return: which\nBrowser rows start open and which closed." `` |
| ` /properties/close ` | **Not present** | `` {"description": "Tree keys to close (`browser.expand_visible` closes hidden and non-visibility rows so only\nvisible branches remain open), sorted.", "items": {"type": "string"}, "type": "array"} `` |
| ` /properties/open/description ` | `` "True after `browser.expand_all`, false after `browser.collapse_all`." `` | `` "True after `browser.expand_all` or `browser.expand_visible`, false after `browser.collapse_all`." `` |

Native metadata comparison only; runtime compatibility is not verified.
