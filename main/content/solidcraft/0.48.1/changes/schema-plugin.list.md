{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "plugin.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-plugin.list.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/plugin.list.md)

[Current command](../commands/plugin.list.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/ButtonSpec ` | See value pair 1 | See value pair 1 |
| ` /$defs/ChartKind ` | **Not present** | ` {"enum": ["line", "bar", "scatter"], "type": "string"} ` |
| ` /$defs/ChartSeries ` | See value pair 3 | See value pair 3 |
| ` /$defs/ChartSpec ` | See value pair 4 | See value pair 4 |
| ` /$defs/ColorRole ` | **Not present** | ` {"enum": ["accent", "ok", "warn", "danger", "dim", "series-1", "series-2", "series-3", "series-4", "series-5", "series-6", "series-7", "series-8"], "type": "string"} ` |
| ` /$defs/Column ` | See value pair 6 | See value pair 6 |
| ` /$defs/Declarations ` | See value pair 7 | See value pair 7 |
| ` /$defs/DesignKind ` | **Not present** | ` {"enum": ["part", "assembly", "sketch", "drawing"], "type": "string"} ` |
| ` /$defs/DockZone ` | **Not present** | ` {"enum": ["left", "right", "bottom"], "type": "string"} ` |
| ` /$defs/Entry/properties/dialog_hook ` | **Not present** | ` {"description": "Opt in to the read-only dialog-provider export (dialog@0.1).", "type": "boolean"} ` |
| ` /$defs/Entry/properties/extensions/description ` | ` "The file extensions an importer claims: lowercase, without the dot. Empty for a command." ` | ` "The file extensions an import or export slot claims: lowercase, without the dot. Empty for\na command." ` |
| ` /$defs/Entry/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Entry/properties/input_schema ` | ` true ` | ` {"description": "The entry's options, as an object schema. A format slot's options are drawn as a form\nbefore the import or export."} ` |
| ` /$defs/Entry/properties/job ` | **Not present** | `` {"description": "A long job: it runs for up to [`JOB_DEADLINE_SECONDS`] instead of the runtime's `deadline_ms`,\nand shows its progress in the app's operations.", "type": "boolean"} `` |
| ` /$defs/Entry/properties/label ` | **Not present** | ` {"description": "A format slot's name in the app's Open and Export lists (\"Sample mesh\"). Empty: the\nplugin's name.", "type": "string"} ` |
| ` /$defs/Entry/properties/needs_plugin_data ` | **Not present** | ` {"description": "Export slots only: the export also reads the design's own data of this plugin (RFC 0015\n§5). Accepted now; the data is passed once per-design plugin data lands.", "type": "boolean"} ` |
| ` /$defs/Entry/required ` | ` ["name", "kind", "extensions", "effect", "input_schema", "slots"] ` | ` ["name", "kind", "extensions", "effect", "input_schema", "dialog_hook", "slots", "job"] ` |
| ` /$defs/EntryKind/description ` | See value pair 18 | See value pair 18 |
| ` /$defs/EntryKind/enum ` | ` ["command", "importer"] ` | ` ["command", "importer", "exporter"] ` |
| ` /$defs/Field ` | See value pair 20 | See value pair 20 |
| ` /$defs/FieldKind ` | **Not present** | ` {"enum": ["number", "length", "angle", "text", "toggle", "choice", "selection"], "type": "string"} ` |
| ` /$defs/FilePermission/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/FormSpec ` | See value pair 23 | See value pair 23 |
| ` /$defs/ImporterInfo/description ` | ` "An installed importer entry." ` | ` "An installed import or export slot." ` |
| ` /$defs/ImporterInfo/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ImporterInfo/properties/label ` | **Not present** | ` {"description": "The slot's own label, when it has one.", "type": "string"} ` |
| ` /$defs/Layout ` | See value pair 27 | See value pair 27 |
| ` /$defs/Limits/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ListSpec ` | See value pair 29 | See value pair 29 |
| ` /$defs/ListedPlugin/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Listener ` | See value pair 31 | See value pair 31 |
| ` /$defs/Manifest/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Node ` | **Not present** | ` {"additionalProperties": false, "properties": {"finished_sketch": {"description": "Name of the sketch finished before this edit started.", "type": "string"}, "widget": {"$ref": "#/$defs/Widget"}}, "required": ["widget"], "type": "object"} ` |
| ` /$defs/PanelSpec ` | See value pair 34 | See value pair 34 |
| ` /$defs/Permissions/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/RibbonGroup ` | See value pair 36 | See value pair 36 |
| ` /$defs/RibbonTab ` | See value pair 37 | See value pair 37 |
| ` /$defs/RuntimeManifest/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/RuntimeManifest/properties/listeners ` | **Not present** | `` {"description": "Opt-in notifications, under capability `design@0.1`. Missing for existing packages.", "items": {"$ref": "#/$defs/Listener"}, "type": "array"} `` |
| ` /$defs/RuntimeManifest/properties/ui ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Declarations"}, {"type": "null"}], "description": "Static panel declarations listed before the plugin is enabled."} ` |
| ` /$defs/SelectionMode ` | **Not present** | ` {"enum": ["none", "single", "multi"], "type": "string"} ` |
| ` /$defs/SplitSpec ` | See value pair 42 | See value pair 42 |
| ` /$defs/Tab ` | See value pair 43 | See value pair 43 |
| ` /$defs/TableSpec ` | See value pair 44 | See value pair 44 |
| ` /$defs/TreeSpec ` | See value pair 45 | See value pair 45 |
| ` /$defs/UiSlot/oneOf ` | See value pair 46 | See value pair 46 |
| ` /$defs/Widget ` | See value pair 47 | See value pair 47 |
| ` /$defs/WorkspaceSpec ` | See value pair 48 | See value pair 48 |
| ` /properties/exporters ` | **Not present** | `` {"description": "The installed, enabled exporters: the files `file.export` writes with them.", "items": {"$ref": "#/$defs/ImporterInfo"}, "type": "array"} `` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 1: ` /$defs/ButtonSpec `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "properties": {
    "entry": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "icon": {
      "type": [
        "string",
        "null"
      ]
    },
    "label": {
      "type": "string"
    }
  },
  "required": [
    "label",
    "icon",
    "entry"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/ChartSeries `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "label": {
      "type": "string"
    },
    "role": {
      "$ref": "#/$defs/ColorRole"
    },
    "x": {
      "type": "string"
    },
    "y": {
      "type": "string"
    }
  },
  "required": [
    "label",
    "role",
    "x",
    "y"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/ChartSpec `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kind": {
      "$ref": "#/$defs/ChartKind"
    },
    "series": {
      "items": {
        "$ref": "#/$defs/ChartSeries"
      },
      "type": "array"
    }
  },
  "required": [
    "kind",
    "series"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /$defs/Column `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "key": {
      "type": "string"
    },
    "label": {
      "type": "string"
    },
    "unit": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "key",
    "label",
    "unit"
  ],
  "type": "object"
}
```

#### Value pair 7: ` /$defs/Declarations `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "panels": {
      "items": {
        "$ref": "#/$defs/PanelSpec"
      },
      "type": "array"
    },
    "ui_version": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "workspaces": {
      "default": [],
      "items": {
        "$ref": "#/$defs/WorkspaceSpec"
      },
      "type": "array"
    }
  },
  "required": [
    "ui_version",
    "panels",
    "workspaces"
  ],
  "type": "object"
}
```

#### Value pair 18: ` /$defs/EntryKind/description `

**0.45.0**

```json
"What an entry is: a command the plugin runs on the open design, or an importer that turns a\nfile of a claimed extension into a new design."
```

**0.48.1**

```json
"What an entry is: a command the plugin runs on the open design, or a file-format slot (RFC\n0015 §4): an importer turns a file of a claimed extension into a new design, and an exporter\nwrites the open design as a file of a claimed extension."
```

#### Value pair 20: ` /$defs/Field `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "properties": {
    "choices": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "key": {
      "type": "string"
    },
    "kind": {
      "$ref": "#/$defs/FieldKind"
    },
    "label": {
      "type": "string"
    },
    "on_change": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "key",
    "label",
    "kind",
    "choices",
    "on_change"
  ],
  "type": "object"
}
```

