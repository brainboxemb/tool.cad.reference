{
  "referenceBackend": "solidcraft",
  "referenceCategory": "route",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "route.create",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/route.create.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/route.create.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/route.create.json)

## Input JSON Schema

Make a saved cable route from anchors in \`route.check\`'s form. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchors ` | ` array ` of ([` RouteAnchorParam `](#input-json-schema-type-routeanchorparam)) | Yes | The route's anchors, in order along it: 2 to 64, as \`route.check\` takes them. Each is resolved to the part as shown and kept in that part's local coordinates. A shorthand occurrence with multiple placements requires its full occurrence path. |  |
| ` name ` | ` string \| null ` | No | The route's name. Default: "Route" and the first number no route's name has. | default: ` null ` |
| ` od ` | ` number \| null ` | No | The cable's outside diameter, in mm (above 0). Default: none. | default: ` null `; format: ` "double" ` |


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
  "description": "Make a saved cable route from anchors in `route.check`'s form. One undo step.",
  "properties": {
    "anchors": {
      "description": "The route's anchors, in order along it: 2 to 64, as `route.check` takes them. Each is\nresolved to the part as shown and kept in that part's local coordinates. A shorthand\noccurrence with multiple placements requires its full occurrence path.",
      "items": {
        "$ref": "#/$defs/RouteAnchorParam"
      },
      "type": "array"
    },
    "name": {
      "default": null,
      "description": "The route's name. Default: \"Route\" and the first number no route's name has.",
      "type": [
        "string",
        "null"
      ]
    },
    "od": {
      "default": null,
      "description": "The cable's outside diameter, in mm (above 0). Default: none.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "anchors"
  ],
  "title": "RouteCreateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`route.create\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchors ` | ` integer ` | Yes | How many anchors the route lists. | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes | The new route's name. |  |
| ` route ` | ` integer ` | Yes | The new route's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `route.create` returns.",
  "properties": {
    "anchors": {
      "description": "How many anchors the route lists.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "The new route's name.",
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
      "description": "The new route's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "route",
    "name",
    "anchors"
  ],
  "title": "RouteCreated",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
anchors: [{occurrence: id|name or occurrence path, point: [x,y,z] world point on it, radius?: mm, round?: true}…] (2…64, in order along the route, as `route.check` takes them); name? (default: Route and the first number no route has); od?: the cable's outside diameter (mm, above 0) → route (its id), name, anchors. Each anchor is resolved to the part as shown and kept in that part's local coordinates. A component name must select one placement. If an occurrence has several parent placements, give the full occurrence path. A rounded corner needs its own `radius`. A part under a linked source also keeps the source's fingerprint, so a re-sourced link breaks the anchor instead of silently moving the point. One undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "trace",
  "id": "route.create",
  "label": "New Cable Route",
  "panel": "",
  "params": "anchors: [{occurrence: id|name or occurrence path, point: [x,y,z] world point on it, radius?: mm, round?: true}…] (2…64, in order along the route, as `route.check` takes them); name? (default: Route and the first number no route has); od?: the cable's outside diameter (mm, above 0) → route (its id), name, anchors. Each anchor is resolved to the part as shown and kept in that part's local coordinates. A component name must select one placement. If an occurrence has several parent placements, give the full occurrence path. A rounded corner needs its own `radius`. A part under a linked source also keeps the source's fingerprint, so a re-sourced link breaks the anchor instead of silently moving the point. One undo step",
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
| [0.61.0](../../0.61.0/commands/route.create.md) | metadata changed | input: modified |
| 0.57.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
