{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "browser.toggle_reference — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-browser.toggle_reference.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/browser.toggle_reference.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /description ` | `` "`browser.toggle_planes`, `browser.toggle_reference` and `browser.unisolate` take no\nparameters: an empty object." `` | `` "`browser.toggle_bodies`, `browser.toggle_planes`, `browser.toggle_reference` and `browser.unisolate` take no\nparameters: an empty object." `` |

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/Isolated/anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/Isolated/anyOf `

**0.77.0**

```json
[
  {
    "description": "The bodies kept, by name (`items`).",
    "items": {
      "type": "string"
    },
    "type": "array"
  },
  {
    "description": "The placements kept, by occurrence path (`paths`).",
    "items": {
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "type": "array"
  }
]
```

**0.79.0**

```json
[
  {
    "description": "The bodies or construction items kept, by name (`items`).",
    "items": {
      "type": "string"
    },
    "type": "array"
  },
  {
    "description": "The sketches kept, by id (`items`).",
    "items": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "type": "array"
  },
  {
    "description": "The placements kept, by occurrence path (`paths`).",
    "items": {
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "type": "array"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
