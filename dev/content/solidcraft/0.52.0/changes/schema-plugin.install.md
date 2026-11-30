{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "plugin.install — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-plugin.install.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/plugin.install.md)

[Current command](../commands/plugin.install.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /description ` | `` "Install a plugin from a `.zip`: `plugin.json` and its component at the top or in one folder." `` | `` "Install a plugin from a local `.zip` or a release package of a GitHub repository." `` |
| ` /properties/path/default ` | **Not present** | ` null ` |
| ` /properties/path/type ` | ` "string" ` | ` ["string", "null"] ` |
| ` /properties/repository ` | **Not present** | ` {"default": null, "description": "Preserve the reviewed GitHub owner/repo when installing an update from a local archive.", "type": ["string", "null"]} ` |
| ` /properties/url ` | **Not present** | `` {"default": null, "description": "`owner/repo[@ref]`, or an HTTPS repository or release URL on github.com. Exactly one of path and url is required.", "type": ["string", "null"]} `` |
| ` /required ` | ` ["path"] ` | **Not present** |

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/DesignKind ` | **Not present** | ` {"enum": ["part", "assembly", "sketch", "drawing"], "type": "string"} ` |
| ` /$defs/Entry/properties/model_group ` | **Not present** | ` {"description": "Whether this entry appears in the Model tab's default Plugins group. None follows slot placement.", "type": ["boolean", "null"]} ` |
| ` /$defs/Entry/properties/output ` | **Not present** | ` {"$ref": "#/$defs/ExportOutput", "description": "Export slots returning multiple files return a zip archive of relative paths."} ` |
| ` /$defs/Entry/required ` | ` ["name", "kind", "extensions", "effect", "input_schema", "dialog_hook", "slots", "job"] ` | ` ["name", "kind", "extensions", "output", "effect", "input_schema", "dialog_hook", "slots", "job"] ` |
| ` /$defs/ExportOutput ` | **Not present** | `` {"description": "What an export slot returns through `export-file`: one file, or a zip of relative paths.", "enum": ["file", "files"], "type": "string"} `` |
| ` /$defs/HostLimits/properties/max_deadline_ms ` | **Not present** | ` {"default": 30000, "format": "uint64", "minimum": 0, "type": "integer"} ` |
| ` /$defs/HostLimits/properties/max_host_calls ` | **Not present** | ` {"default": 256, "format": "uint64", "minimum": 0, "type": "integer"} ` |
| ` /$defs/HostLimits/required ` | ` ["max_fuel", "max_memory_mib"] ` | ` ["max_fuel", "max_memory_mib", "max_host_calls", "max_deadline_ms"] ` |
| ` /$defs/Limits/properties/host_calls ` | **Not present** | ` {"default": 256, "format": "uint64", "minimum": 0, "type": "integer"} ` |
| ` /$defs/Limits/required ` | ` ["fuel", "memory_mib", "deadline_ms"] ` | ` ["fuel", "memory_mib", "deadline_ms", "host_calls"] ` |
| ` /$defs/RibbonGroup ` | See value pair 11 | See value pair 11 |
| ` /$defs/RibbonTab ` | See value pair 12 | See value pair 12 |
| ` /$defs/UiSlot/oneOf ` | See value pair 13 | See value pair 13 |
| ` /$defs/WorkspaceSpec ` | See value pair 14 | See value pair 14 |
| ` /properties/limits/description ` | See value pair 15 | See value pair 15 |
| ` /properties/repository ` | **Not present** | ` {"description": "Repository recorded for updates when installed from a URL.", "type": ["string", "null"]} ` |
| ` /properties/source ` | **Not present** | `` {"description": "Where a URL install came from, as `github.com/owner/repo`.", "type": ["string", "null"]} `` |
| ` /properties/workspaces ` | **Not present** | `` {"description": "Workspaces declared by the plugin, shown during permission review. They are inert data;\nany enter or exit hook is a read-only entry listed in `entry_points`.", "items": {"$ref": "#/$defs/WorkspaceSpec"}, "type": "array"} `` |

#### Value pair 11: ` /$defs/RibbonGroup `

**0.50.0**

Not present.

**0.52.0**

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

#### Value pair 12: ` /$defs/RibbonTab `

**0.50.0**

Not present.

**0.52.0**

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

#### Value pair 13: ` /$defs/UiSlot/oneOf `

**0.50.0**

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

**0.52.0**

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
      "label": {
        "type": [
          "string",
          "null"
        ]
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
      "label": {
        "type": [
          "string",
          "null"
        ]
      },
      "model_group": {
        "type": [
          "boolean",
          "null"
        ]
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

#### Value pair 14: ` /$defs/WorkspaceSpec `

**0.50.0**

Not present.

**0.52.0**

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
      "default": [],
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
      "default": null,
      "type": [
        "string",
        "null"
      ]
    },
    "on_exit": {
      "default": null,
      "type": [
        "string",
        "null"
      ]
    },
    "panels": {
      "default": [],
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
      "default": [],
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

#### Value pair 15: ` /properties/limits/description `

**0.50.0**

```json
"The fuel, memory and time it asks for. Fuel and memory above `host_limits` can be approved\nat install (`approve.fuel`, up to `MAX_APPROVED_FUEL`, and `approve.memory_mib`)."
```

**0.52.0**

```json
"The fuel, memory, host-call count and guest time it asks for. Fuel and memory above\n`host_limits` can be approved at install (`approve.fuel`, up to `MAX_APPROVED_FUEL`, and\n`approve.memory_mib`); host calls and guest time must fit the user's ceilings in\n`host_limits` (importers keep their existing 600000 ms time ceiling)."
```

Native metadata comparison only; runtime compatibility is not verified.
