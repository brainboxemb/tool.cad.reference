{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "plugin.install",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/plugin.install.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/plugin.install.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/plugin.install.json)

## Input JSON Schema

Install a plugin from a local \`.zip\` or a release package of a GitHub repository.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` approval ` | ` string \| null ` | No | Exact manifest-and-component hash from a reviewed dry run; a mismatch refuses installation. | default: ` null ` |
| ` approve ` | [` InstallApproval `](#input-json-schema-type-installapproval) \| ` null ` | No | Permissions approved by the host user. Omission grants nothing, even on replacement. |  |
| ` archive ` | ` string \| null ` | No | Exact \`.zip\` hash (\`archive\`) from a reviewed dry run; any changed file in the archive refuses installation. | default: ` null ` |
| ` dry_run ` | ` boolean ` | No | Check the \`.zip\` and describe the plugin; write nothing. | default: ` false ` |
| ` path ` | ` string \| null ` | No | The \`.zip\` to install; subject to the caller's file scope. | default: ` null ` |
| ` replace ` | ` boolean ` | No | Replace an installed plugin with the same id. Without it, that is refused. | default: ` false ` |
| ` repository ` | ` string \| null ` | No | Preserve the reviewed GitHub owner/repo when installing an update from a local archive. | default: ` null ` |
| ` url ` | ` string \| null ` | No | \`owner/repo\[@ref\]\`, or an HTTPS repository or release URL on github.com. Exactly one of path and url is required. | default: ` null ` |


### Structure: ` approve `

- ` anyOf 1 ` — [` InstallApproval `](#input-json-schema-type-installapproval)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type ApprovedFolder

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` path ` | ` string ` | Yes | An existing absolute folder selected by the host user. |  |
| ` read ` | ` boolean ` | Yes |  |  |
| ` write ` | ` boolean ` | Yes |  |  |


#### Input JSON Schema type InstallApproval

` object `

A subset of the manifest's requested permissions; no unrequested access is accepted.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command_groups ` | ` array ` of (` string `) | No |  | default: ` [] ` |
| ` folders ` | ` array ` of ([` ApprovedFolder `](#input-json-schema-type-approvedfolder)) | No |  |  |
| ` fuel ` | ` integer \| null ` | No | Fuel to allow above Max plugin fuel: exactly the manifest's \`runtime.limits.fuel\`, at most 10,000,000,000,000. Omitted: the plugin runs under the app's default limit. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` input_folder ` | ` boolean ` | No | Let an importer read the other files in the folder of the file it opens; only when its manifest asks for \`input\_folder\`. | default: ` false ` |
| ` memory_mib ` | ` integer \| null ` | No | Memory in MiB to allow above the app's ceiling for plugins: exactly the manifest's \`runtime.limits.memory\_mib\`. Omitted: the plugin runs under the app's ceiling. | default: ` null `; minimum: ` 0 `; format: ` "uint" ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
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
        "fuel": {
          "default": null,
          "description": "Fuel to allow above Max plugin fuel: exactly the manifest's `runtime.limits.fuel`, at\nmost 10,000,000,000,000. Omitted: the plugin runs under the app's default limit.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "input_folder": {
          "default": false,
          "description": "Let an importer read the other files in the folder of the file it opens; only when its\nmanifest asks for `input_folder`.",
          "type": "boolean"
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
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Install a plugin from a local `.zip` or a release package of a GitHub repository.",
  "properties": {
    "approval": {
      "default": null,
      "description": "Exact manifest-and-component hash from a reviewed dry run; a mismatch refuses installation.",
      "type": [
        "string",
        "null"
      ]
    },
    "approve": {
      "anyOf": [
        {
          "$ref": "#/$defs/InstallApproval"
        },
        {
          "type": "null"
        }
      ],
      "description": "Permissions approved by the host user. Omission grants nothing, even on replacement."
    },
    "archive": {
      "default": null,
      "description": "Exact `.zip` hash (`archive`) from a reviewed dry run; any changed file in the archive refuses installation.",
      "type": [
        "string",
        "null"
      ]
    },
    "dry_run": {
      "default": false,
      "description": "Check the `.zip` and describe the plugin; write nothing.",
      "type": "boolean"
    },
    "path": {
      "default": null,
      "description": "The `.zip` to install; subject to the caller's file scope.",
      "type": [
        "string",
        "null"
      ]
    },
    "replace": {
      "default": false,
      "description": "Replace an installed plugin with the same id. Without it, that is refused.",
      "type": "boolean"
    },
    "repository": {
      "default": null,
      "description": "Preserve the reviewed GitHub owner/repo when installing an update from a local archive.",
      "type": [
        "string",
        "null"
      ]
    },
    "url": {
      "default": null,
      "description": "`owner/repo[@ref]`, or an HTTPS repository or release URL on github.com. Exactly one of path and url is required.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "InstallParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` approval ` | ` string ` | Yes | SHA-256 of the exact manifest and component. Send it as \`approval\` after reviewing this reply. |  |
| ` archive ` | ` string ` | Yes | SHA-256 of the whole \`.zip\`. Send it as \`archive\` after reviewing this reply. |  |
| ` capabilities ` | ` array ` of (` string `) | Yes | Host capabilities it needs, as \`name@major.minor\`. |  |
| ` commands ` | ` array ` of (` string `) | Yes | App commands it calls. |  |
| ` description ` | ` string ` | Yes |  |  |
| ` entries ` | ` array ` of (` string `) | Yes | Its entries, as namespaced commands (\`id.entry\`). |  |
| ` entry_points ` | ` array ` of ([` Entry `](#output-json-schema-type-entry)) | Yes | Entry declarations, including where the host will show them. |  |
| ` folder ` | ` string ` | Yes | Its folder. |  |
| ` granted_capabilities ` | ` array ` of (` string `) | Yes | Required capabilities and the optional capabilities this host supports; grants no permissions. |  |
| ` host_limits ` | [` HostLimits `](#output-json-schema-type-hostlimits) | Yes | The app's ceilings for plugins, before any approval. |  |
| ` id ` | ` string ` | Yes |  |  |
| ` installed ` | ` boolean ` | Yes | Whether it was written (false for a dry run). |  |
| ` name ` | ` string ` | Yes |  |  |
| ` permissions ` | [` Permissions `](#output-json-schema-type-permissions) | Yes | What it asks for: command groups, named folders, the clock. |  |
| ` version ` | ` string ` | Yes |  |  |
| ` extensions ` | ` object ` | No | Optional metadata reserved for future hosts; never grants permissions. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` limits ` | [` Limits `](#output-json-schema-type-limits) \| ` null ` | No | The fuel, memory, host-call count and guest time it asks for. Fuel and memory above \`host\_limits\` can be approved at install (\`approve.fuel\`, up to \`MAX\_APPROVED\_FUEL\`, and \`approve.memory\_mib\`); host calls and guest time must fit the user's ceilings in \`host\_limits\` (importers keep their existing 600000 ms time ceiling). |  |
| ` listeners ` | ` array ` of ([` Listener `](#output-json-schema-type-listener)) | No | Read-only entries automatically called after design changes, covered by package approval. |  |
| ` min_host_version ` | ` string \| null ` | No | Oldest SolidCraft version it supports, when declared. |  |
| ` opens ` | ` array ` of (` string `) | No | For an importer: the file extensions it opens, lowercase, without the dot. |  |
| ` optional_capabilities ` | ` array ` of (` string `) | No | Capabilities it uses when available, as \`name@major.minor\`. |  |
| ` panel_shaders ` | ` array ` of (` string `) | No | Its panel shaders (\`shaders@0.2\`), as \`id/shader\`, checked the same way. |  |
| ` panels ` | ` array ` of ([` PanelSpec `](#output-json-schema-type-panelspec)) | No | Host-drawn panels declared by the plugin, shown during permission review. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` replaces ` | ` string \| null ` | No | The installed plugin of the same id, \`name version\`, when there is one. |  |
| ` repository ` | ` string \| null ` | No | Repository recorded for updates when installed from a URL. |  |
| ` shaders ` | ` array ` of (` string `) | No | Its view backgrounds (\`shaders@0.1\`), as \`id/shader\`, each checked and compiled at install. |  |
| ` source ` | ` string \| null ` | No | Where a URL install came from, as \`github.com/owner/repo\`. |  |
| ` themes ` | ` array ` of ([` ThemeDecl `](#output-json-schema-type-themedecl)) | No | For a plugin with \`themes@0.1\`: the colour themes it adds to the theme picker. |  |
| ` tints ` | ` array ` of (` string `) | No | Its tints for the ribbon and panels (\`shaders@0.2\`), as \`id/shader\`, checked the same way. |  |
| ` workspaces ` | ` array ` of ([` WorkspaceSpec `](#output-json-schema-type-workspacespec)) | No | Workspaces declared by the plugin, shown during permission review. They are inert data; any enter or exit hook is a read-only entry listed in \`entry\_points\`. |  |
| ` writes ` | ` array ` of (` string `) | No | For an exporter: the file extensions it writes, lowercase, without the dot. |  |


### Structure: ` capabilities `

- ` Array item ` — ` string `

### Structure: ` commands `

- ` Array item ` — ` string `

### Structure: ` entries `

- ` Array item ` — ` string `

### Structure: ` entry_points `

- ` Array item ` — [` Entry `](#output-json-schema-type-entry)

### Structure: ` granted_capabilities `

- ` Array item ` — ` string `

### Structure: ` limits `

- ` anyOf 1 ` — [` Limits `](#output-json-schema-type-limits)
- ` anyOf 2 ` — ` null `

### Structure: ` listeners `

- ` Array item ` — [` Listener `](#output-json-schema-type-listener)

### Structure: ` opens `

- ` Array item ` — ` string `

### Structure: ` optional_capabilities `

- ` Array item ` — ` string `

### Structure: ` panel_shaders `

- ` Array item ` — ` string `

### Structure: ` panels `

- ` Array item ` — [` PanelSpec `](#output-json-schema-type-panelspec)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` shaders `

- ` Array item ` — ` string `

### Structure: ` themes `

- ` Array item ` — [` ThemeDecl `](#output-json-schema-type-themedecl)

### Structure: ` tints `

- ` Array item ` — ` string `

### Structure: ` workspaces `

- ` Array item ` — [` WorkspaceSpec `](#output-json-schema-type-workspacespec)

### Structure: ` writes `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type BindableBool

` boolean ` \| ` object `



- ` anyOf 1 ` — ` boolean `
- ` anyOf 2 ` — ` object `
    - ` bind ` — ` string ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.

#### Output JSON Schema type ButtonSpec

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entry ` | ` string ` | Yes |  |  |
| ` icon ` | ` string \| null ` | Yes |  |  |
| ` label ` | ` string ` | Yes |  |  |
| ` enabled ` | [` BindableBool `](#output-json-schema-type-bindablebool) \| ` null ` | No | Omitted buttons remain enabled; bindings read the panel's data. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ChartKind

` string `

enum: ` ["line", "bar", "scatter"] `


#### Output JSON Schema type ChartSeries

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` label ` | ` string ` | Yes |  |  |
| ` role ` | [` ColorRole `](#output-json-schema-type-colorrole) | Yes |  |  |
| ` x ` | ` string ` | Yes |  |  |
| ` y ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ChartSpec

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | [` ChartKind `](#output-json-schema-type-chartkind) | Yes |  |  |
| ` series ` | ` array ` of ([` ChartSeries `](#output-json-schema-type-chartseries)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ColorRole

` string `

enum: ` ["accent", "ok", "warn", "danger", "dim", "series-1", "series-2", "series-3", "series-4", "series-5", "series-6", "series-7", "series-8"] `


#### Output JSON Schema type Column

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` key ` | ` string ` | Yes |  |  |
| ` label ` | ` string ` | Yes |  |  |
| ` unit ` | ` string \| null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ControlsSpec

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` root ` | ` not specified ` | Yes | The root node of the tree. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type DesignKind

` string `

enum: ` ["part", "assembly", "sketch", "drawing"] `


#### Output JSON Schema type DockZone

` string `

enum: ` ["left", "right", "bottom"] `


#### Output JSON Schema type Effect

` "read" ` \| ` "edit" ` \| ` "open" `



- ` oneOf 1 ` — ` "read" `: Reads the open design and changes nothing.
- ` oneOf 2 ` — ` "edit" `: Changes the open design.
- ` oneOf 3 ` — ` "open" `: Opens a file as a new design and leaves the open one as it is: every importer's effect.

#### Output JSON Schema type Entry

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dialog_hook ` | ` boolean ` | Yes | Opt in to the read-only dialog-provider export (dialog@0.1). |  |
| ` effect ` | [` Effect `](#output-json-schema-type-effect) | Yes |  |  |
| ` extensions ` | ` array ` of (` string `) | Yes | The file extensions an import or export slot claims: lowercase, without the dot. Empty for a command. |  |
| ` input_schema ` | ` not specified ` | Yes | The entry's options, as an object schema. A format slot's options are drawn as a form before the import or export. |  |
| ` job ` | ` boolean ` | Yes | A long job: it runs for up to \[\`JOB\_DEADLINE\_SECONDS\`\] instead of the runtime's \`deadline\_ms\`, and shows its progress in the app's operations. |  |
| ` kind ` | [` EntryKind `](#output-json-schema-type-entrykind) | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` output ` | [` ExportOutput `](#output-json-schema-type-exportoutput) | Yes | Export slots returning multiple files return a zip archive of relative paths. |  |
| ` slots ` | ` array ` of ([` UiSlot `](#output-json-schema-type-uislot)) | Yes |  |  |
| ` description ` | ` string \| null ` | No | Plain text summary shown in the install review. | maxLength: ` 240 ` |
| ` file_first ` | ` boolean ` | No | Importers only: File \> Open, a drop and the importer's menu entry choose the file first and then show the options, so they can match it. Absent or false shows the options first. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` host_ui ` | ` boolean \| null ` | No | \`Some(false)\`: the entry has no item in the Model tab's Plugins group or the Plugins menu, and declares no slots. It stays a \`\<plugin\>.\<entry\>\` command for MCP, scripts and panels. None and \`Some(true)\` follow slot placement. |  |
| ` input_property_order ` | ` object ` | No | Property names in declaration order, keyed by the object schema's JSON Pointer (the empty string for the root). Host metadata keeps that order across entry round trips; ordinary JSON maps remain sorted. Missing keys use the dialog's usual field order. |  |
| ` label ` | ` string ` | No | A format slot's name in the app's Open and Export lists ("Sample mesh"). Empty: the plugin's name. |  |
| ` model_group ` | ` boolean \| null ` | No | Whether this entry appears in the Model tab's default Plugins group. None follows slot placement. |  |
| ` needs_plugin_data ` | ` boolean ` | No | Export slots only: the export also reads the design's own data of this plugin (RFC 0015 §5). Accepted now; the data is passed once per-design plugin data lands. |  |
| ` title ` | ` string \| null ` | No | Plain text shown in the install review; absent uses the entry id. | minLength: ` 1 `; maxLength: ` 80 ` |


#### Output JSON Schema type EntryKind

` string `

What an entry is: a command the plugin runs on the open design, or a file-format slot (RFC 0015 §4): an importer turns a file of a claimed extension into a new design, and an exporter writes the open design as a file of a claimed extension. enum: ` ["command", "importer", "exporter"] `


#### Output JSON Schema type ExportOutput

` string `

What an export slot returns through \`export-file\`: one file, or a zip of relative paths. enum: ` ["file", "files"] `


#### Output JSON Schema type Field

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` choices ` | ` array ` of (` string `) | Yes |  |  |
| ` key ` | ` string ` | Yes |  |  |
| ` kind ` | [` FieldKind `](#output-json-schema-type-fieldkind) | Yes |  |  |
| ` label ` | ` string ` | Yes |  |  |
| ` on_change ` | ` string \| null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FieldKind

` string `

enum: ` ["number", "length", "angle", "text", "toggle", "choice", "selection"] `


#### Output JSON Schema type FilePermission

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` read ` | ` boolean ` | Yes |  | default: ` false ` |
| ` write ` | ` boolean ` | Yes |  | default: ` false ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FormSpec

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bind ` | ` string ` | Yes |  |  |
| ` fields ` | ` array ` of ([` Field `](#output-json-schema-type-field)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type HostLimits

` object `

User-owned ceilings, separate from the package's exact content-approved request.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max_deadline_ms ` | ` integer ` | Yes |  | default: ` 30000 `; minimum: ` 0 `; format: ` "uint64" ` |
| ` max_fuel ` | ` integer ` | Yes |  | default: ` 100000000000 `; minimum: ` 0 `; format: ` "uint64" ` |
| ` max_host_calls ` | ` integer ` | Yes |  | default: ` 256 `; minimum: ` 0 `; format: ` "uint64" ` |
| ` max_memory_mib ` | ` integer ` | Yes |  | default: ` 128 `; minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Layout

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` nodes ` | ` array ` of ([` Node `](#output-json-schema-type-node)) | Yes |  |  |
| ` root ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Limits

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deadline_ms ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` fuel ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` host_calls ` | ` integer ` | Yes |  | default: ` 256 `; minimum: ` 0 `; format: ` "uint64" ` |
| ` memory_mib ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` stack_kib ` | ` integer \| null ` | No | The guest stack in KiB, when the default is too small (a real decoder needed about 16 MiB). | minimum: ` 0 `; format: ` "uint32" ` |


#### Output JSON Schema type ListSpec

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bind ` | ` string ` | Yes |  |  |
| ` on_select ` | ` string \| null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Listener

` object `

A read-only entry called after a coalesced design or linked-file invalidation. Listeners refresh their own caches or panel data; they do not edit, write files or start background work.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entry ` | ` string ` | Yes |  |  |
| ` on ` | ` array ` of (` string `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Node

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` widget ` | [` Widget `](#output-json-schema-type-widget) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PanelSpec

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes |  |  |
| ` layout ` | [` Layout `](#output-json-schema-type-layout) | Yes |  |  |
| ` title ` | ` string ` | Yes |  |  |
| ` zones ` | ` array ` of ([` DockZone `](#output-json-schema-type-dockzone)) | Yes |  |  |
| ` default_height ` | ` number \| null ` | No | The height in points the panel opens at when it is first docked. The host clamps it to its own bounds, and the user's resizing wins afterwards. Without it the host's default holds. | format: ` "float" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` initially_visible ` | ` boolean ` | No | \`false\` keeps the panel out of the dock until the plugin calls \`show-panel(id, true)\`. |  |
| ` on_show ` | ` string \| null ` | No | Read-only entry invoked on each opening, under panel listener restrictions. |  |


#### Output JSON Schema type Permissions

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clock ` | ` boolean ` | Yes |  | default: ` false ` |
| ` command_groups ` | ` array ` of (` string `) | Yes | Sensitive command groups the plugin asks for, such as \`file\` or \`doc\`. Each is refused unless the app grants it too; which groups exist is the app's. | default: ` [] ` |
| ` files ` | ` array ` of ([` FilePermission `](#output-json-schema-type-filepermission)) | Yes |  | default: ` [] ` |
| ` input_folder ` | ` boolean ` | Yes | An importer may read the other files in the folder of the file it imports (an assembly's parts), through \`source\`. Nothing outside that folder, and only during that one import. | default: ` false ` |
| ` net ` | ` boolean ` | Yes | Reserved: refused in this API regardless of app grants. | default: ` false ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RibbonGroup

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entries ` | ` array ` of (` string `) | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RibbonTab

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` groups ` | ` array ` of ([` RibbonGroup `](#output-json-schema-type-ribbongroup)) | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SelectionMode

` string `

enum: ` ["none", "single", "multi"] `


#### Output JSON Schema type SplitSpec

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` first ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` second ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` vertical ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Tab

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` child ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` label ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TableSpec

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bind ` | ` string ` | Yes |  |  |
| ` columns ` | ` array ` of ([` Column `](#output-json-schema-type-column)) | Yes |  |  |
| ` on_edit ` | ` string \| null ` | Yes |  |  |
| ` on_select ` | ` string \| null ` | Yes |  |  |
| ` row_id ` | ` string ` | Yes |  |  |
| ` select ` | [` SelectionMode `](#output-json-schema-type-selectionmode) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ThemeDecl

` object `

One theme in a plugin's manifest (\`"themes": \[...\]\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes | Unique within the plugin; the app names it \`plugin:\<plugin-id\>/\<id\>\`. |  |
| ` source ` | ` string ` | Yes | A \`.json\` file name in the plugin's folder. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TreeSpec

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bind ` | ` string ` | Yes |  |  |
| ` on_select ` | ` string \| null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type UiSlot

` object ` \| ` object `

Apps decide which named slots exist. Plugins only declare placement preferences.

- ` oneOf 1 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "menu" ` (required in this object)
    - ` label ` — ` string \| null `
    - ` name ` — ` string ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "ribbon" ` (required in this object)
    - ` label ` — ` string \| null `
    - ` model_group ` — ` boolean \| null `
    - ` name ` — ` string ` (required in this object)

#### Output JSON Schema type Widget

` string ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `



- ` oneOf 1 ` — ` string `: enum: ` ["unknown"] `
- ` oneOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` group ` — ` array ` of (` integer `) (required in this object)
        - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint32" `
- ` oneOf 3 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` tabs ` — ` array ` of ([` Tab `](#output-json-schema-type-tab)) (required in this object)
        - ` Array item ` — [` Tab `](#output-json-schema-type-tab)
- ` oneOf 4 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` split ` — [` SplitSpec `](#output-json-schema-type-splitspec) (required in this object)
- ` oneOf 5 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` toolbar ` — ` array ` of ([` ButtonSpec `](#output-json-schema-type-buttonspec)) (required in this object)
        - ` Array item ` — [` ButtonSpec `](#output-json-schema-type-buttonspec)
- ` oneOf 6 ` — ` object `
    - ` button ` — [` ButtonSpec `](#output-json-schema-type-buttonspec) (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 7 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` form ` — [` FormSpec `](#output-json-schema-type-formspec) (required in this object)
- ` oneOf 8 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` item-list ` — [` ListSpec `](#output-json-schema-type-listspec) (required in this object)
- ` oneOf 9 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` item-tree ` — [` TreeSpec `](#output-json-schema-type-treespec) (required in this object)
- ` oneOf 10 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` table ` — [` TableSpec `](#output-json-schema-type-tablespec) (required in this object)
- ` oneOf 11 ` — ` object `
    - ` chart ` — [` ChartSpec `](#output-json-schema-type-chartspec) (required in this object)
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
- ` oneOf 15 ` — ` object `: A tree of the app's own UI kit controls (UI version 2).
    - ` controls ` — [` ControlsSpec `](#output-json-schema-type-controlsspec) (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.

#### Output JSON Schema type WorkspaceSpec

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` applies_to ` | ` array ` of ([` DesignKind `](#output-json-schema-type-designkind)) | Yes |  |  |
| ` builtin_panels ` | ` array ` of (` string `) | Yes |  | default: ` [] ` |
| ` icon ` | ` string ` | Yes |  |  |
| ` id ` | ` string ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` on_enter ` | ` string \| null ` | Yes |  | default: ` null ` |
| ` on_exit ` | ` string \| null ` | Yes |  | default: ` null ` |
| ` panels ` | ` array ` of (` array<not specified> `) | Yes |  | default: ` [] ` |
| ` ribbon ` | ` array ` of ([` RibbonTab `](#output-json-schema-type-ribbontab)) | Yes |  | default: ` [] ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BindableBool": {
      "anyOf": [
        {
          "type": "boolean"
        },
        {
          "additionalProperties": false,
          "properties": {
            "bind": {
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "bind"
          ],
          "type": "object"
        }
      ]
    },
    "ButtonSpec": {
      "additionalProperties": false,
      "properties": {
        "enabled": {
          "anyOf": [
            {
              "$ref": "#/$defs/BindableBool"
            },
            {
              "type": "null"
            }
          ],
          "description": "Omitted buttons remain enabled; bindings read the panel's data."
        },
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
    "ControlsSpec": {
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
        "description": {
          "description": "Plain text summary shown in the install review.",
          "maxLength": 240,
          "type": [
            "string",
            "null"
          ]
        },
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
        "file_first": {
          "description": "Importers only: File > Open, a drop and the importer's menu entry choose the file first and\nthen show the options, so they can match it. Absent or false shows the options first.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "host_ui": {
          "description": "`Some(false)`: the entry has no item in the Model tab's Plugins group or the Plugins menu, and\ndeclares no slots. It stays a `<plugin>.<entry>` command for MCP, scripts and panels. None\nand `Some(true)` follow slot placement.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "input_property_order": {
          "additionalProperties": {
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "description": "Property names in declaration order, keyed by the object schema's JSON Pointer (the\nempty string for the root). Host metadata keeps that order across entry round trips;\nordinary JSON maps remain sorted. Missing keys use the dialog's usual field order.",
          "type": "object"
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
        "model_group": {
          "description": "Whether this entry appears in the Model tab's default Plugins group. None follows slot placement.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "name": {
          "type": "string"
        },
        "needs_plugin_data": {
          "description": "Export slots only: the export also reads the design's own data of this plugin (RFC 0015\n§5). Accepted now; the data is passed once per-design plugin data lands.",
          "type": "boolean"
        },
        "output": {
          "$ref": "#/$defs/ExportOutput",
          "description": "Export slots returning multiple files return a zip archive of relative paths."
        },
        "slots": {
          "items": {
            "$ref": "#/$defs/UiSlot"
          },
          "type": "array"
        },
        "title": {
          "description": "Plain text shown in the install review; absent uses the entry id.",
          "maxLength": 80,
          "minLength": 1,
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "name",
        "kind",
        "extensions",
        "output",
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
    "ExportOutput": {
      "description": "What an export slot returns through `export-file`: one file, or a zip of relative paths.",
      "enum": [
        "file",
        "files"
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
    "HostLimits": {
      "additionalProperties": false,
      "description": "User-owned ceilings, separate from the package's exact content-approved request.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max_deadline_ms": {
          "default": 30000,
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "max_fuel": {
          "default": 100000000000,
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "max_host_calls": {
          "default": 256,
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
        "max_memory_mib",
        "max_host_calls",
        "max_deadline_ms"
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
        "host_calls": {
          "default": 256,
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
        "deadline_ms",
        "host_calls"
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
        "default_height": {
          "description": "The height in points the panel opens at when it is first docked. The host clamps it to\nits own bounds, and the user's resizing wins afterwards. Without it the host's default holds.",
          "format": "float",
          "type": [
            "number",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "initially_visible": {
          "description": "`false` keeps the panel out of the dock until the plugin calls `show-panel(id, true)`.",
          "type": "boolean"
        },
        "layout": {
          "$ref": "#/$defs/Layout"
        },
        "on_show": {
          "description": "Read-only entry invoked on each opening, under panel listener restrictions.",
          "type": [
            "string",
            "null"
          ]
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
    "SelectionMode": {
      "enum": [
        "none",
        "single",
        "multi"
      ],
      "type": "string"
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
    "ThemeDecl": {
      "additionalProperties": false,
      "description": "One theme in a plugin's manifest (`\"themes\": [...]`).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Unique within the plugin; the app names it `plugin:<plugin-id>/<id>`.",
          "type": "string"
        },
        "source": {
          "description": "A `.json` file name in the plugin's folder.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "source"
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
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "approval": {
      "description": "SHA-256 of the exact manifest and component. Send it as `approval` after reviewing this reply.",
      "type": "string"
    },
    "archive": {
      "description": "SHA-256 of the whole `.zip`. Send it as `archive` after reviewing this reply.",
      "type": "string"
    },
    "capabilities": {
      "description": "Host capabilities it needs, as `name@major.minor`.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "commands": {
      "description": "App commands it calls.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "description": {
      "type": "string"
    },
    "entries": {
      "description": "Its entries, as namespaced commands (`id.entry`).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "entry_points": {
      "description": "Entry declarations, including where the host will show them.",
      "items": {
        "$ref": "#/$defs/Entry"
      },
      "type": "array"
    },
    "extensions": {
      "additionalProperties": true,
      "description": "Optional metadata reserved for future hosts; never grants permissions.",
      "type": "object"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "folder": {
      "description": "Its folder.",
      "type": "string"
    },
    "granted_capabilities": {
      "description": "Required capabilities and the optional capabilities this host supports; grants no permissions.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "host_limits": {
      "$ref": "#/$defs/HostLimits",
      "description": "The app's ceilings for plugins, before any approval."
    },
    "id": {
      "type": "string"
    },
    "installed": {
      "description": "Whether it was written (false for a dry run).",
      "type": "boolean"
    },
    "limits": {
      "anyOf": [
        {
          "$ref": "#/$defs/Limits"
        },
        {
          "type": "null"
        }
      ],
      "description": "The fuel, memory, host-call count and guest time it asks for. Fuel and memory above\n`host_limits` can be approved at install (`approve.fuel`, up to `MAX_APPROVED_FUEL`, and\n`approve.memory_mib`); host calls and guest time must fit the user's ceilings in\n`host_limits` (importers keep their existing 600000 ms time ceiling)."
    },
    "listeners": {
      "description": "Read-only entries automatically called after design changes, covered by package approval.",
      "items": {
        "$ref": "#/$defs/Listener"
      },
      "type": "array"
    },
    "min_host_version": {
      "description": "Oldest SolidCraft version it supports, when declared.",
      "type": [
        "string",
        "null"
      ]
    },
    "name": {
      "type": "string"
    },
    "opens": {
      "description": "For an importer: the file extensions it opens, lowercase, without the dot.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "optional_capabilities": {
      "description": "Capabilities it uses when available, as `name@major.minor`.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "panel_shaders": {
      "description": "Its panel shaders (`shaders@0.2`), as `id/shader`, checked the same way.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "panels": {
      "description": "Host-drawn panels declared by the plugin, shown during permission review.",
      "items": {
        "$ref": "#/$defs/PanelSpec"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "permissions": {
      "$ref": "#/$defs/Permissions",
      "description": "What it asks for: command groups, named folders, the clock."
    },
    "replaces": {
      "description": "The installed plugin of the same id, `name version`, when there is one.",
      "type": [
        "string",
        "null"
      ]
    },
    "repository": {
      "description": "Repository recorded for updates when installed from a URL.",
      "type": [
        "string",
        "null"
      ]
    },
    "shaders": {
      "description": "Its view backgrounds (`shaders@0.1`), as `id/shader`, each checked and compiled at install.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "source": {
      "description": "Where a URL install came from, as `github.com/owner/repo`.",
      "type": [
        "string",
        "null"
      ]
    },
    "themes": {
      "description": "For a plugin with `themes@0.1`: the colour themes it adds to the theme picker.",
      "items": {
        "$ref": "#/$defs/ThemeDecl"
      },
      "type": "array"
    },
    "tints": {
      "description": "Its tints for the ribbon and panels (`shaders@0.2`), as `id/shader`, checked the same way.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "version": {
      "type": "string"
    },
    "workspaces": {
      "description": "Workspaces declared by the plugin, shown during permission review. They are inert data;\nany enter or exit hook is a read-only entry listed in `entry_points`.",
      "items": {
        "$ref": "#/$defs/WorkspaceSpec"
      },
      "type": "array"
    },
    "writes": {
      "description": "For an exporter: the file extensions it writes, lowercase, without the dot.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "approval",
    "archive",
    "id",
    "name",
    "version",
    "description",
    "capabilities",
    "granted_capabilities",
    "permissions",
    "host_limits",
    "commands",
    "entries",
    "entry_points",
    "installed",
    "folder"
  ],
  "title": "InstallResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path?: plugin .zip, url?: owner/repo[@ref], or an HTTPS repository or release URL on github.com (exactly one of path/url; the Mac App Store build refuses url with unsupported_capability install_from_url); URL installs require both hashes from a reviewed dry run; repository?: GitHub owner/repo to preserve for an update installed from a local path; approval?: exact hash from a reviewed dry run (mismatch refuses installation), archive?: exact .zip hash from that dry run (any changed file refuses installation), replace?: bool (required to replace an installed plugin of the same id), dry_run?: bool, approve?: {command_groups, folders: [{name, path, read, write}], fuel?: exactly the manifest's limits.fuel, at most 10000000000000, memory_mib?: exactly the manifest's limits.memory_mib, allowed above the user's ceiling for this package, input_folder?: bool, only for an importer that asks for it}; validates requested approvals and checks the .zip (one plugin, safe paths, size caps, manifest) and unpacks it into the plugins folder; runs no plugin code
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "plugin.install",
  "label": "Install Plugin",
  "panel": "",
  "params": "path?: plugin .zip, url?: owner/repo[@ref], or an HTTPS repository or release URL on github.com (exactly one of path/url; the Mac App Store build refuses url with unsupported_capability install_from_url); URL installs require both hashes from a reviewed dry run; repository?: GitHub owner/repo to preserve for an update installed from a local path; approval?: exact hash from a reviewed dry run (mismatch refuses installation), archive?: exact .zip hash from that dry run (any changed file refuses installation), replace?: bool (required to replace an installed plugin of the same id), dry_run?: bool, approve?: {command_groups, folders: [{name, path, read, write}], fuel?: exactly the manifest's limits.fuel, at most 10000000000000, memory_mib?: exactly the manifest's limits.memory_mib, allowed above the user's ceiling for this package, input_folder?: bool, only for an importer that asks for it}; validates requested approvals and checks the .zip (one plugin, safe paths, size caps, manifest) and unpacks it into the plugins folder; runs no plugin code",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | output: modified |
| 0.52.0 | metadata changed | input: modified, output: modified |
| 0.50.0 | unchanged | output: modified |
| 0.49.0 | unchanged | output: modified |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | metadata changed | input: modified, output: modified |
| 0.43.0 | metadata changed | input: modified, output: modified |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