#### Value pair 23: ` /$defs/FormSpec `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "properties": {
    "bind": {
      "type": "string"
    },
    "fields": {
      "items": {
        "$ref": "#/$defs/Field"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "bind",
    "fields"
  ],
  "type": "object"
}
```

#### Value pair 27: ` /$defs/Layout `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "nodes": {
      "items": {
        "$ref": "#/$defs/Node"
      },
      "type": "array"
    },
    "root": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "root",
    "nodes"
  ],
  "type": "object"
}
```

#### Value pair 29: ` /$defs/ListSpec `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "properties": {
    "bind": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "on_select": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "bind",
    "on_select"
  ],
  "type": "object"
}
```

#### Value pair 31: ` /$defs/Listener `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "description": "A read-only entry called after a coalesced design or linked-file invalidation. Listeners refresh\ntheir own caches or panel data; they do not edit, write files or start background work.",
  "properties": {
    "entry": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "on": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "entry",
    "on"
  ],
  "type": "object"
}
```

#### Value pair 34: ` /$defs/PanelSpec `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "type": "string"
    },
    "layout": {
      "$ref": "#/$defs/Layout"
    },
    "title": {
      "type": "string"
    },
    "zones": {
      "items": {
        "$ref": "#/$defs/DockZone"
      },
      "type": "array"
    }
  },
  "required": [
    "id",
    "title",
    "zones",
    "layout"
  ],
  "type": "object"
}
```

#### Value pair 36: ` /$defs/RibbonGroup `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "properties": {
    "entries": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "type": "string"
    }
  },
  "required": [
    "name",
    "entries"
  ],
  "type": "object"
}
```

