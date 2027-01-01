{
  "referenceBackend": "solidcraft",
  "referenceCategory": "route",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "route.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/route.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/route.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/route.list.json)

## Input JSON Schema

List the saved routes. Takes an empty object.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the saved routes. Takes an empty object.",
  "title": "RouteListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`route.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` routes ` | ` array ` of ([` RouteShown `](#output-json-schema-type-routeshown)) | Yes | The design's routes. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` routes `

- ` Array item ` — [` RouteShown `](#output-json-schema-type-routeshown)

### Referenced types

#### Output JSON Schema type RouteAcceptedListed

` object `

An accepted installation, as \`route.list\` reads it back.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` length_mm ` | ` number ` | Yes | Its whole length, in mm. | format: ` "double" ` |
| ` spans ` | ` integer ` | Yes | How many spans its centreline lists. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RouteAnchorBroken

` "path" ` \| ` "point" ` \| ` "component" ` \| ` "source" `

Why a saved route's anchor is broken.

- ` oneOf 1 ` — ` "path" `: The occurrence path no longer resolves: an instance on it is gone, suppressed, or no longer under the one before it.
- ` oneOf 2 ` — ` "point" `: The anchor does not have a finite world point.
- ` oneOf 3 ` — ` "component" `: The path now places a different component than the anchor was made on: the part was replaced.
- ` oneOf 4 ` — ` "source" `: The linked source under the anchor changed: the part was re-sourced. Re-attach the anchor to accept the new source.

#### Output JSON Schema type RouteAnchorShown

` object ` \| ` object `

One anchor of a listed route: where it sits now, or why it cannot be read.

- ` oneOf 1 ` — ` object `: The anchor resolves: the occurrence it sits on, by name, and its world point.
    - ` anchor ` — ` integer ` (required in this object): The anchor's place in the route's list (0 first). minimum: ` 0 `; format: ` "uint" `
    - ` at ` — ` array ` of (` number `) (required in this object): The anchor's world point, in mm, at the shown placement. Pass this as \`point\`. minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` direction ` — ` array \| null ` (required in this object): The cable's direction at the anchor, as a world direction at the shown placement, or \`null\`: none was given. Pass this as \`direction\`. minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` normal ` — ` array \| null ` (required in this object): A flat cable's face normal at the anchor, as a world direction at the shown placement, or \`null\`: none was given. Pass this as \`normal\`. minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` occurrence ` — ` string ` (required in this object): The occurrence the anchor sits on, by name ("root" for the root).
    - ` path ` — ` array ` of (` integer `) (required in this object): The exact occurrence path from the root (empty for the root itself). Pass this as \`occurrence\` when creating or editing a route from these anchors.
        - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `
    - ` radius ` — ` number \| null ` (required in this object): The anchor's own bend radius in mm, or \`null\` if none was given. format: ` "double" `
    - ` round ` — ` boolean ` (required in this object): Whether the cable may round past this corner instead of passing through it.
    - ` slides ` — ` boolean ` (required in this object): Whether the cable slides through the anchor instead of being tied there.
    - ` state ` — ` "at" ` (required in this object)
- ` oneOf 2 ` — ` object `: The anchor is broken: its part was deleted, suppressed, reparented or replaced, or the linked source under it was re-read. The route keeps it until it is re-attached.
    - ` anchor ` — ` integer ` (required in this object): The anchor's place in the route's list (0 first). minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` reason ` — [` RouteAnchorBroken `](#output-json-schema-type-routeanchorbroken) (required in this object)
    - ` state ` — ` "broken" ` (required in this object)

#### Output JSON Schema type RouteSectionParam

` object `

A cable's cross-section that is not round.

- ` oneOf 1 ` — ` object `: A flat cable (a ribbon): \`width\` across its face and \`thickness\` through it, in mm, each above 0, the width at least the thickness. It bends over its face; \`route.check\` flags a bend in its own plane (edgewise) and reports its twist.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "ribbon" ` (required in this object)
    - ` thickness ` — ` number ` (required in this object): Through it, mm. format: ` "double" `
    - ` width ` — ` number ` (required in this object): Across its face, mm. format: ` "double" `

#### Output JSON Schema type RouteShown

` object `

One listed route.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` accepted ` | [` RouteAcceptedListed `](#output-json-schema-type-routeacceptedlisted) \| ` null ` | Yes | The installation the user accepted, or \`null\`: none was (the solve starts cold). |  |
| ` anchors ` | ` array ` of ([` RouteAnchorShown `](#output-json-schema-type-routeanchorshown)) | Yes | The route's anchors, in order, each with where it sits or why it cannot be read. |  |
| ` lengths ` | ` array \| null ` | Yes | The cable's length on each span, in mm, or \`null\`: the route is a path. |  |
| ` name ` | ` string ` | Yes | The route's name. |  |
| ` od ` | ` number \| null ` | Yes | The route's outside diameter, in mm, or \`null\`: none was given. | format: ` "double" ` |
| ` route ` | ` integer ` | Yes | The route's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` section ` | [` RouteSectionParam `](#output-json-schema-type-routesectionparam) \| ` null ` | Yes | The cable's cross-section when it is flat, or \`null\`: a round cable of \`od\`. |  |
| ` support ` | [` RouteSupportShown `](#output-json-schema-type-routesupportshown) \| ` null ` | Yes | The route's rounded-edge support: where it sits now, or why it cannot be read. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RouteSupportShown

` object ` \| ` object `

A listed route's rounded-edge support: where it sits now, or why it cannot be read.

- ` oneOf 1 ` — ` object `: The support resolves: the occurrence it sits on, by name, the corner's world point and directions at the shown placement, and its rounding.
    - ` along ` — ` array ` of (` number `) (required in this object): Across the edge from the support towards the far side, as a world direction at the shown placement. Pass this as \`along\`. minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` at ` — ` array ` of (` number `) (required in this object): The corner's world point, in mm, at the shown placement. Pass this as \`point\`. minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` normal ` — ` array ` of (` number `) (required in this object): Out of the support face, as a world direction at the shown placement. Pass this as \`normal\`. minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` occurrence ` — ` string ` (required in this object): The occurrence the support sits on, by name ("root" for the root).
    - ` path ` — ` array ` of (` integer `) (required in this object): The exact occurrence path from the root (empty for the root itself). Pass this as \`occurrence\` when giving the support again.
        - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `
    - ` radius ` — ` number ` (required in this object): The corner's rounding, in mm. format: ` "double" `
    - ` state ` — ` "at" ` (required in this object)
- ` oneOf 2 ` — ` object `: The support is broken: its part was deleted, suppressed, reparented or replaced, or the linked source under it was re-read. The route keeps it until it is re-attached.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` reason ` — [` RouteAnchorBroken `](#output-json-schema-type-routeanchorbroken) (required in this object)
    - ` state ` — ` "broken" ` (required in this object)

### Exact Output JSON Schema

```json
{
  "$defs": {
    "RouteAcceptedListed": {
      "description": "An accepted installation, as `route.list` reads it back.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "length_mm": {
          "description": "Its whole length, in mm.",
          "format": "double",
          "type": "number"
        },
        "spans": {
          "description": "How many spans its centreline lists.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "spans",
        "length_mm"
      ],
      "type": "object"
    },
    "RouteAnchorBroken": {
      "description": "Why a saved route's anchor is broken.",
      "oneOf": [
        {
          "const": "path",
          "description": "The occurrence path no longer resolves: an instance on it is gone, suppressed, or no\nlonger under the one before it.",
          "type": "string"
        },
        {
          "const": "point",
          "description": "The anchor does not have a finite world point.",
          "type": "string"
        },
        {
          "const": "component",
          "description": "The path now places a different component than the anchor was made on: the part was\nreplaced.",
          "type": "string"
        },
        {
          "const": "source",
          "description": "The linked source under the anchor changed: the part was re-sourced. Re-attach the\nanchor to accept the new source.",
          "type": "string"
        }
      ]
    },
    "RouteAnchorShown": {
      "description": "One anchor of a listed route: where it sits now, or why it cannot be read.",
      "oneOf": [
        {
          "description": "The anchor resolves: the occurrence it sits on, by name, and its world point.",
          "properties": {
            "anchor": {
              "description": "The anchor's place in the route's list (0 first).",
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "at": {
              "description": "The anchor's world point, in mm, at the shown placement. Pass this as `point`.",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "direction": {
              "description": "The cable's direction at the anchor, as a world direction at the shown placement,\nor `null`: none was given. Pass this as `direction`.",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": [
                "array",
                "null"
              ]
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "normal": {
              "description": "A flat cable's face normal at the anchor, as a world direction at the shown\nplacement, or `null`: none was given. Pass this as `normal`.",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": [
                "array",
                "null"
              ]
            },
            "occurrence": {
              "description": "The occurrence the anchor sits on, by name (\"root\" for the root).",
              "type": "string"
            },
            "path": {
              "description": "The exact occurrence path from the root (empty for the root itself). Pass this as\n`occurrence` when creating or editing a route from these anchors.",
              "items": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              },
              "type": "array"
            },
            "radius": {
              "description": "The anchor's own bend radius in mm, or `null` if none was given.",
              "format": "double",
              "type": [
                "number",
                "null"
              ]
            },
            "round": {
              "description": "Whether the cable may round past this corner instead of passing through it.",
              "type": "boolean"
            },
            "slides": {
              "description": "Whether the cable slides through the anchor instead of being tied there.",
              "type": "boolean"
            },
            "state": {
              "const": "at",
              "type": "string"
            }
          },
          "required": [
            "state",
            "anchor",
            "occurrence",
            "path",
            "at",
            "radius",
            "round",
            "direction",
            "slides",
            "normal"
          ],
          "type": "object"
        },
        {
          "description": "The anchor is broken: its part was deleted, suppressed, reparented or replaced, or the\nlinked source under it was re-read. The route keeps it until it is re-attached.",
          "properties": {
            "anchor": {
              "description": "The anchor's place in the route's list (0 first).",
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "reason": {
              "$ref": "#/$defs/RouteAnchorBroken"
            },
            "state": {
              "const": "broken",
              "type": "string"
            }
          },
          "required": [
            "state",
            "anchor",
            "reason"
          ],
          "type": "object"
        }
      ]
    },
    "RouteSectionParam": {
      "description": "A cable's cross-section that is not round.",
      "oneOf": [
        {
          "description": "A flat cable (a ribbon): `width` across its face and `thickness` through it, in mm,\neach above 0, the width at least the thickness. It bends over its face; `route.check`\nflags a bend in its own plane (edgewise) and reports its twist.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "ribbon",
              "type": "string"
            },
            "thickness": {
              "description": "Through it, mm.",
              "format": "double",
              "type": "number"
            },
            "width": {
              "description": "Across its face, mm.",
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "kind",
            "width",
            "thickness"
          ],
          "type": "object"
        }
      ]
    },
    "RouteShown": {
      "description": "One listed route.",
      "properties": {
        "accepted": {
          "anyOf": [
            {
              "$ref": "#/$defs/RouteAcceptedListed"
            },
            {
              "type": "null"
            }
          ],
          "description": "The installation the user accepted, or `null`: none was (the solve starts cold)."
        },
        "anchors": {
          "description": "The route's anchors, in order, each with where it sits or why it cannot be read.",
          "items": {
            "$ref": "#/$defs/RouteAnchorShown"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "lengths": {
          "description": "The cable's length on each span, in mm, or `null`: the route is a path.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "name": {
          "description": "The route's name.",
          "type": "string"
        },
        "od": {
          "description": "The route's outside diameter, in mm, or `null`: none was given.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "route": {
          "description": "The route's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "section": {
          "anyOf": [
            {
              "$ref": "#/$defs/RouteSectionParam"
            },
            {
              "type": "null"
            }
          ],
          "description": "The cable's cross-section when it is flat, or `null`: a round cable of `od`."
        },
        "support": {
          "anyOf": [
            {
              "$ref": "#/$defs/RouteSupportShown"
            },
            {
              "type": "null"
            }
          ],
          "description": "The route's rounded-edge support: where it sits now, or why it cannot be read."
        }
      },
      "required": [
        "route",
        "name",
        "od",
        "anchors",
        "lengths",
        "section",
        "support",
        "accepted"
      ],
      "type": "object"
    },
    "RouteSupportShown": {
      "description": "A listed route's rounded-edge support: where it sits now, or why it cannot be read.",
      "oneOf": [
        {
          "description": "The support resolves: the occurrence it sits on, by name, the corner's world point\nand directions at the shown placement, and its rounding.",
          "properties": {
            "along": {
              "description": "Across the edge from the support towards the far side, as a world direction at\nthe shown placement. Pass this as `along`.",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "at": {
              "description": "The corner's world point, in mm, at the shown placement. Pass this as `point`.",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "normal": {
              "description": "Out of the support face, as a world direction at the shown placement. Pass this\nas `normal`.",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "occurrence": {
              "description": "The occurrence the support sits on, by name (\"root\" for the root).",
              "type": "string"
            },
            "path": {
              "description": "The exact occurrence path from the root (empty for the root itself). Pass this as\n`occurrence` when giving the support again.",
              "items": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              },
              "type": "array"
            },
            "radius": {
              "description": "The corner's rounding, in mm.",
              "format": "double",
              "type": "number"
            },
            "state": {
              "const": "at",
              "type": "string"
            }
          },
          "required": [
            "state",
            "occurrence",
            "path",
            "at",
            "along",
            "normal",
            "radius"
          ],
          "type": "object"
        },
        {
          "description": "The support is broken: its part was deleted, suppressed, reparented or replaced, or\nthe linked source under it was re-read. The route keeps it until it is re-attached.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "reason": {
              "$ref": "#/$defs/RouteAnchorBroken"
            },
            "state": {
              "const": "broken",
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `route.list` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "routes": {
      "description": "The design's routes.",
      "items": {
        "$ref": "#/$defs/RouteShown"
      },
      "type": "array"
    }
  },
  "required": [
    "routes"
  ],
  "title": "RouteListed",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ routes: [{route, name, od?, section?, anchors: [{state: at, anchor, occurrence: name, path, at: [x,y,z] world, radius?, round, direction?, slides, normal?} | {state: broken, anchor, reason: path|point|component|source}], support?: {state: at, occurrence, path, at, along, normal, radius} | {state: broken, reason}}]: every saved route, each anchor where it sits now or why it cannot be read, and its rounded support where it sits. Use `path` as `occurrence` and `at` as `point` when reusing a listed anchor. Read-only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "route.list",
  "label": "List Cable Routes",
  "panel": "",
  "params": "→ routes: [{route, name, od?, section?, anchors: [{state: at, anchor, occurrence: name, path, at: [x,y,z] world, radius?, round, direction?, slides, normal?} | {state: broken, anchor, reason: path|point|component|source}], support?: {state: at, occurrence, path, at, along, normal, radius} | {state: broken, reason}}]: every saved route, each anchor where it sits now or why it cannot be read, and its rounded support where it sits. Use `path` as `occurrence` and `at` as `point` when reusing a listed anchor. Read-only",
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
| 0.79.0 (current) | metadata changed | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | metadata changed | output: modified |
| 0.57.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
