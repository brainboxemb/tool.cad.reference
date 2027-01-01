{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.auto_center_mark.defaults",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.auto_center_mark.defaults.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.auto_center_mark.defaults.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.auto_center_mark.defaults.json)

Set Automatic Center Mark Defaults

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kinds ` | [` KindsParams `](#input-json-schema-type-kindsparams) \| ` null ` | No | The kinds the drawing's views follow when neither they nor a parent set their own. |  |
| ` new_views ` | ` boolean \| null ` | No | Whether new views start with automatic centre marks: a base view on, a view made from another as its parent has them. | default: ` null ` |


### Structure: ` kinds `

- ` anyOf 1 ` — [` KindsParams `](#input-json-schema-type-kindsparams)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type KindsParams

` object `

Which automatic centre marks and lines are drawn. One left out keeps its value.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axes ` | ` boolean \| null ` | No | Centre lines of round features seen from the side. | default: ` null ` |
| ` bolt_circles ` | ` boolean \| null ` | No | Circles through holes laid evenly round one circle. | default: ` null ` |
| ` holes ` | ` boolean \| null ` | No | Marks on round holes. | default: ` null ` |
| ` max_radius_mm ` | ` number \| null ` | No | The largest radius that gets a mark, in model millimetres; 0 for no upper limit. | default: ` null `; format: ` "double" ` |
| ` min_arc_deg ` | ` number \| null ` | No | The least angle an arc short of a whole circle covers to get a mark, in degrees; 360 for whole circles only. | default: ` null `; format: ` "double" ` |
| ` min_radius_mm ` | ` number \| null ` | No | The smallest radius that gets a mark, in model millimetres. | default: ` null `; format: ` "double" ` |
| ` patterns ` | ` boolean \| null ` | No | Centre lines through the rows and columns of holes laid out as a rectangular grid. | default: ` null ` |
| ` rounds ` | ` boolean \| null ` | No | Marks on other round edges: bosses, rims, fillets' arcs. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "KindsParams": {
      "additionalProperties": false,
      "description": "Which automatic centre marks and lines are drawn. One left out keeps its value.",
      "properties": {
        "axes": {
          "default": null,
          "description": "Centre lines of round features seen from the side.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "bolt_circles": {
          "default": null,
          "description": "Circles through holes laid evenly round one circle.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "holes": {
          "default": null,
          "description": "Marks on round holes.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "max_radius_mm": {
          "default": null,
          "description": "The largest radius that gets a mark, in model millimetres; 0 for no upper limit.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "min_arc_deg": {
          "default": null,
          "description": "The least angle an arc short of a whole circle covers to get a mark, in degrees; 360 for\nwhole circles only.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "min_radius_mm": {
          "default": null,
          "description": "The smallest radius that gets a mark, in model millimetres.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "patterns": {
          "default": null,
          "description": "Centre lines through the rows and columns of holes laid out as a rectangular grid.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "rounds": {
          "default": null,
          "description": "Marks on other round edges: bosses, rims, fillets' arcs.",
          "type": [
            "boolean",
            "null"
          ]
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "kinds": {
      "anyOf": [
        {
          "$ref": "#/$defs/KindsParams"
        },
        {
          "type": "null"
        }
      ],
      "description": "The kinds the drawing's views follow when neither they nor a parent set their own."
    },
    "new_views": {
      "default": null,
      "description": "Whether new views start with automatic centre marks: a base view on, a view made from\nanother as its parent has them.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "DefaultsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of (` string `) | Yes | The settings this call changed. |  |
| ` kinds ` | ` not specified ` | Yes | The kinds the drawing's views follow, as \`KindsParams\` names them, the largest radius absent for no upper limit. |  |
| ` new_views ` | ` boolean ` | Yes |  |  |
| ` own ` | ` boolean ` | Yes | Whether the drawing keeps a rule of its own; false: the default, saved as nothing. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` changed `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "changed": {
      "description": "The settings this call changed.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kinds": {
      "description": "The kinds the drawing's views follow, as `KindsParams` names them, the largest radius\nabsent for no upper limit."
    },
    "new_views": {
      "type": "boolean"
    },
    "own": {
      "description": "Whether the drawing keeps a rule of its own; false: the default, saved as nothing.",
      "type": "boolean"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "new_views",
    "kinds",
    "own",
    "changed"
  ],
  "title": "DefaultsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
new_views?: bool, whether new views start with automatic centre marks (a base view on, a view made from another as its parent has them); kinds?: as drawing.auto_center_mark.set's, the kinds a view follows when neither it nor a parent sets its own. Those left out keep their values → {new_views, kinds, own, changed}. One undo step; back at the default the drawing saves no rule.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.auto_center_mark.defaults",
  "label": "Set Automatic Center Mark Defaults",
  "panel": "",
  "params": "new_views?: bool, whether new views start with automatic centre marks (a base view on, a view made from another as its parent has them); kinds?: as drawing.auto_center_mark.set's, the kinds a view follows when neither it nor a parent sets its own. Those left out keep their values → {new_views, kinds, own, changed}. One undo step; back at the default the drawing saves no rule.",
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
| 0.75.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
