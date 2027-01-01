{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "browser.visibility — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-browser.visibility.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/browser.visibility.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/folder/description ` | See value pair 1 | See value pair 1 |
| ` /properties/isolate/description ` | See value pair 2 | See value pair 2 |
| ` /properties/items/description ` | `` "Sketches, bodies, construction items, joints, joint origins or origin items, by key. With `isolate` and\n`visible: true`: the bodies to keep." `` | `` "Sketches, bodies, construction items, joints, joint origins or origin items, by key. With `isolate` and\n`visible: true`: the bodies, sketches or construction items to keep, all of one kind." `` |
| ` /properties/paths/description ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /properties/folder/description `

**0.77.0**

```json
"All of a kind: bodies, sketches, construction, origin, joints, routes or all. Showing also shows\nthe browser folders and groups that hold it, and `all` takes in the occurrence hides."
```

**0.79.0**

```json
"All of a kind: bodies, sketches, construction, origin, joints, routes or all. Showing also shows\nthe browser folders and groups that hold it, and `all` takes in the occurrence hides. With `paths` and\n`visible: true`, `bodies` shows every body in those placements and leaves the rest as it is."
```

#### Value pair 2: ` /properties/isolate/description `

**0.77.0**

```json
"With `paths`, or `items` of bodies, and `visible: true`: show only those and hide\neverything else, other placements as placements. Default: false."
```

**0.79.0**

```json
"With `visible: true`. With `paths`, or `items` of bodies: show only those and hide\neverything else, other placements as placements. With `items` that are all sketches or all\nconstruction items: hide the others in that Browser folder of their component, and nothing\nelse. Default: false."
```

#### Value pair 4: ` /properties/paths/description `

**0.77.0**

```json
"Exact placements and their descendants, each by its occurrence ids."
```

**0.79.0**

```json
"Exact placements and their descendants, each by its occurrence ids. Hiding one and showing\nit again leaves the bodies hidden one by one below it hidden. Showing one that is not\nhidden itself, or whose bodies are all hidden, shows them too."
```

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
