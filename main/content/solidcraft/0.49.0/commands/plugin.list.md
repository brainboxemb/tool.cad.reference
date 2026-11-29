{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.49.0",
  "title": "plugin.list",
  "type": "reference",
  "url": "/solidcraft/0.49.0/commands/plugin.list.html"
}

List Plugins

[Registry JSON](../../../../solidcraft/0.49.0/commands/plugin.list.json)

[Exact engine.describe JSON](../../../../solidcraft/0.49.0/describe/plugin.list.json)

## Input JSON Schema


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "title": "ListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` plugins ` | ` array<ListedPlugin> ` | Yes |  |
| ` exporters ` | ` array<ImporterInfo> ` | No | The installed, enabled exporters: the files \`file.export\` writes with them. |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |
| ` importers ` | ` array<ImporterInfo> ` | No | The installed, enabled importers: the files \`doc.open\` and \`file.import\` open with them. |
| ` param_warnings ` | ` array<string> ` | No |  |


### Structure: ` exporters `

- ` Array item ` — ` ImporterInfo `

### Structure: ` importers `

- ` Array item ` — ` ImporterInfo `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` plugins `

- ` Array item ` — ` ListedPlugin `

### Referenced types

#### ` ButtonSpec `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` entry ` | ` string ` | Yes |  |
| ` icon ` | ` string \| null ` | Yes |  |
| ` label ` | ` string ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` ChartKind `

` string `

enum: ` ["line", "bar", "scatter"] `


#### ` ChartSeries `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` label ` | ` string ` | Yes |  |
| ` role ` | ` ColorRole ` | Yes |  |
| ` x ` | ` string ` | Yes |  |
| ` y ` | ` string ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` ChartSpec `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` kind ` | ` ChartKind ` | Yes |  |
| ` series ` | ` array<ChartSeries> ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` ColorRole `

` string `

enum: ` ["accent", "ok", "warn", "danger", "dim", "series-1", "series-2", "series-3", "series-4", "series-5", "series-6", "series-7", "series-8"] `


#### ` Column `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` key ` | ` string ` | Yes |  |
| ` label ` | ` string ` | Yes |  |
| ` unit ` | ` string \| null ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` Declarations `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` panels ` | ` array<PanelSpec> ` | Yes |  |
| ` ui_version ` | ` integer ` | Yes | minimum: ` 0 `; format: ` "uint32" ` |
| ` workspaces ` | ` array<WorkspaceSpec> ` | Yes | default: ` [] ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` DesignKind `

` string `

enum: ` ["part", "assembly", "sketch", "drawing"] `


#### ` DockZone `

` string `

enum: ` ["left", "right", "bottom"] `


#### ` Effect `

` "read" \| "edit" \| "open" `



- ` oneOf 1 ` — ` "read" `: Reads the open design and changes nothing.
- ` oneOf 2 ` — ` "edit" `: Changes the open design.
- ` oneOf 3 ` — ` "open" `: Opens a file as a new design and leaves the open one as it is: every importer's effect.

