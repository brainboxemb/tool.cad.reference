{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "panel.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-panel.list.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/panel.list.md)

[Current command](../commands/panel.list.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/Availability/oneOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/Column/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/DockReturn/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/HeaderActionSpec/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/HostCapabilities/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/HostEffect/oneOf ` | See value pair 6 | See value pair 6 |
| ` /$defs/InteractionState/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Layout/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/LayoutReply/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/PanelFeatures/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/PanelInstance/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/PanelSpec/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/PlacementMemory/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Point/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ReturnTab/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Section/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SectionLocation/oneOf ` | See value pair 17 | See value pair 17 |
| ` /$defs/Size/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 1: ` /$defs/Availability/oneOf `

**0.45.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "state": {
        "const": "available",
        "type": "string"
      }
    },
    "required": [
      "state"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "reason": {
        "type": "string"
      },
      "state": {
        "const": "unavailable",
        "type": "string"
      }
    },
    "required": [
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
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "state": {
        "const": "available",
        "type": "string"
      }
    },
    "required": [
      "state"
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
      "reason": {
        "type": "string"
      },
      "state": {
        "const": "unavailable",
        "type": "string"
      }
    },
    "required": [
      "state",
      "reason"
    ],
    "type": "object"
  }
]
```

#### Value pair 6: ` /$defs/HostEffect/oneOf `

**0.45.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "instance": {
        "type": "string"
      },
      "type": {
        "const": "focus",
        "type": "string"
      }
    },
    "required": [
      "type",
      "instance"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "instance": {
        "type": "string"
      },
      "type": {
        "const": "peek",
        "type": "string"
      }
    },
    "required": [
      "type",
      "instance"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "type": {
        "const": "dismiss_peek",
        "type": "string"
      }
    },
    "required": [
      "type"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "host": {
        "type": "string"
      },
      "section": {
        "type": "string"
      },
      "type": {
        "const": "create_native",
        "type": "string"
      }
    },
    "required": [
      "type",
      "host",
      "section"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "host": {
        "type": "string"
      },
      "section": {
        "type": "string"
      },
      "type": {
        "const": "rebind_native",
        "type": "string"
      }
    },
    "required": [
      "type",
      "host",
      "section"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "host": {
        "type": "string"
      },
      "type": {
        "const": "release_native",
        "type": "string"
      }
    },
    "required": [
      "type",
      "host"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "action": {
        "type": "string"
      },
      "instance": {
        "type": "string"
      },
      "type": {
        "const": "header_action",
        "type": "string"
      }
    },
    "required": [
      "type",
      "instance",
      "action"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "instance": {
        "type": "string"
      },
      "type": {
        "const": "focus",
        "type": "string"
      }
    },
    "required": [
      "type",
      "instance"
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
      "instance": {
        "type": "string"
      },
      "type": {
        "const": "peek",
        "type": "string"
      }
    },
    "required": [
      "type",
      "instance"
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
      "type": {
        "const": "dismiss_peek",
        "type": "string"
      }
    },
    "required": [
      "type"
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
      "host": {
        "type": "string"
      },
      "section": {
        "type": "string"
      },
      "type": {
        "const": "create_native",
        "type": "string"
      }
    },
    "required": [
      "type",
      "host",
      "section"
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
      "host": {
        "type": "string"
      },
      "section": {
        "type": "string"
      },
      "type": {
        "const": "rebind_native",
        "type": "string"
      }
    },
    "required": [
      "type",
      "host",
      "section"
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
      "host": {
        "type": "string"
      },
      "type": {
        "const": "release_native",
        "type": "string"
      }
    },
    "required": [
      "type",
      "host"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "action": {
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "instance": {
        "type": "string"
      },
      "type": {
        "const": "header_action",
        "type": "string"
      }
    },
    "required": [
      "type",
      "instance",
      "action"
    ],
    "type": "object"
  }
]
```

#### Value pair 17: ` /$defs/SectionLocation/oneOf `

**0.45.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "type": {
        "const": "dock",
        "type": "string"
      },
      "zone": {
        "$ref": "#/$defs/Zone"
      }
    },
    "required": [
      "type",
      "zone"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "origin": {
        "$ref": "#/$defs/Point"
      },
      "type": {
        "const": "floating",
        "type": "string"
      }
    },
    "required": [
      "type",
      "origin"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "host": {
        "type": "string"
      },
      "origin": {
        "$ref": "#/$defs/Point"
      },
      "return_to": {
        "$ref": "#/$defs/DockReturn"
      },
      "type": {
        "const": "window",
        "type": "string"
      }
    },
    "required": [
      "type",
      "host",
      "origin",
      "return_to"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "type": {
        "const": "dock",
        "type": "string"
      },
      "zone": {
        "$ref": "#/$defs/Zone"
      }
    },
    "required": [
      "type",
      "zone"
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
      "origin": {
        "$ref": "#/$defs/Point"
      },
      "type": {
        "const": "floating",
        "type": "string"
      }
    },
    "required": [
      "type",
      "origin"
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
      "host": {
        "type": "string"
      },
      "origin": {
        "$ref": "#/$defs/Point"
      },
      "return_to": {
        "$ref": "#/$defs/DockReturn"
      },
      "type": {
        "const": "window",
        "type": "string"
      }
    },
    "required": [
      "type",
      "host",
      "origin",
      "return_to"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
