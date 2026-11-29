{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "plugin.install — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-plugin.install.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/plugin.install.md)

[Current command](../commands/plugin.install.md)

## Input: modified

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/approval ` | **Not present** | ` {"default": null, "description": "Exact manifest-and-component hash from a reviewed dry run; a mismatch refuses installation.", "type": ["string", "null"]} ` |
| ` /properties/approve ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/InstallApproval"}, {"type": "null"}], "description": "Permissions approved by the host user. Omission grants nothing, even on replacement."} ` |
| ` /properties/archive ` | **Not present** | `` {"default": null, "description": "Exact `.zip` hash (`archive`) from a reviewed dry run; any changed file in the archive refuses installation.", "type": ["string", "null"]} `` |

#### Value pair 1: ` /$defs `

**0.42.0**

Not present.

**0.43.0**

```json
{
  "ApprovedFolder": {
    "additionalProperties": false,
    "properties": {
      "name": {
        "type": "string"
      },
      "path": {
        "description": "An existing absolute folder selected by the host user.",
        "type": "string"
      },
      "read": {
        "type": "boolean"
      },
      "write": {
        "type": "boolean"
      }
    },
    "required": [
      "name",
      "path",
      "read",
      "write"
    ],
    "type": "object"
  },
  "InstallApproval": {
    "additionalProperties": false,
    "description": "A subset of the manifest's requested permissions; no unrequested access is accepted.",
    "properties": {
      "command_groups": {
        "default": [],
        "items": {
          "type": "string"
        },
        "type": "array",
        "uniqueItems": true
      },
      "folders": {
        "items": {
          "$ref": "#/$defs/ApprovedFolder"
        },
        "type": "array"
      },
      "memory_mib": {
        "default": null,
        "description": "Memory in MiB to allow above the app's ceiling for plugins: exactly the manifest's\n`runtime.limits.memory_mib`. Omitted: the plugin runs under the app's ceiling.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "type": "object"
  }
}
```

## Output: modified

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` /$defs/Effect ` | **Not present** | ` {"enum": ["read", "edit"], "type": "string"} ` |
| ` /$defs/Entry ` | See value pair 2 | See value pair 2 |
| ` /$defs/HostLimits ` | See value pair 3 | See value pair 3 |
| ` /$defs/Limits ` | See value pair 4 | See value pair 4 |
| ` /$defs/UiSlot ` | See value pair 5 | See value pair 5 |
| ` /properties/approval ` | **Not present** | `` {"description": "SHA-256 of the exact manifest and component. Send it as `approval` after reviewing this reply.", "type": "string"} `` |
| ` /properties/archive ` | **Not present** | `` {"description": "SHA-256 of the whole `.zip`. Send it as `archive` after reviewing this reply.", "type": "string"} `` |
| ` /properties/entry_points ` | **Not present** | ` {"description": "Entry declarations, including where the host will show them.", "items": {"$ref": "#/$defs/Entry"}, "type": "array"} ` |
| ` /properties/host_limits ` | **Not present** | ` {"$ref": "#/$defs/HostLimits", "description": "The app's ceilings for plugins, before any approval."} ` |
| ` /properties/limits ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/Limits"}, {"type": "null"}], "description": "The fuel, memory and time it asks for. Memory above `host_limits` is approved at install\n(`approve.memory_mib`); fuel is not, and must fit `host_limits`."} `` |
| ` /required ` | ` ["id", "name", "version", "description", "capabilities", "permissions", "commands", "entries", "installed", "folder"] ` | ` ["approval", "archive", "id", "name", "version", "description", "capabilities", "permissions", "host_limits", "commands", "entries", "entry_points", "installed", "folder"] ` |

#### Value pair 2: ` /$defs/Entry `

**0.42.0**

Not present.

**0.43.0**

```json
{
  "properties": {
    "effect": {
      "$ref": "#/$defs/Effect"
    },
    "input_schema": true,
    "name": {
      "type": "string"
    },
    "slots": {
      "items": {
        "$ref": "#/$defs/UiSlot"
      },
      "type": "array"
    }
  },
  "required": [
    "name",
    "effect",
    "input_schema",
    "slots"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/HostLimits `

**0.42.0**

Not present.

**0.43.0**

```json
{
  "additionalProperties": false,
  "description": "User-owned ceilings, separate from the package's exact content-approved request.",
  "properties": {
    "max_fuel": {
      "default": 100000000000,
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "max_memory_mib": {
      "default": 128,
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "max_fuel",
    "max_memory_mib"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/Limits `

**0.42.0**

Not present.

**0.43.0**

```json
{
  "additionalProperties": false,
  "properties": {
    "deadline_ms": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "fuel": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "memory_mib": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "fuel",
    "memory_mib",
    "deadline_ms"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /$defs/UiSlot `

**0.42.0**

Not present.

**0.43.0**

```json
{
  "description": "Apps decide which named slots exist. Plugins only declare placement preferences.",
  "oneOf": [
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