#### Value pair 37: ` /$defs/RibbonTab `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "groups": {
      "items": {
        "$ref": "#/$defs/RibbonGroup"
      },
      "type": "array"
    },
    "name": {
      "type": "string"
    }
  },
  "required": [
    "name",
    "groups"
  ],
  "type": "object"
}
```

#### Value pair 42: ` /$defs/SplitSpec `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "first": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "second": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "vertical": {
      "type": "boolean"
    }
  },
  "required": [
    "vertical",
    "first",
    "second"
  ],
  "type": "object"
}
```

#### Value pair 43: ` /$defs/Tab `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "properties": {
    "child": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "label": {
      "type": "string"
    }
  },
  "required": [
    "label",
    "child"
  ],
  "type": "object"
}
```

#### Value pair 44: ` /$defs/TableSpec `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "properties": {
    "bind": {
      "type": "string"
    },
    "columns": {
      "items": {
        "$ref": "#/$defs/Column"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "on_edit": {
      "type": [
        "string",
        "null"
      ]
    },
    "on_select": {
      "type": [
        "string",
        "null"
      ]
    },
    "row_id": {
      "type": "string"
    },
    "select": {
      "$ref": "#/$defs/SelectionMode"
    }
  },
  "required": [
    "bind",
    "row_id",
    "columns",
    "select",
    "on_select",
    "on_edit"
  ],
  "type": "object"
}
```

#### Value pair 45: ` /$defs/TreeSpec `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "properties": {
    "bind": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "on_select": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "bind",
    "on_select"
  ],
  "type": "object"
}
```

#### Value pair 46: ` /$defs/UiSlot/oneOf `

**0.45.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "kind": {
        "const": "menu",
        "type": "string"
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "kind",
      "name"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "kind": {
        "const": "ribbon",
        "type": "string"
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "kind",
      "name"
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
      "kind": {
        "const": "menu",
        "type": "string"
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "kind",
      "name"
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
      "kind": {
        "const": "ribbon",
        "type": "string"
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "kind",
      "name"
    ],
    "type": "object"
  }
]
```

#### Value pair 47: ` /$defs/Widget `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "oneOf": [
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
}
```

#### Value pair 48: ` /$defs/WorkspaceSpec `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "properties": {
    "applies_to": {
      "items": {
        "$ref": "#/$defs/DesignKind"
      },
      "type": "array"
    },
    "builtin_panels": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "icon": {
      "type": "string"
    },
    "id": {
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "on_enter": {
      "type": [
        "string",
        "null"
      ]
    },
    "on_exit": {
      "type": [
        "string",
        "null"
      ]
    },
    "panels": {
      "items": {
        "maxItems": 2,
        "minItems": 2,
        "prefixItems": [
          {
            "$ref": "#/$defs/DockZone"
          },
          {
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        ],
        "type": "array"
      },
      "type": "array"
    },
    "ribbon": {
      "items": {
        "$ref": "#/$defs/RibbonTab"
      },
      "type": "array"
    }
  },
  "required": [
    "id",
    "name",
    "icon",
    "applies_to",
    "ribbon",
    "panels",
    "builtin_panels",
    "on_enter",
    "on_exit"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
