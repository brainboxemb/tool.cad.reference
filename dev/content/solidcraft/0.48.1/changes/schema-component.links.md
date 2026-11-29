{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "component.links — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-component.links.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/component.links.md)

[Current command](../commands/component.links.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/LinkInfo/anyOf ` | See value pair 1 | See value pair 1 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 1: ` /$defs/LinkInfo/anyOf `

**0.45.0**

```json
[
  {
    "description": "The file was looked for.",
    "properties": {
      "changed": {
        "description": "Whether the file is no longer what this design last read (`component.update_links`\nreads it again); null when it is not found or the link is older than this record.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "component": {
        "description": "The component, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "configuration": {
        "description": "Selected source configuration row id; absent when following the saved source state.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "file": {
        "description": "The file it resolves to.",
        "type": "string"
      },
      "found": {
        "description": "Whether the file is there; null when that can't be told.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "name": {
        "type": [
          "string",
          "null"
        ]
      },
      "path": {
        "description": "The link as stored.",
        "type": "string"
      },
      "reason": {
        "description": "What to show about it. Left out with `state`.",
        "type": [
          "string",
          "null"
        ]
      },
      "state": {
        "anyOf": [
          {
            "$ref": "#/$defs/LinkState"
          },
          {
            "type": "null"
          }
        ],
        "description": "Why the file can't be reached: `missing`, `unreadable` or `not_allowed`. Left out\nwhen it can be read."
      }
    },
    "required": [
      "component",
      "name",
      "path",
      "file",
      "found",
      "changed"
    ],
    "type": "object"
  },
  {
    "description": "The file is on a network location that is not allowed.",
    "properties": {
      "component": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "configuration": {
        "description": "Selected source configuration row id; absent when following the saved source state.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "file": {
        "type": "string"
      },
      "found": {
        "description": "Always null: it is not looked for.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "host": {
        "description": "The network location.",
        "type": "string"
      },
      "name": {
        "type": [
          "string",
          "null"
        ]
      },
      "path": {
        "type": "string"
      },
      "reason": {
        "type": "string"
      },
      "state": {
        "$ref": "#/$defs/LinkState",
        "description": "Always `not_allowed`."
      }
    },
    "required": [
      "component",
      "name",
      "path",
      "file",
      "found",
      "host",
      "state",
      "reason"
    ],
    "type": "object"
  },
  {
    "description": "The path names a device.",
    "properties": {
      "component": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "configuration": {
        "description": "Selected source configuration row id; absent when following the saved source state.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "file": {
        "type": "string"
      },
      "found": {
        "description": "Always null: it is not looked for.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "name": {
        "type": [
          "string",
          "null"
        ]
      },
      "path": {
        "type": "string"
      },
      "reason": {
        "type": "string"
      },
      "state": {
        "$ref": "#/$defs/LinkState",
        "description": "Always `unreadable`."
      }
    },
    "required": [
      "component",
      "name",
      "path",
      "file",
      "found",
      "state",
      "reason"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "The file was looked for.",
    "properties": {
      "changed": {
        "description": "Whether the file is no longer what this design last read (`component.update_links`\nreads it again); null when it is not found or the link is older than this record.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "component": {
        "description": "The component, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "configuration": {
        "description": "Selected source configuration row id; absent when following the saved source state.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "file": {
        "description": "The file it resolves to.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "found": {
        "description": "Whether the file is there; null when that can't be told.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "name": {
        "type": [
          "string",
          "null"
        ]
      },
      "path": {
        "description": "The link as stored.",
        "type": "string"
      },
      "reason": {
        "description": "What to show about it. Left out with `state`.",
        "type": [
          "string",
          "null"
        ]
      },
      "state": {
        "anyOf": [
          {
            "$ref": "#/$defs/LinkState"
          },
          {
            "type": "null"
          }
        ],
        "description": "Why the file can't be reached: `missing`, `unreadable` or `not_allowed`. Left out\nwhen it can be read."
      }
    },
    "required": [
      "component",
      "name",
      "path",
      "file",
      "found",
      "changed"
    ],
    "type": "object"
  },
  {
    "description": "The file is on a network location that is not allowed.",
    "properties": {
      "component": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "configuration": {
        "description": "Selected source configuration row id; absent when following the saved source state.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "file": {
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "found": {
        "description": "Always null: it is not looked for.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "host": {
        "description": "The network location.",
        "type": "string"
      },
      "name": {
        "type": [
          "string",
          "null"
        ]
      },
      "path": {
        "type": "string"
      },
      "reason": {
        "type": "string"
      },
      "state": {
        "$ref": "#/$defs/LinkState",
        "description": "Always `not_allowed`."
      }
    },
    "required": [
      "component",
      "name",
      "path",
      "file",
      "found",
      "host",
      "state",
      "reason"
    ],
    "type": "object"
  },
  {
    "description": "The path names a device.",
    "properties": {
      "component": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "configuration": {
        "description": "Selected source configuration row id; absent when following the saved source state.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "file": {
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "found": {
        "description": "Always null: it is not looked for.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "name": {
        "type": [
          "string",
          "null"
        ]
      },
      "path": {
        "type": "string"
      },
      "reason": {
        "type": "string"
      },
      "state": {
        "$ref": "#/$defs/LinkState",
        "description": "Always `unreadable`."
      }
    },
    "required": [
      "component",
      "name",
      "path",
      "file",
      "found",
      "state",
      "reason"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
