{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "component.links — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-component.links.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/component.links.md)

[Current command](../commands/component.links.md)

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/LinkInfo/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/LinkSource ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/LinkInfo/anyOf `

**0.49.0**

```json
[
  {
    "description": "The file was looked for.",
    "properties": {
      "changed": {
        "description": "Whether the file is no longer what this design last read (`component.update_links`\nreads it again); null when it is not found or the link is older than this record.\nTrue also for a link that has no bodies yet: the design was saved without them and\nhas not read the file since it opened.",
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

**0.50.0**

```json
[
  {
    "description": "The file was looked for.",
    "properties": {
      "changed": {
        "description": "Whether the file is no longer what this design last read (`component.update_links`\nreads it again); null when it is not found or the link is older than this record.\nTrue also for a link that has no bodies yet: the design was saved without them and\nhas not read the file since it opened.",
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
      "importer": {
        "anyOf": [
          {
            "$ref": "#/$defs/LinkSource"
          },
          {
            "type": "null"
          }
        ],
        "description": "What read the linked file and would read it again: `step`, or an importer plugin.\nLeft out for a linked design."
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
      "importer": {
        "anyOf": [
          {
            "$ref": "#/$defs/LinkSource"
          },
          {
            "type": "null"
          }
        ],
        "description": "What read the linked file and would read it again: `step`, or an importer plugin.\nLeft out for a linked design."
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
      "importer": {
        "anyOf": [
          {
            "$ref": "#/$defs/LinkSource"
          },
          {
            "type": "null"
          }
        ],
        "description": "What read the linked file and would read it again: `step`, or an importer plugin.\nLeft out for a linked design."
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

#### Value pair 2: ` /$defs/LinkSource `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "description": "The reader a linked file comes through, as `component.links` lists it: what Update Links asks\nto read the file again.",
  "properties": {
    "available": {
      "description": "Plugin only: whether the plugin is installed and on, so Update Links can read the file again.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "description": "`step` for the built-in STEP reader, else an importer plugin's `plugin.entry`.",
      "type": "string"
    },
    "installed_version": {
      "description": "Plugin only: the version installed now, when it differs from `version` or the plugin is off.",
      "type": [
        "string",
        "null"
      ]
    },
    "needs": {
      "description": "Plugin only, when it is not available: which plugin and version the link needs, and why it\ncan't be used. The component keeps the bodies it has.",
      "type": [
        "string",
        "null"
      ]
    },
    "plugin": {
      "description": "The importer plugin's id; left out for a built-in reader.",
      "type": [
        "string",
        "null"
      ]
    },
    "version": {
      "description": "The version of the plugin that read the file last; left out for a built-in reader.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "format"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
