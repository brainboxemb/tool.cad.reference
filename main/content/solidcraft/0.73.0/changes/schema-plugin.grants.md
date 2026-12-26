{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "plugin.grants — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-plugin.grants.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/plugin.grants.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/GrantStatus/oneOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/GrantStatus/oneOf `

**0.61.0**

```json
[
  {
    "const": "current",
    "description": "It was approved for the installed manifest and component.",
    "type": "string"
  },
  {
    "const": "changed",
    "description": "The installed plugin changed since: it runs only after it is installed and approved again.",
    "type": "string"
  },
  {
    "const": "not_installed",
    "description": "No plugin of this id is installed.",
    "type": "string"
  },
  {
    "const": "unreadable",
    "description": "The installed plugin could not be read (the caller's file scope, a damaged package).",
    "type": "string"
  }
]
```

**0.73.0**

```json
[
  {
    "const": "current",
    "description": "It was approved for the installed manifest and component.",
    "type": "string"
  },
  {
    "const": "changed",
    "description": "The installed plugin changed since: it runs only after it is installed and approved again.",
    "type": "string"
  },
  {
    "const": "not_installed",
    "description": "No plugin of this id is installed.",
    "type": "string"
  },
  {
    "const": "unreadable",
    "description": "The app could not read the installed plugin, for example because the package is damaged.",
    "type": "string"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
