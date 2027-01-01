{
  "referenceBackend": "solidcraft",
  "referenceCategory": "browser",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "browser.opacity",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/browser.opacity.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/browser.opacity.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/browser.opacity.json)

## Input JSON Schema

Set how opaque bodies and placements are drawn in the modelling view, apart from their appearances, which stay as they are: give \`bodies\`, \`paths\` or both. A body's percentage, those of the placements above it and its appearance's opacity multiply; 100 clears the target's own. Renders and exports don't use it. Saved with the design and undone like any other change.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` percent ` | [` OpacityPercent `](#input-json-schema-type-opacitypercent) | Yes |  |  |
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

#### Input JSON Schema type OpacityPercent

` integer `

0 (not drawn) to 100 (as the appearance says), a whole number. minimum: ` 0 `; maximum: ` 100 `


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
    "OpacityPercent": {
      "description": "0 (not drawn) to 100 (as the appearance says), a whole number.",
      "maximum": 100,
      "minimum": 0,
      "type": "integer"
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
  "description": "Set how opaque bodies and placements are drawn in the modelling view, apart from their\nappearances, which stay as they are: give `bodies`, `paths` or both. A body's percentage,\nthose of the placements above it and its appearance's opacity multiply; 100 clears the\ntarget's own. Renders and exports don't use it. Saved with the design and undone like any\nother change.",
  "properties": {
    "bodies": {
      "$ref": "#/$defs/OpacityBodies"
    },
    "paths": {
      "$ref": "#/$defs/PlacementPaths",
      "description": "Exact placements, each by its occurrence ids: each with everything in it."
    },
    "percent": {
      "$ref": "#/$defs/OpacityPercent"
    }
  },
  "required": [
    "percent"
  ],
  "title": "BrowserOpacityParams",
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
percent: 0..100 (a whole number; 0 is not drawn, 100 is as the appearance says); bodies?: [body names] and/or paths?: [[occurrence ids]] (exact placements, each with everything in it). How opaque they are drawn in the modelling view: their appearances stay as they are, and renders and exports don't use it. A body's percentage, those of the placements above it and its appearance's opacity multiply. Saved with the design and undone like browser.visibility
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "style_translucent",
  "id": "browser.opacity",
  "label": "Opacity",
  "panel": "",
  "params": "percent: 0..100 (a whole number; 0 is not drawn, 100 is as the appearance says); bodies?: [body names] and/or paths?: [[occurrence ids]] (exact placements, each with everything in it). How opaque they are drawn in the modelling view: their appearances stay as they are, and renders and exports don't use it. A body's percentage, those of the placements above it and its appearance's opacity multiply. Saved with the design and undone like browser.visibility",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