#### ` Entry `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` dialog_hook ` | ` boolean ` | Yes | Opt in to the read-only dialog-provider export (dialog@0.1). |
| ` effect ` | ` Effect ` | Yes |  |
| ` extensions ` | ` array<string> ` | Yes | The file extensions an import or export slot claims: lowercase, without the dot. Empty for a command. |
| ` input_schema ` | ` not specified ` | Yes | The entry's options, as an object schema. A format slot's options are drawn as a form before the import or export. |
| ` job ` | ` boolean ` | Yes | A long job: it runs for up to \[\`JOB\_DEADLINE\_SECONDS\`\] instead of the runtime's \`deadline\_ms\`, and shows its progress in the app's operations. |
| ` kind ` | ` EntryKind ` | Yes |  |
| ` name ` | ` string ` | Yes |  |
| ` slots ` | ` array<UiSlot> ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |
| ` label ` | ` string ` | No | A format slot's name in the app's Open and Export lists ("Sample mesh"). Empty: the plugin's name. |
| ` needs_plugin_data ` | ` boolean ` | No | Export slots only: the export also reads the design's own data of this plugin (RFC 0015 §5). Accepted now; the data is passed once per-design plugin data lands. |


#### ` EntryKind `

` string `

What an entry is: a command the plugin runs on the open design, or a file-format slot (RFC 0015 §4): an importer turns a file of a claimed extension into a new design, and an exporter writes the open design as a file of a claimed extension.; enum: ` ["command", "importer", "exporter"] `


#### ` Field `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` choices ` | ` array<string> ` | Yes |  |
| ` key ` | ` string ` | Yes |  |
| ` kind ` | ` FieldKind ` | Yes |  |
| ` label ` | ` string ` | Yes |  |
| ` on_change ` | ` string \| null ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` FieldKind `

` string `

enum: ` ["number", "length", "angle", "text", "toggle", "choice", "selection"] `


#### ` FilePermission `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |
| ` read ` | ` boolean ` | Yes | default: ` false ` |
| ` write ` | ` boolean ` | Yes | default: ` false ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` FormSpec `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` bind ` | ` string ` | Yes |  |
| ` fields ` | ` array<Field> ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` ImporterInfo `

` object `

An installed import or export slot.

| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` extensions ` | ` array<string> ` | Yes | The file extensions it claims, lowercase, without the dot. |
| ` id ` | ` string ` | Yes | \`plugin\_id.entry\`: what \`format\` names. |
| ` input_schema ` | ` not specified ` | Yes | Its options, as a JSON schema. |
| ` name ` | ` string ` | Yes | The plugin's name. |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |
| ` label ` | ` string ` | No | The slot's own label, when it has one. |


#### ` Layout `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` nodes ` | ` array<Node> ` | Yes |  |
| ` root ` | ` integer ` | Yes | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` Limits `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` deadline_ms ` | ` integer ` | Yes | minimum: ` 0 `; format: ` "uint64" ` |
| ` fuel ` | ` integer ` | Yes | minimum: ` 0 `; format: ` "uint64" ` |
| ` memory_mib ` | ` integer ` | Yes | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |
| ` stack_kib ` | ` integer \| null ` | No | The guest stack in KiB, when the default is too small (a real decoder needed about 16 MiB).; minimum: ` 0 `; format: ` "uint32" ` |


#### ` ListSpec `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` bind ` | ` string ` | Yes |  |
| ` on_select ` | ` string \| null ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` ListedPlugin `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` commands ` | ` array<string> ` | Yes |  |
| ` disabled ` | ` boolean ` | Yes |  |
| ` manifest ` | ` Manifest ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` Listener `

` object `

A read-only entry called after a coalesced design or linked-file invalidation. Listeners refresh their own caches or panel data; they do not edit, write files or start background work.

| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` entry ` | ` string ` | Yes |  |
| ` on ` | ` array<string> ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` Manifest `

` object `

Metadata is inert; executing its runtime still requires the app's explicit approval.

| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` capabilities ` | ` array<string> ` | Yes | The host capabilities the plugin needs, as \`name@major.minor\` (\`commands@0.1\`). A runtime needs \`commands\`. The host refuses a capability it does not serve, before any code runs.; default: ` [] ` |
| ` description ` | ` string ` | Yes | default: ` "" ` |
| ` id ` | ` string ` | Yes |  |
| ` name ` | ` string ` | Yes |  |
| ` version ` | ` string ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |
| ` runtime ` | ` RuntimeManifest \| null ` | No |  |
| ` shaders ` | ` array<Shader> ` | No | View backgrounds (\`shaders@0.1\`); a plugin may ship shaders and no runtime. |


#### ` Node `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` widget ` | ` Widget ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` PanelSpec `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` id ` | ` string ` | Yes |  |
| ` layout ` | ` Layout ` | Yes |  |
| ` title ` | ` string ` | Yes |  |
| ` zones ` | ` array<DockZone> ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` Permissions `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` clock ` | ` boolean ` | Yes | default: ` false ` |
| ` command_groups ` | ` array<string> ` | Yes | Sensitive command groups the plugin asks for, such as \`file\` or \`doc\`. Each is refused unless the app grants it too; which groups exist is the app's.; default: ` [] ` |
| ` files ` | ` array<FilePermission> ` | Yes | default: ` [] ` |
| ` input_folder ` | ` boolean ` | Yes | An importer may read the other files in the folder of the file it imports (an assembly's parts), through \`source\`. Nothing outside that folder, and only during that one import.; default: ` false ` |
| ` net ` | ` boolean ` | Yes | Reserved: refused in this API regardless of app grants.; default: ` false ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` RibbonGroup `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` entries ` | ` array<string> ` | Yes |  |
| ` name ` | ` string ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` RibbonTab `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` groups ` | ` array<RibbonGroup> ` | Yes |  |
| ` name ` | ` string ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` RuntimeManifest `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` commands ` | ` array<string> ` | Yes | Exact app command ids, intersected with the app catalog by the runtime. |
| ` entries ` | ` array<Entry> ` | Yes |  |
| ` limits ` | ` Limits ` | Yes | default: ` {"deadline_ms": 5000, "fuel": 10000000, "memory_mib": 64} ` |
| ` module ` | ` string ` | Yes | A single file name within the package, never a directory or absolute path. |
| ` permissions ` | ` Permissions ` | Yes | default: ` {"clock": false, "command_groups": [], "files": [], "input_folder": false, "net": false} ` |
| ` data_format ` | ` integer \| null ` | No | The format number of the data the plugin keeps in a design (capability \`storage@0.1\`), 1 or more. The app stamps it on what the plugin saves; data saved with a higher number (by a newer version of the plugin) is read-only to this version, and a lower one tells the plugin to migrate it.; minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |
| ` listeners ` | ` array<Listener> ` | No | Opt-in notifications, under capability \`design@0.1\`. Missing for existing packages. |
| ` ui ` | ` Declarations \| null ` | No | Static panel declarations listed before the plugin is enabled. |


#### ` SelectionMode `

` string `

enum: ` ["none", "single", "multi"] `


#### ` Shader `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` animated ` | ` boolean ` | Yes | Redrawn by itself, about 30 times a second, while it is shown. Off: drawn only when the view changes, and \`sc.time\` stays at 0.; default: ` false ` |
| ` id ` | ` string ` | Yes | Unique within the plugin; the app names it \`\<plugin-id\>/\<id\>\`. |
| ` kind ` | ` ShaderKind ` | Yes |  |
| ` name ` | ` string ` | Yes |  |
| ` source ` | ` string ` | Yes | A \`.wgsl\` file name in the plugin's folder. |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |
| ` textures ` | ` array<ShaderTexture> ` | No |  |


#### ` ShaderKind `

` "background" `

What a shader draws. Only view backgrounds in 0.1.

- ` oneOf 1 ` — ` "background" `: Behind the model in the 3D view, over the theme's background.

#### ` ShaderTexture `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` file ` | ` string ` | Yes | A \`.png\` or \`.jpg\` file name in the plugin's folder. |
| ` name ` | ` string ` | Yes | The name the shader uses for it, a WGSL identifier (\`sky\`, \`city\_lights\`). |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` SplitSpec `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` first ` | ` integer ` | Yes | minimum: ` 0 `; format: ` "uint32" ` |
| ` second ` | ` integer ` | Yes | minimum: ` 0 `; format: ` "uint32" ` |
| ` vertical ` | ` boolean ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` Tab `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` child ` | ` integer ` | Yes | minimum: ` 0 `; format: ` "uint32" ` |
| ` label ` | ` string ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` TableSpec `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` bind ` | ` string ` | Yes |  |
| ` columns ` | ` array<Column> ` | Yes |  |
| ` on_edit ` | ` string \| null ` | Yes |  |
| ` on_select ` | ` string \| null ` | Yes |  |
| ` row_id ` | ` string ` | Yes |  |
| ` select ` | ` SelectionMode ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` TreeSpec `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` bind ` | ` string ` | Yes |  |
| ` on_select ` | ` string \| null ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` UiSlot `

` object \| object `

Apps decide which named slots exist. Plugins only declare placement preferences.

- ` oneOf 1 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "menu" ` (required in this object)
    - ` name ` — ` string ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "ribbon" ` (required in this object)
    - ` name ` — ` string ` (required in this object)

#### ` Widget `

` string \| object \| object \| object \| object \| object \| object \| object \| object \| object \| object \| object \| object \| object `



- ` oneOf 1 ` — ` string `: enum: ` ["unknown"] `
- ` oneOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` group ` — ` array<integer> ` (required in this object)
        - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint32" `
- ` oneOf 3 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` tabs ` — ` array<Tab> ` (required in this object)
        - ` Array item ` — ` Tab `
- ` oneOf 4 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` split ` — ` SplitSpec ` (required in this object)
- ` oneOf 5 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` toolbar ` — ` array<ButtonSpec> ` (required in this object)
        - ` Array item ` — ` ButtonSpec `
- ` oneOf 6 ` — ` object `
    - ` button ` — ` ButtonSpec ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 7 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` form ` — ` FormSpec ` (required in this object)
- ` oneOf 8 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` item-list ` — ` ListSpec ` (required in this object)
- ` oneOf 9 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` item-tree ` — ` TreeSpec ` (required in this object)
- ` oneOf 10 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` table ` — ` TableSpec ` (required in this object)
- ` oneOf 11 ` — ` object `
    - ` chart ` — ` ChartSpec ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 12 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` text ` — ` string ` (required in this object)
- ` oneOf 13 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` progress ` — ` string ` (required in this object)
- ` oneOf 14 ` — ` object `
    - ` empty-state ` — ` string ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.

#### ` WorkspaceSpec `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` applies_to ` | ` array<DesignKind> ` | Yes |  |
| ` builtin_panels ` | ` array<string> ` | Yes |  |
| ` icon ` | ` string ` | Yes |  |
| ` id ` | ` string ` | Yes |  |
| ` name ` | ` string ` | Yes |  |
| ` on_enter ` | ` string \| null ` | Yes |  |
| ` on_exit ` | ` string \| null ` | Yes |  |
| ` panels ` | ` array<array<not specified>> ` | Yes |  |
| ` ribbon ` | ` array<RibbonTab> ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ButtonSpec": {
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
    },
    "ChartKind": {
      "enum": [
        "line",
        "bar",
        "scatter"
      ],
      "type": "string"
    },
    "ChartSeries": {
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
    },
    "ChartSpec": {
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
    },
    "ColorRole": {
      "enum": [
        "accent",
        "ok",
        "warn",
        "danger",
        "dim",
        "series-1",
        "series-2",
        "series-3",
        "series-4",
        "series-5",
        "series-6",
        "series-7",
        "series-8"
      ],
      "type": "string"
    },
    "Column": {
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
    },
    "Declarations": {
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
    },
    "DesignKind": {
      "enum": [
        "part",
        "assembly",
        "sketch",
        "drawing"
      ],
      "type": "string"
    },
    "DockZone": {
      "enum": [
        "left",
        "right",
        "bottom"
      ],
      "type": "string"
    },
    "Effect": {
      "oneOf": [
        {
          "const": "read",
          "description": "Reads the open design and changes nothing.",
          "type": "string"
        },
        {
          "const": "edit",
          "description": "Changes the open design.",
          "type": "string"
        },
        {
          "const": "open",
          "description": "Opens a file as a new design and leaves the open one as it is: every importer's effect.",
          "type": "string"
        }
      ]
    },
    "Entry": {
      "properties": {
        "dialog_hook": {
          "description": "Opt in to the read-only dialog-provider export (dialog@0.1).",
          "type": "boolean"
        },
        "effect": {
          "$ref": "#/$defs/Effect"
        },
        "extensions": {
          "description": "The file extensions an import or export slot claims: lowercase, without the dot. Empty for\na command.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "input_schema": {
          "description": "The entry's options, as an object schema. A format slot's options are drawn as a form\nbefore the import or export."
        },
        "job": {
          "description": "A long job: it runs for up to [`JOB_DEADLINE_SECONDS`] instead of the runtime's `deadline_ms`,\nand shows its progress in the app's operations.",
          "type": "boolean"
        },
        "kind": {
          "$ref": "#/$defs/EntryKind"
        },
        "label": {
          "description": "A format slot's name in the app's Open and Export lists (\"Sample mesh\"). Empty: the\nplugin's name.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "needs_plugin_data": {
          "description": "Export slots only: the export also reads the design's own data of this plugin (RFC 0015\n§5). Accepted now; the data is passed once per-design plugin data lands.",
          "type": "boolean"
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
        "kind",
        "extensions",
        "effect",
        "input_schema",
        "dialog_hook",
        "slots",
        "job"
      ],
      "type": "object"
    },
    "EntryKind": {
      "description": "What an entry is: a command the plugin runs on the open design, or a file-format slot (RFC\n0015 §4): an importer turns a file of a claimed extension into a new design, and an exporter\nwrites the open design as a file of a claimed extension.",
      "enum": [
        "command",
        "importer",
        "exporter"
      ],
      "type": "string"
    },
    "Field": {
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
    },
    "FieldKind": {
      "enum": [
        "number",
        "length",
        "angle",
        "text",
        "toggle",
        "choice",
        "selection"
      ],
      "type": "string"
    },
    "FilePermission": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "read": {
          "default": false,
          "type": "boolean"
        },
        "write": {
          "default": false,
          "type": "boolean"
        }
      },
      "required": [
        "name",
        "read",
        "write"
      ],
      "type": "object"
    },
    "FormSpec": {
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
    },
    "ImporterInfo": {
      "description": "An installed import or export slot.",
      "properties": {
        "extensions": {
          "description": "The file extensions it claims, lowercase, without the dot.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "`plugin_id.entry`: what `format` names.",
          "type": "string"
        },
        "input_schema": {
          "description": "Its options, as a JSON schema."
        },
        "label": {
          "description": "The slot's own label, when it has one.",
          "type": "string"
        },
        "name": {
          "description": "The plugin's name.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name",
        "extensions",
        "input_schema"
      ],
      "type": "object"
    },
    "Layout": {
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
    },
    "Limits": {
      "additionalProperties": false,
      "properties": {
        "deadline_ms": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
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
        },
        "stack_kib": {
          "description": "The guest stack in KiB, when the default is too small (a real decoder needed about 16 MiB).",
          "format": "uint32",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "fuel",
        "memory_mib",
        "deadline_ms"
      ],
      "type": "object"
    },
    "ListSpec": {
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
    },
    "ListedPlugin": {
      "properties": {
        "commands": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "disabled": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "manifest": {
          "$ref": "#/$defs/Manifest"
        }
      },
      "required": [
        "manifest",
        "commands",
        "disabled"
      ],
      "type": "object"
    },
    "Listener": {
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
    },
    "Manifest": {
      "additionalProperties": false,
      "description": "Metadata is inert; executing its runtime still requires the app's explicit approval.",
      "properties": {
        "capabilities": {
          "default": [],
          "description": "The host capabilities the plugin needs, as `name@major.minor` (`commands@0.1`). A runtime\nneeds `commands`. The host refuses a capability it does not serve, before any code runs.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "description": {
          "default": "",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "runtime": {
          "anyOf": [
            {
              "$ref": "#/$defs/RuntimeManifest"
            },
            {
              "type": "null"
            }
          ]
        },
        "shaders": {
          "description": "View backgrounds (`shaders@0.1`); a plugin may ship shaders and no runtime.",
          "items": {
            "$ref": "#/$defs/Shader"
          },
          "type": "array"
        },
        "version": {
          "type": "string"
        }
      },
      "required": [
        "id",
        "name",
        "version",
        "description",
        "capabilities"
      ],
      "type": "object"
    },
    "Node": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "widget": {
          "$ref": "#/$defs/Widget"
        }
      },
      "required": [
        "widget"
      ],
      "type": "object"
    },
    "PanelSpec": {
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
    },
    "Permissions": {
      "additionalProperties": false,
      "properties": {
        "clock": {
          "default": false,
          "type": "boolean"
        },
        "command_groups": {
          "default": [],
          "description": "Sensitive command groups the plugin asks for, such as `file` or `doc`. Each is refused\nunless the app grants it too; which groups exist is the app's.",
          "items": {
            "type": "string"
          },
          "type": "array",
          "uniqueItems": true
        },
        "files": {
          "default": [],
          "items": {
            "$ref": "#/$defs/FilePermission"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "input_folder": {
          "default": false,
          "description": "An importer may read the other files in the folder of the file it imports (an assembly's\nparts), through `source`. Nothing outside that folder, and only during that one import.",
          "type": "boolean"
        },
        "net": {
          "default": false,
          "description": "Reserved: refused in this API regardless of app grants.",
          "type": "boolean"
        }
      },
      "required": [
        "files",
        "clock",
        "command_groups",
        "input_folder",
        "net"
      ],
      "type": "object"
    },
    "RibbonGroup": {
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
    },
    "RibbonTab": {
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
    },
    "RuntimeManifest": {
      "additionalProperties": false,
      "properties": {
        "commands": {
          "description": "Exact app command ids, intersected with the app catalog by the runtime.",
          "items": {
            "type": "string"
          },
          "type": "array",
          "uniqueItems": true
        },
        "data_format": {
          "description": "The format number of the data the plugin keeps in a design (capability `storage@0.1`),\n1 or more. The app stamps it on what the plugin saves; data saved with a higher number\n(by a newer version of the plugin) is read-only to this version, and a lower one tells the\nplugin to migrate it.",
          "format": "uint32",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "entries": {
          "items": {
            "$ref": "#/$defs/Entry"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "limits": {
          "$ref": "#/$defs/Limits",
          "default": {
            "deadline_ms": 5000,
            "fuel": 10000000,
            "memory_mib": 64
          }
        },
        "listeners": {
          "description": "Opt-in notifications, under capability `design@0.1`. Missing for existing packages.",
          "items": {
            "$ref": "#/$defs/Listener"
          },
          "type": "array"
        },
        "module": {
          "description": "A single file name within the package, never a directory or absolute path.",
          "type": "string"
        },
        "permissions": {
          "$ref": "#/$defs/Permissions",
          "default": {
            "clock": false,
            "command_groups": [],
            "files": [],
            "input_folder": false,
            "net": false
          }
        },
        "ui": {
          "anyOf": [
            {
              "$ref": "#/$defs/Declarations"
            },
            {
              "type": "null"
            }
          ],
          "description": "Static panel declarations listed before the plugin is enabled."
        }
      },
      "required": [
        "module",
        "entries",
        "commands",
        "limits",
        "permissions"
      ],
      "type": "object"
    },
    "SelectionMode": {
      "enum": [
        "none",
        "single",
        "multi"
      ],
      "type": "string"
    },
    "Shader": {
      "additionalProperties": false,
      "properties": {
        "animated": {
          "default": false,
          "description": "Redrawn by itself, about 30 times a second, while it is shown. Off: drawn only when the\nview changes, and `sc.time` stays at 0.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Unique within the plugin; the app names it `<plugin-id>/<id>`.",
          "type": "string"
        },
        "kind": {
          "$ref": "#/$defs/ShaderKind"
        },
        "name": {
          "type": "string"
        },
        "source": {
          "description": "A `.wgsl` file name in the plugin's folder.",
          "type": "string"
        },
        "textures": {
          "items": {
            "$ref": "#/$defs/ShaderTexture"
          },
          "type": "array"
        }
      },
      "required": [
        "id",
        "name",
        "kind",
        "source",
        "animated"
      ],
      "type": "object"
    },
    "ShaderKind": {
      "description": "What a shader draws. Only view backgrounds in 0.1.",
      "oneOf": [
        {
          "const": "background",
          "description": "Behind the model in the 3D view, over the theme's background.",
          "type": "string"
        }
      ]
    },
    "ShaderTexture": {
      "additionalProperties": false,
      "properties": {
        "file": {
          "description": "A `.png` or `.jpg` file name in the plugin's folder.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The name the shader uses for it, a WGSL identifier (`sky`, `city_lights`).",
          "type": "string"
        }
      },
      "required": [
        "name",
        "file"
      ],
      "type": "object"
    },
    "SplitSpec": {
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
    },
    "Tab": {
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
    },
    "TableSpec": {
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
    },
    "TreeSpec": {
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
    },
    "UiSlot": {
      "description": "Apps decide which named slots exist. Plugins only declare placement preferences.",
      "oneOf": [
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
    },
    "Widget": {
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
    },
    "WorkspaceSpec": {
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
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "exporters": {
      "description": "The installed, enabled exporters: the files `file.export` writes with them.",
      "items": {
        "$ref": "#/$defs/ImporterInfo"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "importers": {
      "description": "The installed, enabled importers: the files `doc.open` and `file.import` open with them.",
      "items": {
        "$ref": "#/$defs/ImporterInfo"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "plugins": {
      "items": {
        "$ref": "#/$defs/ListedPlugin"
      },
      "type": "array"
    }
  },
  "required": [
    "plugins"
  ],
  "title": "ListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
List inspected and installed plugin manifests, namespaced entries, declared effects and input schemas; no plugin code runs
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "plugin.list",
  "label": "List Plugins",
  "panel": "",
  "params": "List inspected and installed plugin manifests, namespaced entries, declared effects and input schemas; no plugin code runs",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.50.0](../../0.50.0/commands/plugin.list.md) | unchanged | output: modified |
| 0.49.0 (current) | unchanged | output: modified |
| [0.48.1](../../0.48.1/commands/plugin.list.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/plugin.list.md) | unchanged | output: modified |
| [0.43.0](../../0.43.0/commands/plugin.list.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/plugin.list.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
