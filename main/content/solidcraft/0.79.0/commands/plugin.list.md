{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "plugin.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/plugin.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/plugin.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/plugin.list.json)

List Plugins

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

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` plugins ` | ` array ` of ([` ListedPlugin `](#output-json-schema-type-listedplugin)) | Yes |  |  |
| ` exporters ` | ` array ` of ([` ImporterInfo `](#output-json-schema-type-importerinfo)) | No | The installed, enabled exporters: the files \`file.export\` writes with them. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` importers ` | ` array ` of ([` ImporterInfo `](#output-json-schema-type-importerinfo)) | No | The installed, enabled importers: the files \`doc.open\` and \`file.import\` open with them. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` exporters `

- ` Array item ` — [` ImporterInfo `](#output-json-schema-type-importerinfo)

### Structure: ` importers `

- ` Array item ` — [` ImporterInfo `](#output-json-schema-type-importerinfo)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` plugins `

- ` Array item ` — [` ListedPlugin `](#output-json-schema-type-listedplugin)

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


#### Output JSON Schema type Declarations

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` panels ` | ` array ` of ([` PanelSpec `](#output-json-schema-type-panelspec)) | Yes |  |  |
| ` ui_version ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` workspaces ` | ` array ` of ([` WorkspaceSpec `](#output-json-schema-type-workspacespec)) | Yes |  | default: ` [] ` |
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


#### Output JSON Schema type ImporterInfo

` object `

An installed import or export slot.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` extensions ` | ` array ` of (` string `) | Yes | The file extensions it claims, lowercase, without the dot. |  |
| ` id ` | ` string ` | Yes | \`plugin\_id.entry\`: what \`format\` names. |  |
| ` input_schema ` | ` not specified ` | Yes | Its options, as a JSON schema. |  |
| ` name ` | ` string ` | Yes | The plugin's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` label ` | ` string ` | No | The slot's own label, when it has one. |  |
| ` output ` | [` ExportOutput `](#output-json-schema-type-exportoutput) \| ` null ` | No | Export only: a single file or a zip of relative paths. |  |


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


#### Output JSON Schema type ListedPlugin

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` commands ` | ` array ` of (` string `) | Yes |  |  |
| ` disabled ` | ` boolean ` | Yes |  |  |
| ` manifest ` | [` Manifest `](#output-json-schema-type-manifest) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Listener

` object `

A read-only entry called after a coalesced design or linked-file invalidation. Listeners refresh their own caches or panel data; they do not edit, write files or start background work.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entry ` | ` string ` | Yes |  |  |
| ` on ` | ` array ` of (` string `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Manifest

` object `

Metadata is inert; executing its runtime still requires the app's explicit approval.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` capabilities ` | ` array ` of (` string `) | Yes | The host capabilities the plugin needs, as \`name@major.minor\` (\`commands@0.1\`). A runtime needs \`commands\`. The host refuses a capability it does not serve, before any code runs. | default: ` [] ` |
| ` description ` | ` string ` | Yes |  | default: ` "" ` |
| ` id ` | ` string ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` version ` | ` string ` | Yes |  |  |
| ` extensions ` | ` object ` | No | Inert metadata reserved for future optional fields. Unknown keys are deliberately accepted. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` min_host_version ` | ` string \| null ` | No | The oldest supported host version, as a complete semantic version (\`1.2.3\`). |  |
| ` optional_capabilities ` | ` array ` of (` string `) | No | Capabilities the host grants when supported; the plugin must provide a fallback. |  |
| ` runtime ` | [` RuntimeManifest `](#output-json-schema-type-runtimemanifest) \| ` null ` | No |  |  |
| ` screen ` | [` ScreenSpec `](#output-json-schema-type-screenspec) \| ` null ` | No | A live screen drawn by one of the plugin's shaders alone, no runtime (\`screen@0.1\` and \`shaders@0.2\`): \`shader\` names a \`"kind": "screen"\` shader, which draws its picture at \`rate\_hz\`. A screen with frames is \`runtime.screen\` instead. |  |
| ` shaders ` | ` array ` of ([` Shader `](#output-json-schema-type-shader)) | No | View backgrounds and tints (\`shaders@0.2\`); a plugin may ship shaders and no runtime. |  |
| ` themes ` | ` array ` of ([` ThemeDecl `](#output-json-schema-type-themedecl)) | No | Colour themes for the theme picker (\`themes@0.1\`); a plugin may ship themes and no runtime. |  |
| ` updates ` | [` Updates `](#output-json-schema-type-updates) \| ` null ` | No | Where newer versions are published. SolidCraft before 0.49 refuses the field. |  |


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

A plugin's opt-in ribbon button and the entries its menu lists, in order.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entries ` | ` array ` of (` string `) | Yes | Entry names in menu order. A \[\`RibbonGroup::SEPARATOR\`\] between two names draws a line between their rows. |  |
| ` label ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` icon ` | ` string \| null ` | No | A package-relative SVG path, checked and loaded by the host like an entry icon. |  |


#### Output JSON Schema type RibbonGroup2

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
| ` groups ` | ` array ` of ([` RibbonGroup2 `](#output-json-schema-type-ribbongroup2)) | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RuntimeManifest

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` commands ` | ` array ` of (` string `) | Yes | Exact app command ids, intersected with the app catalog by the runtime. |  |
| ` entries ` | ` array ` of ([` Entry `](#output-json-schema-type-entry)) | Yes |  |  |
| ` limits ` | [` Limits `](#output-json-schema-type-limits) | Yes |  | default: ` {"deadline_ms": 5000, "fuel": 10000000, "host_calls": 256, "memory_mib": 64} ` |
| ` module ` | ` string ` | Yes | A single file name within the package, never a directory or absolute path. |  |
| ` permissions ` | [` Permissions `](#output-json-schema-type-permissions) | Yes |  | default: ` {"clock": false, "command_groups": [], "files": [], "input_folder": false, "net": false} ` |
| ` data_format ` | ` integer \| null ` | No | The format number of the data the plugin keeps in a design (capability \`storage@0.1\`), 1 or more. The app stamps it on what the plugin saves; data saved with a higher number (by a newer version of the plugin) is read-only to this version, and a lower one tells the plugin to migrate it. | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` listeners ` | ` array ` of ([` Listener `](#output-json-schema-type-listener)) | No | Opt-in notifications, under capability \`design@0.1\`. Missing for existing packages. |  |
| ` ribbon_groups ` | ` array ` of ([` RibbonGroup `](#output-json-schema-type-ribbongroup)) | No | Explicit ribbon menus. Entries not named here keep their individual buttons. |  |
| ` screen ` | [` ScreenSpec `](#output-json-schema-type-screenspec) \| ` null ` | No | A live screen (capability \`screen@0.1\`): the component is world \`screen-plugin\`, and the runtime declares no entries. |  |
| ` ui ` | [` Declarations `](#output-json-schema-type-declarations) \| ` null ` | No | Static panel declarations listed before the plugin is enabled. |  |


#### Output JSON Schema type ScreenFile

` object `

The file a screen may be given.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` extensions ` | ` array ` of (` string `) | Yes | Extensions the file picker offers, lowercase, without the dot: at most 8. |  |
| ` label ` | ` string ` | Yes | What the file is, in the plugin's words (e.g. "Level file"). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ScreenSpec

` object `

\`runtime.screen\` in the manifest.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` height ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` rate_hz ` | ` integer ` | Yes | Ticks a second while it is shown, 1..=60. | minimum: ` 0 `; format: ` "uint32" ` |
| ` title ` | ` string ` | Yes | What the app's menus call it, in the plugin's words (e.g. "Play the game"). |  |
| ` width ` | ` integer ` | Yes | The frame size in pixels, 1..=1024 on a side. | minimum: ` 0 `; format: ` "uint32" ` |
| ` aspect ` | ` array \| null ` | No | The shape it is shown at, \`\[width, height\]\`, when its pixels are not square (a 320x200 picture made for a 4:3 screen says \`\[4, 3\]\`). Default: the frame's own shape. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` file ` | [` ScreenFile `](#output-json-schema-type-screenfile) \| ` null ` | No | A file the user may pick for it; the plugin reads it with \`source.read("", ...)\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` scale ` | ` integer \| null ` | No | The shader's picture is this many times the frame's size, 1..=8 and at most 1024 pixels a side, so an effect can be finer than the frame's pixels (a 320x200 game at 3: 960x600). Default 1. Needs \`shader\`. | minimum: ` 0 `; format: ` "uint32" ` |
| ` shader ` | ` string \| null ` | No | One of the plugin's shaders, \`"kind": "screen"\` (\`shaders@0.2\`), that draws the picture shown: from each frame (its \`sc\_frame\`), or alone for a screen declared without a runtime. |  |


#### Output JSON Schema type SelectionMode

` string `

enum: ` ["none", "single", "multi"] `


#### Output JSON Schema type Shader

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` animated ` | ` boolean ` | Yes | Redrawn by itself, about 30 times a second, while it is shown. Off: drawn only when the view changes, and \`sc.time\` stays at 0. | default: ` false ` |
| ` id ` | ` string ` | Yes | Unique within the plugin; the app names it \`\<plugin-id\>/\<id\>\`. |  |
| ` kind ` | [` ShaderKind `](#output-json-schema-type-shaderkind) | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` source ` | ` string ` | Yes | A \`.wgsl\` file name in the plugin's folder. |  |
| ` blur ` | ` number \| null ` | No | A panel shader's blur radius in pixels (1 to 60), for \`sc\_blurred\`; default 12. | format: ` "float" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` settings ` | ` array ` of ([` ShaderSetting `](#output-json-schema-type-shadersetting)) | No | Sliders on the plugin's card, read as \`sc.settings\` in order (\`shaders@0.2\`). |  |
| ` state ` | [` ShaderState `](#output-json-schema-type-shaderstate) \| ` null ` | No | A grid stepped by \`fn state\` every frame; needs \`animated\`. |  |
| ` textures ` | ` array ` of ([` ShaderTexture `](#output-json-schema-type-shadertexture)) | No |  |  |


#### Output JSON Schema type ShaderKind

` "background" ` \| ` "tint" ` \| ` "panel" ` \| ` "screen" `

What a shader draws.

- ` oneOf 1 ` — ` "background" `: Behind the model in the 3D view, over the theme's background.
- ` oneOf 2 ` — ` "tint" `: A colour for each ribbon icon, button block and panel the host asks about (\`shaders@0.2\`).
- ` oneOf 3 ` — ` "panel" `: Each see-through panel's background, from what is behind the panel (\`shaders@0.2\`).
- ` oneOf 4 ` — ` "screen" `: The picture of a live screen (\`screen@0.1\` with \`shaders@0.2\`): drawn from the plugin's latest frame (\`sc\_frame\`), or alone for a screen without frames.

#### Output JSON Schema type ShaderSetting

` object `

A slider on the plugin's card; the shader reads its value as one component of \`sc.settings\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` default ` | ` number ` | Yes |  | format: ` "float" ` |
| ` id ` | ` string ` | Yes |  |  |
| ` max ` | ` number ` | Yes |  | format: ` "float" ` |
| ` min ` | ` number ` | Yes |  | format: ` "float" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ShaderState

` object `

A grid kept between frames: \`fn state\` writes it from \`sc\_state\_prev\`, the background reads \`sc\_state\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` height ` | ` integer ` | Yes | Texels down, 1 to \[\`MAX\_STATE\_SIDE\`\]. | minimum: ` 0 `; format: ` "uint32" ` |
| ` width ` | ` integer ` | Yes | Texels across, 1 to \[\`MAX\_STATE\_SIDE\`\]. | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ShaderTexture

` object `

A picture a shader samples: one shipped in the plugin's folder, one the person chooses, or both (the shipped one until a person picks another).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The name the shader uses for it, a WGSL identifier (\`sky\`, \`city\_lights\`). |  |
| ` choose ` | ` string \| null ` | No | Makes the texture one the person chooses: the label shown beside it, 1..40 printable characters. Needs \`shaders@0.2\` and a background. |  |
| ` file ` | ` string \| null ` | No | A \`.png\` or \`.jpg\` file name in the plugin's folder. Needed unless \`choose\` is given. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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

#### Output JSON Schema type Updates

` object `

The plugin's GitHub repository, \`owner/repo\`: its latest release is the update.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` github ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
        },
        "output": {
          "anyOf": [
            {
              "$ref": "#/$defs/ExportOutput"
            },
            {
              "type": "null"
            }
          ],
          "description": "Export only: a single file or a zip of relative paths."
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
        "extensions": {
          "additionalProperties": true,
          "description": "Inert metadata reserved for future optional fields. Unknown keys are deliberately accepted.",
          "type": "object"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "min_host_version": {
          "description": "The oldest supported host version, as a complete semantic version (`1.2.3`).",
          "type": [
            "string",
            "null"
          ]
        },
        "name": {
          "type": "string"
        },
        "optional_capabilities": {
          "description": "Capabilities the host grants when supported; the plugin must provide a fallback.",
          "items": {
            "type": "string"
          },
          "type": "array"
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
        "screen": {
          "anyOf": [
            {
              "$ref": "#/$defs/ScreenSpec"
            },
            {
              "type": "null"
            }
          ],
          "description": "A live screen drawn by one of the plugin's shaders alone, no runtime (`screen@0.1` and\n`shaders@0.2`): `shader` names a `\"kind\": \"screen\"` shader, which draws its picture at\n`rate_hz`. A screen with frames is `runtime.screen` instead."
        },
        "shaders": {
          "description": "View backgrounds and tints (`shaders@0.2`); a plugin may ship shaders and no runtime.",
          "items": {
            "$ref": "#/$defs/Shader"
          },
          "type": "array"
        },
        "themes": {
          "description": "Colour themes for the theme picker (`themes@0.1`); a plugin may ship themes and no runtime.",
          "items": {
            "$ref": "#/$defs/ThemeDecl"
          },
          "type": "array"
        },
        "updates": {
          "anyOf": [
            {
              "$ref": "#/$defs/Updates"
            },
            {
              "type": "null"
            }
          ],
          "description": "Where newer versions are published. SolidCraft before 0.49 refuses the field."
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
      "description": "A plugin's opt-in ribbon button and the entries its menu lists, in order.",
      "properties": {
        "entries": {
          "description": "Entry names in menu order. A [`RibbonGroup::SEPARATOR`] between two names draws a line\nbetween their rows.",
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
          "description": "A package-relative SVG path, checked and loaded by the host like an entry icon.",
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
        "entries"
      ],
      "type": "object"
    },
    "RibbonGroup2": {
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
            "$ref": "#/$defs/RibbonGroup2"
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
            "host_calls": 256,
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
        "ribbon_groups": {
          "description": "Explicit ribbon menus. Entries not named here keep their individual buttons.",
          "items": {
            "$ref": "#/$defs/RibbonGroup"
          },
          "type": "array"
        },
        "screen": {
          "anyOf": [
            {
              "$ref": "#/$defs/ScreenSpec"
            },
            {
              "type": "null"
            }
          ],
          "description": "A live screen (capability `screen@0.1`): the component is world `screen-plugin`, and the\nruntime declares no entries."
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
    "ScreenFile": {
      "additionalProperties": false,
      "description": "The file a screen may be given.",
      "properties": {
        "extensions": {
          "description": "Extensions the file picker offers, lowercase, without the dot: at most 8.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "label": {
          "description": "What the file is, in the plugin's words (e.g. \"Level file\").",
          "type": "string"
        }
      },
      "required": [
        "label",
        "extensions"
      ],
      "type": "object"
    },
    "ScreenSpec": {
      "additionalProperties": false,
      "description": "`runtime.screen` in the manifest.",
      "properties": {
        "aspect": {
          "description": "The shape it is shown at, `[width, height]`, when its pixels are not square (a 320x200\npicture made for a 4:3 screen says `[4, 3]`). Default: the frame's own shape.",
          "items": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "file": {
          "anyOf": [
            {
              "$ref": "#/$defs/ScreenFile"
            },
            {
              "type": "null"
            }
          ],
          "description": "A file the user may pick for it; the plugin reads it with `source.read(\"\", ...)`."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "height": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "rate_hz": {
          "description": "Ticks a second while it is shown, 1..=60.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "scale": {
          "description": "The shader's picture is this many times the frame's size, 1..=8 and at most 1024 pixels a\nside, so an effect can be finer than the frame's pixels (a 320x200 game at 3: 960x600).\nDefault 1. Needs `shader`.",
          "format": "uint32",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "shader": {
          "description": "One of the plugin's shaders, `\"kind\": \"screen\"` (`shaders@0.2`), that draws the picture\nshown: from each frame (its `sc_frame`), or alone for a screen declared without a runtime.",
          "type": [
            "string",
            "null"
          ]
        },
        "title": {
          "description": "What the app's menus call it, in the plugin's words (e.g. \"Play the game\").",
          "type": "string"
        },
        "width": {
          "description": "The frame size in pixels, 1..=1024 on a side.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "title",
        "width",
        "height",
        "rate_hz"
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
        "blur": {
          "description": "A panel shader's blur radius in pixels (1 to 60), for `sc_blurred`; default 12.",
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
          "description": "Unique within the plugin; the app names it `<plugin-id>/<id>`.",
          "type": "string"
        },
        "kind": {
          "$ref": "#/$defs/ShaderKind"
        },
        "name": {
          "type": "string"
        },
        "settings": {
          "description": "Sliders on the plugin's card, read as `sc.settings` in order (`shaders@0.2`).",
          "items": {
            "$ref": "#/$defs/ShaderSetting"
          },
          "type": "array"
        },
        "source": {
          "description": "A `.wgsl` file name in the plugin's folder.",
          "type": "string"
        },
        "state": {
          "anyOf": [
            {
              "$ref": "#/$defs/ShaderState"
            },
            {
              "type": "null"
            }
          ],
          "description": "A grid stepped by `fn state` every frame; needs `animated`."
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
      "description": "What a shader draws.",
      "oneOf": [
        {
          "const": "background",
          "description": "Behind the model in the 3D view, over the theme's background.",
          "type": "string"
        },
        {
          "const": "tint",
          "description": "A colour for each ribbon icon, button block and panel the host asks about (`shaders@0.2`).",
          "type": "string"
        },
        {
          "const": "panel",
          "description": "Each see-through panel's background, from what is behind the panel (`shaders@0.2`).",
          "type": "string"
        },
        {
          "const": "screen",
          "description": "The picture of a live screen (`screen@0.1` with `shaders@0.2`): drawn from the plugin's\nlatest frame (`sc_frame`), or alone for a screen without frames.",
          "type": "string"
        }
      ]
    },
    "ShaderSetting": {
      "additionalProperties": false,
      "description": "A slider on the plugin's card; the shader reads its value as one component of `sc.settings`.",
      "properties": {
        "default": {
          "format": "float",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "max": {
          "format": "float",
          "type": "number"
        },
        "min": {
          "format": "float",
          "type": "number"
        },
        "name": {
          "type": "string"
        }
      },
      "required": [
        "id",
        "name",
        "min",
        "max",
        "default"
      ],
      "type": "object"
    },
    "ShaderState": {
      "additionalProperties": false,
      "description": "A grid kept between frames: `fn state` writes it from `sc_state_prev`, the background reads `sc_state`.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "height": {
          "description": "Texels down, 1 to [`MAX_STATE_SIDE`].",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "width": {
          "description": "Texels across, 1 to [`MAX_STATE_SIDE`].",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "width",
        "height"
      ],
      "type": "object"
    },
    "ShaderTexture": {
      "additionalProperties": false,
      "description": "A picture a shader samples: one shipped in the plugin's folder, one the person chooses, or\nboth (the shipped one until a person picks another).",
      "properties": {
        "choose": {
          "description": "Makes the texture one the person chooses: the label shown beside it, 1..40 printable\ncharacters. Needs `shaders@0.2` and a background.",
          "type": [
            "string",
            "null"
          ]
        },
        "file": {
          "description": "A `.png` or `.jpg` file name in the plugin's folder. Needed unless `choose` is given.",
          "type": [
            "string",
            "null"
          ]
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
        "name"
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
    "Updates": {
      "additionalProperties": false,
      "description": "The plugin's GitHub repository, `owner/repo`: its latest release is the update.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "github": {
          "type": "string"
        }
      },
      "required": [
        "github"
      ],
      "type": "object"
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
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | output: modified |
| 0.53.0 | unchanged | output: modified |
| 0.52.0 | unchanged | output: modified |
| 0.50.0 | unchanged | output: modified |
| 0.49.0 | unchanged | output: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
