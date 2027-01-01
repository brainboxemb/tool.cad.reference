{
  "referenceBackend": "solidcraft",
  "referenceCategory": "panel",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "panel.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/panel.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/panel.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/panel.list.json)

List Panels

## Input JSON Schema


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "title": "Empty",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kinds ` | ` array ` of ([` PanelSpec `](#output-json-schema-type-panelspec)) | Yes |  |  |
| ` state ` | [` LayoutReply `](#output-json-schema-type-layoutreply) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` kinds `

- ` Array item ` — [` PanelSpec `](#output-json-schema-type-panelspec)

### Referenced types

#### Output JSON Schema type Availability

` object ` \| ` object `



- ` oneOf 1 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` state ` — ` "available" ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` reason ` — ` string ` (required in this object)
    - ` state ` — ` "unavailable" ` (required in this object)

#### Output JSON Schema type Column

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes |  |  |
| ` width ` | ` number ` | Yes |  | format: ` "float" ` |
| ` zone ` | [` Zone `](#output-json-schema-type-zone) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type DockReturn

` object `

Native return destinations never recursively contain another native host.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` collapsed ` | ` boolean ` | Yes |  |  |
| ` column ` | ` string \| null ` | Yes |  | default: ` null ` |
| ` column_index ` | ` integer ` | Yes |  | default: ` 0 `; minimum: ` 0 `; format: ` "uint" ` |
| ` column_width ` | ` number \| null ` | Yes |  | default: ` null `; format: ` "float" ` |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` join ` | [` ReturnTab `](#output-json-schema-type-returntab) \| ` null ` | Yes | Restore a former tab group when it still occupies the recorded dock. Missing/reparented groups use the nonrecursive dock fallback above. | default: ` null ` |
| ` section ` | ` string \| null ` | Yes |  | default: ` null ` |
| ` size ` | [` Size `](#output-json-schema-type-size) | Yes |  |  |
| ` weight ` | ` number ` | Yes |  | default: ` 1.0 `; format: ` "float" ` |
| ` zone ` | [` Zone `](#output-json-schema-type-zone) | Yes |  |  |
| ` extent_priority ` | ` integer ` | No |  | minimum: ` 0 `; maximum: ` 65535 `; format: ` "uint16" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` preferred_extent ` | ` number \| null ` | No |  | format: ` "float" ` |


#### Output JSON Schema type EdgeRule

` string `

enum: ` ["none", "pin_outer"] `


#### Output JSON Schema type HeaderActionSpec

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` icon ` | ` string ` | Yes |  |  |
| ` id ` | ` string ` | Yes |  |  |
| ` label_key ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type HostCapabilities

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max_native_hosts ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` native_windows ` | ` boolean ` | Yes |  |  |
| ` persistence ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type HostEffect

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `



- ` oneOf 1 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` instance ` — ` string ` (required in this object)
    - ` type ` — ` "focus" ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` instance ` — ` string ` (required in this object)
    - ` type ` — ` "peek" ` (required in this object)
- ` oneOf 3 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "dismiss_peek" ` (required in this object)
- ` oneOf 4 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` host ` — ` string ` (required in this object)
    - ` section ` — ` string ` (required in this object)
    - ` type ` — ` "create_native" ` (required in this object)
- ` oneOf 5 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` host ` — ` string ` (required in this object)
    - ` section ` — ` string ` (required in this object)
    - ` type ` — ` "rebind_native" ` (required in this object)
- ` oneOf 6 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` host ` — ` string ` (required in this object)
    - ` type ` — ` "release_native" ` (required in this object)
- ` oneOf 7 ` — ` object `
    - ` action ` — ` string ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` instance ` — ` string ` (required in this object)
    - ` type ` — ` "header_action" ` (required in this object)

#### Output JSON Schema type InteractionState

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` focused ` | ` string \| null ` | Yes |  |  |
| ` peek ` | ` string \| null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Layout

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` columns ` | ` array ` of ([` Column `](#output-json-schema-type-column)) | Yes | Outer-to-inner within each side, including retained dormant identities. | default: ` [] ` |
| ` instances ` | ` array ` of ([` PanelInstance `](#output-json-schema-type-panelinstance)) | Yes |  |  |
| ` sections ` | ` array ` of ([` Section `](#output-json-schema-type-section)) | Yes | Stable order, outermost first within each logical dock edge. |  |
| ` version ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` workspace ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LayoutReply

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` api_version ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` availability ` | ` object ` | Yes |  |  |
| ` capabilities ` | [` HostCapabilities `](#output-json-schema-type-hostcapabilities) | Yes |  |  |
| ` effects ` | ` array ` of ([` HostEffect `](#output-json-schema-type-hosteffect)) | Yes |  |  |
| ` interaction ` | [` InteractionState `](#output-json-schema-type-interactionstate) | Yes |  |  |
| ` layout ` | [` Layout `](#output-json-schema-type-layout) | Yes |  |  |
| ` revision ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PanelFeatures

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` closable ` | ` boolean ` | Yes |  |  |
| ` collapse_keeps_bottom ` | ` boolean ` | Yes | Collapsed while floating, the header shows where the expanded panel's bottom edge is, instead of where its top edge is. Expanding grows it upward again. | default: ` false ` |
| ` collapsible ` | ` boolean ` | Yes |  |  |
| ` hot_closable ` | ` boolean ` | Yes |  | default: ` false ` |
| ` multi_instance ` | ` boolean ` | Yes |  |  |
| ` popout ` | ` boolean ` | Yes |  |  |
| ` tabbable ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PanelInstance

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes |  |  |
| ` kind ` | ` string ` | Yes |  |  |
| ` memory ` | [` PlacementMemory `](#output-json-schema-type-placementmemory) | Yes |  |  |
| ` requested_open ` | ` boolean ` | Yes |  |  |
| ` default_extent ` | ` number \| null ` | No | The side height this panel claimed as its registered default, not one a user set. While its group's stored \`preferred\_extent\` still equals it, a different registered default may replace it; any other stored height is the user's. Absent in older records: their heights are the user's. | format: ` "float" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PanelSpec

` object `

Immutable registration metadata. No callbacks, content state or model references.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` allowed_zones ` | ` array ` of ([` Zone `](#output-json-schema-type-zone)) | Yes |  | default: ` ["left", "right", "bottom", "floating", "window"] ` |
| ` bottom_always_open ` | ` boolean ` | Yes | A Bottom card that never collapses to its header, though its height may vary (\[\`PanelRegistry::set\_bottom\_heights\`\]): its own controls raise and lower it. | default: ` false ` |
| ` default_size ` | [` Size `](#output-json-schema-type-size) | Yes |  |  |
| ` default_zone ` | [` Zone `](#output-json-schema-type-zone) | Yes |  |  |
| ` edge_rule ` | [` EdgeRule `](#output-json-schema-type-edgerule) | Yes |  |  |
| ` features ` | [` PanelFeatures `](#output-json-schema-type-panelfeatures) | Yes |  | default: ` {"closable": true, "collapse_keeps_bottom": false, "collapsible": true, "hot_closable": false, "multi_instance": false, "popout": true, "tabbable": true} ` |
| ` fixed_bottom_height ` | ` number \| null ` | Yes | A rigid, expanded Bottom row. Other zones retain their ordinary bounds and collapse capability. The declared height must satisfy those bounds. | default: ` null `; format: ` "float" ` |
| ` header_actions ` | ` array ` of ([` HeaderActionSpec `](#output-json-schema-type-headeractionspec)) | Yes |  | default: ` [] ` |
| ` icon ` | ` string ` | Yes |  |  |
| ` kind ` | ` string ` | Yes |  |  |
| ` max_size ` | [` Size `](#output-json-schema-type-size) | Yes |  |  |
| ` min_size ` | [` Size `](#output-json-schema-type-size) | Yes |  |  |
| ` side_height_policy ` | [` SideHeightPolicy `](#output-json-schema-type-sideheightpolicy) | Yes |  | default: ` "content" ` |
| ` surface ` | [` PanelSurface `](#output-json-schema-type-panelsurface) | Yes |  |  |
| ` text_heavy ` | ` boolean ` | Yes |  | default: ` false ` |
| ` title_key ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PanelSurface

` string `

enum: ` ["follow_zone", "opaque", "translucent"] `


#### Output JSON Schema type PlacementMemory

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` collapsed ` | ` boolean ` | Yes |  |  |
| ` column ` | ` string \| null ` | Yes |  | default: ` null ` |
| ` column_index ` | ` integer ` | Yes |  | default: ` 0 `; minimum: ` 0 `; format: ` "uint" ` |
| ` column_width ` | ` number \| null ` | Yes |  | default: ` null `; format: ` "float" ` |
| ` location ` | [` SectionLocation `](#output-json-schema-type-sectionlocation) | Yes |  |  |
| ` section ` | ` string ` | Yes |  |  |
| ` section_index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` size ` | [` Size `](#output-json-schema-type-size) | Yes |  |  |
| ` tab_index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` weight ` | ` number ` | Yes |  | default: ` 1.0 `; format: ` "float" ` |
| ` extent_priority ` | ` integer ` | No |  | minimum: ` 0 `; maximum: ` 65535 `; format: ` "uint16" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` preferred_extent ` | ` number \| null ` | No |  | format: ` "float" ` |


#### Output JSON Schema type Point

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` x ` | ` number ` | Yes |  | format: ` "float" ` |
| ` y ` | ` number ` | Yes |  | format: ` "float" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ReturnTab

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` section ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Section

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` string ` | Yes |  |  |
| ` collapsed ` | ` boolean ` | Yes |  |  |
| ` column ` | ` string \| null ` | Yes |  | default: ` null ` |
| ` id ` | ` string ` | Yes |  |  |
| ` location ` | [` SectionLocation `](#output-json-schema-type-sectionlocation) | Yes |  |  |
| ` size ` | [` Size `](#output-json-schema-type-size) | Yes | Desired outer dimensions; overflow resolution never modifies these. |  |
| ` tabs ` | ` array ` of (` string `) | Yes |  |  |
| ` weight ` | ` number ` | Yes | Saved expansion proportion. Collapse and transient allocation retain it. | default: ` 1.0 `; format: ` "float" ` |
| ` extent_priority ` | ` integer ` | No |  | minimum: ` 0 `; maximum: ` 65535 `; format: ` "uint16" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` preferred_extent ` | ` number \| null ` | No | Explicit dock stack-axis request, independent of surplus proportions. | format: ` "float" ` |


#### Output JSON Schema type SectionLocation

` object ` \| ` object ` \| ` object `



- ` oneOf 1 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "dock" ` (required in this object)
    - ` zone ` — [` Zone `](#output-json-schema-type-zone) (required in this object)
- ` oneOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` origin ` — [` Point `](#output-json-schema-type-point) (required in this object)
    - ` type ` — ` "floating" ` (required in this object)
- ` oneOf 3 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` host ` — ` string ` (required in this object)
    - ` origin ` — [` Point `](#output-json-schema-type-point) (required in this object)
    - ` return_to ` — [` DockReturn `](#output-json-schema-type-dockreturn) (required in this object)
    - ` type ` — ` "window" ` (required in this object)

#### Output JSON Schema type SideHeightPolicy

` string `

enum: ` ["content", "fill"] `


#### Output JSON Schema type Size

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` height ` | ` number ` | Yes |  | format: ` "float" ` |
| ` width ` | ` number ` | Yes |  | format: ` "float" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Zone

` string `

Leading/trailing logical sides, mirrored by a host for RTL. There is no Top zone. enum: ` ["left", "right", "bottom", "floating", "window"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Availability": {
      "oneOf": [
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
    },
    "Column": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "width": {
          "format": "float",
          "type": "number"
        },
        "zone": {
          "$ref": "#/$defs/Zone"
        }
      },
      "required": [
        "id",
        "zone",
        "width"
      ],
      "type": "object"
    },
    "DockReturn": {
      "additionalProperties": false,
      "description": "Native return destinations never recursively contain another native host.",
      "properties": {
        "collapsed": {
          "type": "boolean"
        },
        "column": {
          "default": null,
          "type": [
            "string",
            "null"
          ]
        },
        "column_index": {
          "default": 0,
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "column_width": {
          "default": null,
          "format": "float",
          "type": [
            "number",
            "null"
          ]
        },
        "extent_priority": {
          "format": "uint16",
          "maximum": 65535,
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "join": {
          "anyOf": [
            {
              "$ref": "#/$defs/ReturnTab"
            },
            {
              "type": "null"
            }
          ],
          "default": null,
          "description": "Restore a former tab group when it still occupies the recorded dock.\nMissing/reparented groups use the nonrecursive dock fallback above."
        },
        "preferred_extent": {
          "format": "float",
          "type": [
            "number",
            "null"
          ]
        },
        "section": {
          "default": null,
          "type": [
            "string",
            "null"
          ]
        },
        "size": {
          "$ref": "#/$defs/Size"
        },
        "weight": {
          "default": 1.0,
          "format": "float",
          "type": "number"
        },
        "zone": {
          "$ref": "#/$defs/Zone"
        }
      },
      "required": [
        "zone",
        "index",
        "size",
        "collapsed",
        "section",
        "column",
        "column_index",
        "column_width",
        "weight",
        "join"
      ],
      "type": "object"
    },
    "EdgeRule": {
      "enum": [
        "none",
        "pin_outer"
      ],
      "type": "string"
    },
    "HeaderActionSpec": {
      "additionalProperties": false,
      "properties": {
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
        "label_key": {
          "type": "string"
        }
      },
      "required": [
        "id",
        "label_key",
        "icon"
      ],
      "type": "object"
    },
    "HostCapabilities": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max_native_hosts": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "native_windows": {
          "type": "boolean"
        },
        "persistence": {
          "type": "boolean"
        }
      },
      "required": [
        "native_windows",
        "persistence",
        "max_native_hosts"
      ],
      "type": "object"
    },
    "HostEffect": {
      "oneOf": [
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
    },
    "InteractionState": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "focused": {
          "type": [
            "string",
            "null"
          ]
        },
        "peek": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "focused",
        "peek"
      ],
      "type": "object"
    },
    "Layout": {
      "additionalProperties": false,
      "properties": {
        "columns": {
          "default": [],
          "description": "Outer-to-inner within each side, including retained dormant identities.",
          "items": {
            "$ref": "#/$defs/Column"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "instances": {
          "items": {
            "$ref": "#/$defs/PanelInstance"
          },
          "type": "array"
        },
        "sections": {
          "description": "Stable order, outermost first within each logical dock edge.",
          "items": {
            "$ref": "#/$defs/Section"
          },
          "type": "array"
        },
        "version": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "workspace": {
          "type": "string"
        }
      },
      "required": [
        "version",
        "workspace",
        "instances",
        "sections",
        "columns"
      ],
      "type": "object"
    },
    "LayoutReply": {
      "additionalProperties": false,
      "properties": {
        "api_version": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "availability": {
          "additionalProperties": {
            "$ref": "#/$defs/Availability"
          },
          "type": "object"
        },
        "capabilities": {
          "$ref": "#/$defs/HostCapabilities"
        },
        "effects": {
          "items": {
            "$ref": "#/$defs/HostEffect"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "interaction": {
          "$ref": "#/$defs/InteractionState"
        },
        "layout": {
          "$ref": "#/$defs/Layout"
        },
        "revision": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "api_version",
        "revision",
        "layout",
        "interaction",
        "effects",
        "capabilities",
        "availability"
      ],
      "type": "object"
    },
    "PanelFeatures": {
      "additionalProperties": false,
      "properties": {
        "closable": {
          "type": "boolean"
        },
        "collapse_keeps_bottom": {
          "default": false,
          "description": "Collapsed while floating, the header shows where the expanded panel's bottom edge is,\ninstead of where its top edge is. Expanding grows it upward again.",
          "type": "boolean"
        },
        "collapsible": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hot_closable": {
          "default": false,
          "type": "boolean"
        },
        "multi_instance": {
          "type": "boolean"
        },
        "popout": {
          "type": "boolean"
        },
        "tabbable": {
          "type": "boolean"
        }
      },
      "required": [
        "collapsible",
        "closable",
        "hot_closable",
        "popout",
        "tabbable",
        "multi_instance",
        "collapse_keeps_bottom"
      ],
      "type": "object"
    },
    "PanelInstance": {
      "additionalProperties": false,
      "properties": {
        "default_extent": {
          "description": "The side height this panel claimed as its registered default, not one a user set. While its\ngroup's stored `preferred_extent` still equals it, a different registered default may replace\nit; any other stored height is the user's. Absent in older records: their heights are the user's.",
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
        "kind": {
          "type": "string"
        },
        "memory": {
          "$ref": "#/$defs/PlacementMemory"
        },
        "requested_open": {
          "type": "boolean"
        }
      },
      "required": [
        "id",
        "kind",
        "requested_open",
        "memory"
      ],
      "type": "object"
    },
    "PanelSpec": {
      "additionalProperties": false,
      "description": "Immutable registration metadata. No callbacks, content state or model references.",
      "properties": {
        "allowed_zones": {
          "default": [
            "left",
            "right",
            "bottom",
            "floating",
            "window"
          ],
          "items": {
            "$ref": "#/$defs/Zone"
          },
          "type": "array",
          "uniqueItems": true
        },
        "bottom_always_open": {
          "default": false,
          "description": "A Bottom card that never collapses to its header, though its height may vary\n([`PanelRegistry::set_bottom_heights`]): its own controls raise and lower it.",
          "type": "boolean"
        },
        "default_size": {
          "$ref": "#/$defs/Size"
        },
        "default_zone": {
          "$ref": "#/$defs/Zone"
        },
        "edge_rule": {
          "$ref": "#/$defs/EdgeRule"
        },
        "features": {
          "$ref": "#/$defs/PanelFeatures",
          "default": {
            "closable": true,
            "collapse_keeps_bottom": false,
            "collapsible": true,
            "hot_closable": false,
            "multi_instance": false,
            "popout": true,
            "tabbable": true
          }
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fixed_bottom_height": {
          "default": null,
          "description": "A rigid, expanded Bottom row. Other zones retain their ordinary bounds\nand collapse capability. The declared height must satisfy those bounds.",
          "format": "float",
          "type": [
            "number",
            "null"
          ]
        },
        "header_actions": {
          "default": [],
          "items": {
            "$ref": "#/$defs/HeaderActionSpec"
          },
          "type": "array"
        },
        "icon": {
          "type": "string"
        },
        "kind": {
          "type": "string"
        },
        "max_size": {
          "$ref": "#/$defs/Size"
        },
        "min_size": {
          "$ref": "#/$defs/Size"
        },
        "side_height_policy": {
          "$ref": "#/$defs/SideHeightPolicy",
          "default": "content"
        },
        "surface": {
          "$ref": "#/$defs/PanelSurface"
        },
        "text_heavy": {
          "default": false,
          "type": "boolean"
        },
        "title_key": {
          "type": "string"
        }
      },
      "required": [
        "kind",
        "title_key",
        "icon",
        "allowed_zones",
        "default_zone",
        "min_size",
        "default_size",
        "max_size",
        "edge_rule",
        "surface",
        "features",
        "side_height_policy",
        "fixed_bottom_height",
        "bottom_always_open",
        "header_actions",
        "text_heavy"
      ],
      "type": "object"
    },
    "PanelSurface": {
      "enum": [
        "follow_zone",
        "opaque",
        "translucent"
      ],
      "type": "string"
    },
    "PlacementMemory": {
      "additionalProperties": false,
      "properties": {
        "collapsed": {
          "type": "boolean"
        },
        "column": {
          "default": null,
          "type": [
            "string",
            "null"
          ]
        },
        "column_index": {
          "default": 0,
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "column_width": {
          "default": null,
          "format": "float",
          "type": [
            "number",
            "null"
          ]
        },
        "extent_priority": {
          "format": "uint16",
          "maximum": 65535,
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "location": {
          "$ref": "#/$defs/SectionLocation"
        },
        "preferred_extent": {
          "format": "float",
          "type": [
            "number",
            "null"
          ]
        },
        "section": {
          "type": "string"
        },
        "section_index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "size": {
          "$ref": "#/$defs/Size"
        },
        "tab_index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "weight": {
          "default": 1.0,
          "format": "float",
          "type": "number"
        }
      },
      "required": [
        "section",
        "location",
        "section_index",
        "tab_index",
        "size",
        "collapsed",
        "column",
        "column_index",
        "column_width",
        "weight"
      ],
      "type": "object"
    },
    "Point": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "x": {
          "format": "float",
          "type": "number"
        },
        "y": {
          "format": "float",
          "type": "number"
        }
      },
      "required": [
        "x",
        "y"
      ],
      "type": "object"
    },
    "ReturnTab": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "section": {
          "type": "string"
        }
      },
      "required": [
        "section",
        "index"
      ],
      "type": "object"
    },
    "Section": {
      "additionalProperties": false,
      "properties": {
        "active": {
          "type": "string"
        },
        "collapsed": {
          "type": "boolean"
        },
        "column": {
          "default": null,
          "type": [
            "string",
            "null"
          ]
        },
        "extent_priority": {
          "format": "uint16",
          "maximum": 65535,
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "location": {
          "$ref": "#/$defs/SectionLocation"
        },
        "preferred_extent": {
          "description": "Explicit dock stack-axis request, independent of surplus proportions.",
          "format": "float",
          "type": [
            "number",
            "null"
          ]
        },
        "size": {
          "$ref": "#/$defs/Size",
          "description": "Desired outer dimensions; overflow resolution never modifies these."
        },
        "tabs": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "weight": {
          "default": 1.0,
          "description": "Saved expansion proportion. Collapse and transient allocation retain it.",
          "format": "float",
          "type": "number"
        }
      },
      "required": [
        "id",
        "location",
        "tabs",
        "active",
        "size",
        "collapsed",
        "column",
        "weight"
      ],
      "type": "object"
    },
    "SectionLocation": {
      "oneOf": [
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
    },
    "SideHeightPolicy": {
      "enum": [
        "content",
        "fill"
      ],
      "type": "string"
    },
    "Size": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "height": {
          "format": "float",
          "type": "number"
        },
        "width": {
          "format": "float",
          "type": "number"
        }
      },
      "required": [
        "width",
        "height"
      ],
      "type": "object"
    },
    "Zone": {
      "description": "Leading/trailing logical sides, mirrored by a host for RTL. There is no Top zone.",
      "enum": [
        "left",
        "right",
        "bottom",
        "floating",
        "window"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kinds": {
      "items": {
        "$ref": "#/$defs/PanelSpec"
      },
      "type": "array"
    },
    "state": {
      "$ref": "#/$defs/LayoutReply"
    }
  },
  "required": [
    "state",
    "kinds"
  ],
  "title": "ListReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
{}: committed state, active tabs, capabilities, availability and registered kinds
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "panel.list",
  "label": "List Panels",
  "panel": "",
  "params": "{}: committed state, active tabs, capabilities, availability and registered kinds",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | output: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | output: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
