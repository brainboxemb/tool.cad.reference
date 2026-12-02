{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "plugin.install — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-plugin.install.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/plugin.install.md)

[Current command](../commands/plugin.install.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/ControlsSpec ` | See value pair 1 | See value pair 1 |
| ` /$defs/Widget/oneOf ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/ControlsSpec `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "additionalProperties": false,
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "root": {
      "description": "The root node of the tree."
    }
  },
  "required": [
    "root"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/Widget/oneOf `

**0.52.0**

```json
[
  {
    "enum": [
      "unknown"
    ],
    "type": "string"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "group": {
        "items": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      }
    },
    "required": [
      "group"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "tabs": {
        "items": {
          "$ref": "#/$defs/Tab"
        },
        "type": "array"
      }
    },
    "required": [
      "tabs"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "split": {
        "$ref": "#/$defs/SplitSpec"
      }
    },
    "required": [
      "split"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "toolbar": {
        "items": {
          "$ref": "#/$defs/ButtonSpec"
        },
        "type": "array"
      }
    },
    "required": [
      "toolbar"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "button": {
        "$ref": "#/$defs/ButtonSpec"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "button"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "form": {
        "$ref": "#/$defs/FormSpec"
      }
    },
    "required": [
      "form"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "item-list": {
        "$ref": "#/$defs/ListSpec"
      }
    },
    "required": [
      "item-list"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "item-tree": {
        "$ref": "#/$defs/TreeSpec"
      }
    },
    "required": [
      "item-tree"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "table": {
        "$ref": "#/$defs/TableSpec"
      }
    },
    "required": [
      "table"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "chart": {
        "$ref": "#/$defs/ChartSpec"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "chart"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "text": {
        "type": "string"
      }
    },
    "required": [
      "text"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "progress": {
        "type": "string"
      }
    },
    "required": [
      "progress"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "empty-state": {
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "empty-state"
    ],
    "type": "object"
  }
]
```

**0.53.0**

```json
[
  {
    "enum": [
      "unknown"
    ],
    "type": "string"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "group": {
        "items": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      }
    },
    "required": [
      "group"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "tabs": {
        "items": {
          "$ref": "#/$defs/Tab"
        },
        "type": "array"
      }
    },
    "required": [
      "tabs"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "split": {
        "$ref": "#/$defs/SplitSpec"
      }
    },
    "required": [
      "split"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "toolbar": {
        "items": {
          "$ref": "#/$defs/ButtonSpec"
        },
        "type": "array"
      }
    },
    "required": [
      "toolbar"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "button": {
        "$ref": "#/$defs/ButtonSpec"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "button"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "form": {
        "$ref": "#/$defs/FormSpec"
      }
    },
    "required": [
      "form"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "item-list": {
        "$ref": "#/$defs/ListSpec"
      }
    },
    "required": [
      "item-list"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "item-tree": {
        "$ref": "#/$defs/TreeSpec"
      }
    },
    "required": [
      "item-tree"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "table": {
        "$ref": "#/$defs/TableSpec"
      }
    },
    "required": [
      "table"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "chart": {
        "$ref": "#/$defs/ChartSpec"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "chart"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "text": {
        "type": "string"
      }
    },
    "required": [
      "text"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "progress": {
        "type": "string"
      }
    },
    "required": [
      "progress"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "empty-state": {
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "empty-state"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A tree of the app's own UI kit controls (UI version 2).",
    "properties": {
      "controls": {
        "$ref": "#/$defs/ControlsSpec"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "controls"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
