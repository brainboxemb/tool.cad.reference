{
  "referenceBackend": "solidcraft",
  "referenceCategory": "route",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "route.edit",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/route.edit.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/route.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/route.edit.json)

## Input JSON Schema

Change a saved route: its name, its outside diameter, or its whole list of anchors. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` route ` | ` number \| string ` | Yes | A saved route, by id (a number) or name. |  |
| ` anchors ` | ` array \| null ` | No | The route's new anchors, replacing them all, in \`route.check\`'s form. Default: keep them. |  |
| ` name ` | ` string \| null ` | No | The route's new name; blank text keeps the name. | default: ` null ` |
| ` od ` | ` number \| null ` | No | The route's new outside diameter, in mm (above 0). \`null\` clears it; omit to keep it. | format: ` "double" ` |


### Structure: ` anchors `

- ` Array item ` — [` RouteAnchorParam `](#input-json-schema-type-routeanchorparam)

### Referenced types

#### Input JSON Schema type RouteAnchorParam

` object `

One anchor of a route: a point on a part, as Motion Trace's \`occurrence\` and \`point\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | ` number \| string ` \| ` array ` of (` integer `) | Yes | An occurrence or component id or name (0 or "root": root), or the full occurrence path (up to 64 ids; \[\] is root). When saving an anchor, the reference must resolve to one placement; use an occurrence id or full path to resolve ambiguity. An ad-hoc check uses the first placement. |  |
| ` point ` | ` array ` of (` number `) \| ` object ` | Yes | The traced point, in world coordinates (mm) where the parts are placed now: \[x, y, z\] or \{x, y, z\}, smaller than 1e7 mm from the origin. |  |
| ` radius ` | ` number \| null ` | No | The smallest bend radius this anchor's bend allows, in mm (above 0). A saved rounded corner needs its own radius. In an ad-hoc check, this defaults to the call's \`radius\`. | default: ` null `; format: ` "double" ` |
| ` round ` | ` boolean ` | No | Whether the cable may round past this corner at its radius, instead of passing through it. Only a corner between two spans can be rounded: the first and last anchors are the cable's ends. Default: the cable passes through. | default: ` false ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "RouteAnchorParam": {
      "additionalProperties": false,
      "description": "One anchor of a route: a point on a part, as Motion Trace's `occurrence` and `point`.",
      "properties": {
        "occurrence": {
          "anyOf": [
            {
              "type": [
                "number",
                "string"
              ]
            },
            {
              "items": {
                "minimum": 0,
                "type": "integer"
              },
              "maxItems": 64,
              "type": "array"
            }
          ],
          "description": "An occurrence or component id or name (0 or \"root\": root), or the full occurrence path (up to 64 ids; [] is root). When saving an anchor, the reference must resolve to one placement; use an occurrence id or full path to resolve ambiguity. An ad-hoc check uses the first placement."
        },
        "point": {
          "anyOf": [
            {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            {
              "properties": {
                "x": {
                  "type": "number"
                },
                "y": {
                  "type": "number"
                },
                "z": {
                  "type": "number"
                }
              },
              "required": [
                "x",
                "y",
                "z"
              ],
              "type": "object"
            }
          ],
          "description": "The traced point, in world coordinates (mm) where the parts are placed now: [x, y, z] or {x, y, z}, smaller than 1e7 mm from the origin."
        },
        "radius": {
          "default": null,
          "description": "The smallest bend radius this anchor's bend allows, in mm (above 0). A saved rounded\ncorner needs its own radius. In an ad-hoc check, this defaults to the call's `radius`.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "round": {
          "default": false,
          "description": "Whether the cable may round past this corner at its radius, instead of passing through\nit. Only a corner between two spans can be rounded: the first and last anchors are the\ncable's ends. Default: the cable passes through.",
          "type": "boolean"
        }
      },
      "required": [
        "occurrence",
        "point"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change a saved route: its name, its outside diameter, or its whole list of anchors. One\nundo step.",
  "properties": {
    "anchors": {
      "description": "The route's new anchors, replacing them all, in `route.check`'s form. Default: keep them.",
      "items": {
        "$ref": "#/$defs/RouteAnchorParam"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "The route's new name; blank text keeps the name.",
      "type": [
        "string",
        "null"
      ]
    },
    "od": {
      "description": "The route's new outside diameter, in mm (above 0). `null` clears it; omit to keep it.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "route": {
      "description": "A saved route, by id (a number) or name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "route"
  ],
  "title": "RouteEditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`route.edit\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The route's name. |  |
| ` route ` | ` integer ` | Yes | The route's id, unchanged by the edit. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `route.edit` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "The route's name.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "route": {
      "description": "The route's id, unchanged by the edit.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "route",
    "name"
  ],
  "title": "RouteEdited",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
route: id|name; anchors?: [{occurrence, point, radius?, round?}…] (replace them all, `route.create`'s form); name?; od? (null clears the diameter; omit to keep it) → route (unchanged), name. One undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "route.edit",
  "label": "Edit Cable Route",
  "panel": "",
  "params": "route: id|name; anchors?: [{occurrence, point, radius?, round?}…] (replace them all, `route.create`'s form); name?; od? (null clears the diameter; omit to keep it) → route (unchanged), name. One undo step",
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
| [0.61.0](../../0.61.0/commands/route.edit.md) | metadata changed | input: modified |
| 0.57.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
