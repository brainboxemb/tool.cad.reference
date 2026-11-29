{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "plugin.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-plugin.check.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/plugin.check.md)

[Current command](../commands/plugin.check.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/CheckProblem/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Entry/properties/dialog_hook ` | **Not present** | ` {"description": "Opt in to the read-only dialog-provider export (dialog@0.1).", "type": "boolean"} ` |
| ` /$defs/Entry/properties/extensions/description ` | ` "The file extensions an importer claims: lowercase, without the dot. Empty for a command." ` | ` "The file extensions an import or export slot claims: lowercase, without the dot. Empty for\na command." ` |
| ` /$defs/Entry/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Entry/properties/input_schema ` | ` true ` | ` {"description": "The entry's options, as an object schema. A format slot's options are drawn as a form\nbefore the import or export."} ` |
| ` /$defs/Entry/properties/job ` | **Not present** | `` {"description": "A long job: it runs for up to [`JOB_DEADLINE_SECONDS`] instead of the runtime's `deadline_ms`,\nand shows its progress in the app's operations.", "type": "boolean"} `` |
| ` /$defs/Entry/properties/label ` | **Not present** | ` {"description": "A format slot's name in the app's Open and Export lists (\"Sample mesh\"). Empty: the\nplugin's name.", "type": "string"} ` |
| ` /$defs/Entry/properties/needs_plugin_data ` | **Not present** | ` {"description": "Export slots only: the export also reads the design's own data of this plugin (RFC 0015\n§5). Accepted now; the data is passed once per-design plugin data lands.", "type": "boolean"} ` |
| ` /$defs/Entry/required ` | ` ["name", "kind", "extensions", "effect", "input_schema", "slots"] ` | ` ["name", "kind", "extensions", "effect", "input_schema", "dialog_hook", "slots", "job"] ` |
| ` /$defs/EntryKind/description ` | See value pair 10 | See value pair 10 |
| ` /$defs/EntryKind/enum ` | ` ["command", "importer"] ` | ` ["command", "importer", "exporter"] ` |
| ` /$defs/UiSlot/oneOf ` | See value pair 12 | See value pair 12 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 10: ` /$defs/EntryKind/description `

**0.45.0**

```json
"What an entry is: a command the plugin runs on the open design, or an importer that turns a\nfile of a claimed extension into a new design."
```

**0.48.1**

```json
"What an entry is: a command the plugin runs on the open design, or a file-format slot (RFC\n0015 §4): an importer turns a file of a claimed extension into a new design, and an exporter\nwrites the open design as a file of a claimed extension."
```

#### Value pair 12: ` /$defs/UiSlot/oneOf `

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

Native metadata comparison only; runtime compatibility is not verified.
