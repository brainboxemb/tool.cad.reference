{
  "referenceBackend": "solidcraft",
  "referenceCategory": "browser",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "browser.see_through",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/browser.see_through.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/browser.see_through.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/browser.see_through.json)

## Input JSON Schema

Draw bodies and placements see-through, or as opaque as their appearances say once all of them are see-through: the ones given, or the selection. The percentages are \`browser.opacity\`'s.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | [` OpacityBodies `](#input-json-schema-type-opacitybodies) | No |  |  |
| ` paths ` | [` PlacementPaths `](#input-json-schema-type-placementpaths) | No | Exact placements, each by its occurrence ids: each with everything in it. |  |


### Referenced types

#### Input JSON Schema type FoldPath

` array ` of (` integer `)

A placement, by the occurrence ids from the design down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type OpacityBodies

` array ` of (` string `)

Bodies, by name; a placed copy's name (\`KB (K:2)\`) is that copy alone. minItems: ` 1 `; maxItems: ` 10000 `

- ` Array item ` — ` string `: minLength: ` 1 `

#### Input JSON Schema type PlacementPaths

` array ` of ([` FoldPath `](#input-json-schema-type-foldpath))

Placements, each by the occurrence ids from the design down; each with its descendants. minItems: ` 1 `; maxItems: ` 10000 `

- ` Array item ` — [` FoldPath `](#input-json-schema-type-foldpath)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "FoldPath": {
      "description": "A placement, by the occurrence ids from the design down.",
      "items": {
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    },
    "OpacityBodies": {
      "description": "Bodies, by name; a placed copy's name (`KB (K:2)`) is that copy alone.",
      "items": {
        "minLength": 1,
        "type": "string"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    },
    "PlacementPaths": {
      "description": "Placements, each by the occurrence ids from the design down; each with its descendants.",
      "items": {
        "$ref": "#/$defs/FoldPath"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Draw bodies and placements see-through, or as opaque as their appearances say once all of them\nare see-through: the ones given, or the selection. The percentages are `browser.opacity`'s.",
  "properties": {
    "bodies": {
      "$ref": "#/$defs/OpacityBodies"
    },
    "paths": {
      "$ref": "#/$defs/PlacementPaths",
      "description": "Exact placements, each by its occurrence ids: each with everything in it."
    }
  },
  "title": "BrowserSeeThroughParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`browser.opacity\` and \`browser.see\_through\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` integer ` | Yes | How many bodies and placements it was asked for. | minimum: ` 0 `; format: ` "uint" ` |
| ` opacity ` | [` OpacityState `](#output-json-schema-type-opacitystate) | Yes | The bodies and placements below 100% now. |  |
| ` percent ` | ` integer ` | Yes | What was asked for. | minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type OpacityState

` object `

How opaque bodies and placements are drawn in the modelling view, where below 100%.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` object ` | No | Bodies by name: percent, 0 to 99. Present when there are any. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` placements ` | ` array ` of ([` PlacementOpacityState `](#output-json-schema-type-placementopacitystate)) | No | Placements, each with everything in it. Present when there are any. |  |


#### Output JSON Schema type PlacementOpacityState

` object `

One placement drawn below 100% opacity.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` array ` of (` integer `) | Yes | Its occurrence path. |  |
| ` percent ` | ` integer ` | Yes | Percent, 0 to 99. | minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "OpacityState": {
      "description": "How opaque bodies and placements are drawn in the modelling view, where below 100%.",
      "properties": {
        "bodies": {
          "additionalProperties": {
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "description": "Bodies by name: percent, 0 to 99. Present when there are any.",
          "type": "object"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "placements": {
          "description": "Placements, each with everything in it. Present when there are any.",
          "items": {
            "$ref": "#/$defs/PlacementOpacityState"
          },
          "type": "array"
        }
      },
      "type": "object"
    },
    "PlacementOpacityState": {
      "description": "One placement drawn below 100% opacity.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "description": "Its occurrence path.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "percent": {
          "description": "Percent, 0 to 99.",
          "format": "uint8",
          "maximum": 255,
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "path",
        "percent"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `browser.opacity` and `browser.see_through` return.",
  "properties": {
    "changed": {
      "description": "How many bodies and placements it was asked for.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "opacity": {
      "$ref": "#/$defs/OpacityState",
      "description": "The bodies and placements below 100% now."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "percent": {
      "description": "What was asked for.",
      "format": "uint8",
      "maximum": 255,
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "percent",
    "changed",
    "opacity"
  ],
  "title": "BrowserOpacityResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies?: [body names] and/or paths?: [[occurrence ids]]; without either, the selection: the selected components' placements and the selected bodies, also those of the selected faces, edges and vertices (nothing selected is an error). Draws what is opaque of them at 40%, as browser.opacity does; when all of them are see-through already, puts them back to 100%, with the placements above that made them so. → percent: what was set, 40 or 100; changed: how many bodies and placements it was set for
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "style_translucent",
  "id": "browser.see_through",
  "label": "Toggle See-Through",
  "panel": "",
  "params": "bodies?: [body names] and/or paths?: [[occurrence ids]]; without either, the selection: the selected components' placements and the selected bodies, also those of the selected faces, edges and vertices (nothing selected is an error). Draws what is opaque of them at 40%, as browser.opacity does; when all of them are see-through already, puts them back to 100%, with the placements above that made them so. → percent: what was set, 40 or 100; changed: how many bodies and placements it was set for",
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
| 0.79.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
