{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "plugin.run — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-plugin.run.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/plugin.run.md)

[Current command](../commands/plugin.run.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/expected_design ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/DesignToken"}, {"type": "null"}], "default": null, "description": "Refuse an edit unless this is still the design state the caller computed against."} ` |
| ` /properties/form_guard ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FormGuard"}, {"type": "null"}], "default": null, "description": "Populated forms require explicit acknowledgement of this document revision."} ` |
| ` /properties/ui_event ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/UiEvent"}, {"type": "null"}], "default": null, "description": "Explicit panel action notification, separate from the entry's ordinary arguments."} ` |

#### Value pair 1: ` /$defs `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "DesignToken": {
    "additionalProperties": false,
    "description": "An open document session and its committed history state, kept outside authored document data.\nSaving preserves a token; committed edits, undo and redo each produce a fresh revision.\nOpening or importing a document creates a fresh identity, including reopening the same file.\nBoth strings are opaque and must only be compared for equality within their open session.",
    "properties": {
      "document_id": {
        "maxLength": 128,
        "minLength": 1,
        "type": "string"
      },
      "revision": {
        "maxLength": 128,
        "minLength": 1,
        "type": "string"
      }
    },
    "required": [
      "document_id",
      "revision"
    ],
    "type": "object"
  },
  "EventKind": {
    "enum": [
      "press",
      "select",
      "edit",
      "change",
      "enter",
      "exit"
    ],
    "type": "string"
  },
  "FormGuard": {
    "additionalProperties": false,
    "properties": {
      "document_id": {
        "type": "string"
      },
      "revision": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "document_id",
      "revision"
    ],
    "type": "object"
  },
  "UiEvent": {
    "additionalProperties": false,
    "properties": {
      "event": {
        "$ref": "#/$defs/EventKind"
      },
      "panel": {
        "type": "string"
      },
      "path": {
        "type": "string"
      },
      "row": {
        "description": "An opaque row id, separate from the slash path; it may itself contain slashes.",
        "type": [
          "string",
          "null"
        ]
      },
      "value": {
        "anyOf": [
          {
            "$ref": "#/$defs/UiValue"
          },
          {
            "type": "null"
          }
        ]
      }
    },
    "required": [
      "panel",
      "event",
      "path"
    ],
    "type": "object"
  },
  "UiValue": {
    "oneOf": [
      {
        "enum": [
          "none"
        ],
        "type": "string"
      },
      {
        "additionalProperties": false,
        "properties": {
          "flag": {
            "type": "boolean"
          }
        },
        "required": [
          "flag"
        ],
        "type": "object"
      },
      {
        "additionalProperties": false,
        "properties": {
          "integer": {
            "format": "int64",
            "type": "integer"
          }
        },
        "required": [
          "integer"
        ],
        "type": "object"
      },
      {
        "additionalProperties": false,
        "properties": {
          "number": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "number"
        ],
        "type": "object"
      },
      {
        "additionalProperties": false,
        "properties": {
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
          "geometry-ref": {
            "type": "string"
          }
        },
        "required": [
          "geometry-ref"
        ],
        "type": "object"
      }
    ]
  }
}
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/FormFieldError ` | See value pair 1 | See value pair 1 |
| ` /$defs/FormRequest ` | See value pair 2 | See value pair 2 |
| ` /$defs/FormValidation ` | See value pair 3 | See value pair 3 |
| ` /$defs/PluginView/oneOf ` | See value pair 4 | See value pair 4 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/form_validation ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FormValidation"}, {"type": "null"}]} ` |
| ` /properties/forms ` | **Not present** | ` {"items": {"$ref": "#/$defs/FormRequest"}, "type": "array"} ` |

#### Value pair 1: ` /$defs/FormFieldError `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "oneOf": [
    {
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "const": "invalid_value",
          "type": "string"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "kind",
        "reason"
      ],
      "type": "object"
    },
    {
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "const": "missing_pick",
          "type": "string"
        }
      },
      "required": [
        "kind"
      ],
      "type": "object"
    }
  ]
}
```

#### Value pair 2: ` /$defs/FormRequest `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "properties": {
    "entry": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "params": true,
    "plugin": {
      "type": "string"
    }
  },
  "required": [
    "plugin",
    "entry",
    "params"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/FormValidation `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "properties": {
    "changed": {
      "type": "boolean"
    },
    "errors": {
      "additionalProperties": {
        "$ref": "#/$defs/FormFieldError"
      },
      "type": "object"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "revision": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "revision",
    "changed",
    "errors"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/PluginView/oneOf `

**0.45.0**

```json
[
  {
    "description": "`view.fit`: frame the model, keeping the view direction.",
    "properties": {
      "kind": {
        "const": "fit",
        "type": "string"
      }
    },
    "required": [
      "kind"
    ],
    "type": "object"
  },
  {
    "description": "`view.home`: frame the model from the home direction.",
    "properties": {
      "kind": {
        "const": "home",
        "type": "string"
      }
    },
    "required": [
      "kind"
    ],
    "type": "object"
  },
  {
    "description": "A command stored this camera on its session (`view.apply` and the others that do).\n`null` when the command cleared it.",
    "properties": {
      "camera": true,
      "kind": {
        "const": "camera",
        "type": "string"
      }
    },
    "required": [
      "kind",
      "camera"
    ],
    "type": "object"
  },
  {
    "description": "`view.navigate`: the window applies this reply the way the navigator does.\nThe command does not store a camera on the session.",
    "properties": {
      "kind": {
        "const": "navigate",
        "type": "string"
      },
      "reply": true
    },
    "required": [
      "kind",
      "reply"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "`view.fit`: frame the model, keeping the view direction.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "const": "fit",
        "type": "string"
      }
    },
    "required": [
      "kind"
    ],
    "type": "object"
  },
  {
    "description": "`view.home`: frame the model from the home direction.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "const": "home",
        "type": "string"
      }
    },
    "required": [
      "kind"
    ],
    "type": "object"
  },
  {
    "description": "A command stored this camera on its session (`view.apply` and the others that do).\n`null` when the command cleared it.",
    "properties": {
      "camera": true,
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "const": "camera",
        "type": "string"
      }
    },
    "required": [
      "kind",
      "camera"
    ],
    "type": "object"
  },
  {
    "description": "`view.navigate`: the window applies this reply the way the navigator does.\nThe command does not store a camera on the session.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "const": "navigate",
        "type": "string"
      },
      "reply": true
    },
    "required": [
      "kind",
      "reply"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
