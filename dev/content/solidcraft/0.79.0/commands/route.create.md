{
  "referenceBackend": "solidcraft",
  "referenceCategory": "route",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "route.create",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/route.create.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/route.create.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/route.create.json)

## Input JSON Schema

Make a saved cable route from anchors in \`route.check\`'s form. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchors ` | ` array ` of ([` RouteAnchorParam `](#input-json-schema-type-routeanchorparam)) | Yes | The route's anchors, in order along it: 2 to 64, as \`route.check\` takes them. Each is resolved to the part as shown and kept in that part's local coordinates. A shorthand occurrence with multiple placements requires its full occurrence path. |  |
| ` cut_length ` | ` number \| null ` | No | The length the cable is cut to, in mm: shared out over the spans as laid at the pose shown (each its anchors' distance, and the spare in proportion to those distances), and saved as \`lengths\`. Give this or \`lengths\`, not both. | default: ` null `; format: ` "double" ` |
| ` guide ` | [` RouteGuideParam `](#input-json-schema-type-routeguideparam) \| ` null ` | No | The rounded-edge support the cable is installed against: the guide \`route.check\` reads, \`\{occurrence, point, along, normal, radius\}\`. Solving, \`route.accept\` and the Cable body keep the cable around the corner as the parts move — pushed, never pulled. Needs \`od\` and \`lengths\` or \`cut\_length\`. Not with a ribbon \`section\`. Default: none. |  |
| ` lengths ` | ` array \| null ` | No | The cable's length on each span, in mm: one a span, each at least its anchors' distance. With it, \`route.check\` solves the shape the cable takes. Give this or \`cut\_length\`, not both. Default: none (the route is a path). | default: ` null ` |
| ` name ` | ` string \| null ` | No | The route's name. Default: "Route" and the first number no route's name has. | default: ` null ` |
| ` od ` | ` number \| null ` | No | The cable's outside diameter, in mm (above 0). Default: none. | default: ` null `; format: ` "double" ` |
| ` section ` | [` RouteSectionParam `](#input-json-schema-type-routesectionparam) \| ` null ` | No | The cable's cross-section when it is flat: \`\{kind: "ribbon", width, thickness\}\` (mm). A ribbon route has no \`od\` and no lengths (a flat cable of set lengths is not solved yet); its anchors' \`normal\`s hold its face. Default: none (a round cable of \`od\`). | default: ` null ` |


### Structure: ` anchors `

- ` Array item ` — [` RouteAnchorParam `](#input-json-schema-type-routeanchorparam)

### Structure: ` guide `

- ` anyOf 1 ` — [` RouteGuideParam `](#input-json-schema-type-routeguideparam)
- ` anyOf 2 ` — ` null `

### Structure: ` lengths `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` section `

- ` anyOf 1 ` — [` RouteSectionParam `](#input-json-schema-type-routesectionparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type RouteAnchorParam

` object `

One anchor of a route: a point on a part, as Motion Trace's \`occurrence\` and \`point\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | ` number \| string ` \| ` array ` of (` integer `) | Yes | An occurrence or component id or name (0 or "root": root), or the full occurrence path (up to 64 ids; \[\] is root). When saving an anchor, the reference must resolve to one placement; use an occurrence id or full path to resolve ambiguity. An ad-hoc check uses the first placement. |  |
| ` point ` | ` array ` of (` number `) \| ` object ` | Yes | The traced point, in world coordinates (mm) where the parts are placed now: \[x, y, z\] or \{x, y, z\}, smaller than 1e7 mm from the origin. |  |
| ` direction ` | ` array \| null ` | No | The direction the cable must have at this anchor, travelling from the route's first anchor towards its last (a clip's or gland's axis), as a world direction where the anchor's point is read (\`route.create\` and \`route.edit\`: as shown; \`route.check\`: where the parts are placed, as Motion Trace reads the point); any length above 0. It turns with the part. Read only for a route with \`lengths\`. Default: the cable takes whatever direction bends it least. | default: ` null `; minItems: ` 3 `; maxItems: ` 3 ` |
| ` normal ` | ` array \| null ` | No | A flat cable's face normal at this anchor, as a world direction where the anchor's point is read, any length above 0 and not along the route there. It turns with the part. Read only on a saved route with a ribbon \`section\`: the ribbon's face looks this way here, and twists evenly to the next anchor that holds it. Default: held elsewhere (a rounded corner without one lies flat around its bend). | default: ` null `; minItems: ` 3 `; maxItems: ` 3 ` |
| ` radius ` | ` number \| null ` | No | The smallest bend radius this anchor's bend allows, in mm (above 0). A saved rounded corner needs its own radius. In an ad-hoc check, this defaults to the call's \`radius\`. | default: ` null `; format: ` "double" ` |
| ` round ` | ` boolean ` | No | Whether the cable may round past this corner at its radius, instead of passing through it. Only a corner between two spans can be rounded: the first and last anchors are the cable's ends. Default: the cable passes through. | default: ` false ` |
| ` slides ` | ` boolean ` | No | Whether the cable slides through this anchor (a ring or guide) instead of being tied there, so length can move between the spans on either side. Only a corner between two spans can slide. Read only for a route with \`lengths\`. Default: tied. | default: ` false ` |


#### Input JSON Schema type RouteGuideParam

` object `

A support face meeting a perpendicular face at a rounded edge. The guide extends indefinitely along the edge (\`along\` × \`normal\`), not just across the part's width.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` along ` | ` array ` of (` number `) | Yes | A nonzero world direction \`\[x, y, z\]\` in the support face, perpendicular to \`normal\`. Points across the edge from the support towards the far side, not along the edge. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` normal ` | ` array ` of (` number `) | Yes | The support face's outward normal towards the cable, a nonzero world direction \`\[x, y, z\]\`. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` occurrence ` | ` number \| string ` \| ` array ` of (` integer `) | Yes | The part the point is on: an occurrence's id (a number) or name (0 or "root": the root), at its first placement, or an occurrence path of ids (one instance inside sub-assemblies, at most 64). |  |
| ` point ` | ` array ` of (` number `) \| ` object ` | Yes | A world point in mm on the edge where the faces would meet before rounding. |  |
| ` radius ` | ` number ` | Yes | The guide's fillet radius in mm, not a minimum bend radius for the cable. At contact on the round, the centreline is this radius plus half the cable's \`od\` from its axis. | maximum: ` 1000000.0 `; exclusiveMinimum: ` 0 ` |


#### Input JSON Schema type RouteSectionParam

` object `

A cable's cross-section that is not round.

- ` oneOf 1 ` — ` object `: A flat cable (a ribbon): \`width\` across its face and \`thickness\` through it, in mm, each above 0, the width at least the thickness. It bends over its face; \`route.check\` flags a bend in its own plane (edgewise) and reports its twist.
    - ` kind ` — ` "ribbon" ` (required in this object)
    - ` thickness ` — ` number ` (required in this object): Through it, mm. format: ` "double" `
    - ` width ` — ` number ` (required in this object): Across its face, mm. format: ` "double" `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "RouteAnchorParam": {
      "additionalProperties": false,
      "description": "One anchor of a route: a point on a part, as Motion Trace's `occurrence` and `point`.",
      "properties": {
        "direction": {
          "default": null,
          "description": "The direction the cable must have at this anchor, travelling from the route's first\nanchor towards its last (a clip's or gland's axis), as a world direction where the\nanchor's point is read (`route.create` and `route.edit`: as shown; `route.check`: where\nthe parts are placed, as Motion Trace reads the point); any length above 0. It turns\nwith the part. Read only for a route with\n`lengths`. Default: the cable takes whatever direction bends it least.",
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
        "normal": {
          "default": null,
          "description": "A flat cable's face normal at this anchor, as a world direction where the anchor's point\nis read, any length above 0 and not along the route there. It turns with the part. Read\nonly on a saved route with a ribbon `section`: the ribbon's face looks this way here, and\ntwists evenly to the next anchor that holds it. Default: held elsewhere (a rounded corner\nwithout one lies flat around its bend).",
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
        },
        "slides": {
          "default": false,
          "description": "Whether the cable slides through this anchor (a ring or guide) instead of being tied\nthere, so length can move between the spans on either side. Only a corner between two\nspans can slide. Read only for a route with `lengths`. Default: tied.",
          "type": "boolean"
        }
      },
      "required": [
        "occurrence",
        "point"
      ],
      "type": "object"
    },
    "RouteGuideParam": {
      "additionalProperties": false,
      "description": "A support face meeting a perpendicular face at a rounded edge. The guide extends\nindefinitely along the edge (`along` × `normal`), not just across the part's width.",
      "properties": {
        "along": {
          "description": "A nonzero world direction `[x, y, z]` in the support face, perpendicular to `normal`.\nPoints across the edge from the support towards the far side, not along the edge.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "normal": {
          "description": "The support face's outward normal towards the cable, a nonzero world direction `[x, y, z]`.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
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
          "description": "The part the point is on: an occurrence's id (a number) or name (0 or \"root\": the root), at its first placement, or an occurrence path of ids (one instance inside sub-assemblies, at most 64)."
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
          "description": "A world point in mm on the edge where the faces would meet before rounding."
        },
        "radius": {
          "description": "The guide's fillet radius in mm, not a minimum bend radius for the cable. At contact\non the round, the centreline is this radius plus half the cable's `od` from its axis.",
          "exclusiveMinimum": 0,
          "maximum": 1000000.0,
          "type": "number"
        }
      },
      "required": [
        "occurrence",
        "point",
        "along",
        "normal",
        "radius"
      ],
      "type": "object"
    },
    "RouteSectionParam": {
      "description": "A cable's cross-section that is not round.",
      "oneOf": [
        {
          "description": "A flat cable (a ribbon): `width` across its face and `thickness` through it, in mm,\neach above 0, the width at least the thickness. It bends over its face; `route.check`\nflags a bend in its own plane (edgewise) and reports its twist.",
          "properties": {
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
    "cut_length": {
      "default": null,
      "description": "The length the cable is cut to, in mm: shared out over the spans as laid at the pose\nshown (each its anchors' distance, and the spare in proportion to those distances), and\nsaved as `lengths`. Give this or `lengths`, not both.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "guide": {
      "anyOf": [
        {
          "$ref": "#/$defs/RouteGuideParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "The rounded-edge support the cable is installed against: the guide `route.check`\nreads, `{occurrence, point, along, normal, radius}`. Solving, `route.accept` and the\nCable body keep the cable around the corner as the parts move — pushed, never pulled.\nNeeds `od` and `lengths` or `cut_length`. Not with a ribbon `section`. Default: none."
    },
    "lengths": {
      "default": null,
      "description": "The cable's length on each span, in mm: one a span, each at least its anchors'\ndistance. With it, `route.check` solves the shape the cable takes. Give this or\n`cut_length`, not both. Default: none (the route is a path).",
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
      "default": null,
      "description": "The cable's cross-section when it is flat: `{kind: \"ribbon\", width, thickness}` (mm).\nA ribbon route has no `od` and no lengths (a flat cable of set lengths is not solved\nyet); its anchors' `normal`s hold its face. Default: none (a round cable of `od`)."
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
anchors: [{occurrence: id|name or occurrence path, point: [x,y,z] world point on it, radius?: mm, round?: true}…] (2…64, in order along the route, as `route.check` takes them); name? (default: Route and the first number no route has); od?: the cable's outside diameter (mm, above 0) → route (its id), name, anchors. Each anchor is resolved to the part as shown and kept in that part's local coordinates. A component name must select one placement. If an occurrence has several parent placements, give the full occurrence path. A rounded corner needs its own `radius`. A part under a linked source also keeps the source's fingerprint, so a re-sourced link breaks the anchor instead of silently moving the point. A cable of a set length: lengths?: [mm, one a span] or cut_length?: mm (shared out over the spans as laid at the pose shown), with each anchor's direction?: [x,y,z] (the cable's world direction there, which turns with the part) and slides?: true (a ring or guide, not a tie; corners only); `route.check` then solves the shape the cable takes. A route with lengths passes through every anchor: `round` is refused with them. A flat cable (ribbon): section?: {kind: ribbon, width, thickness} (mm; no `od`, no lengths), with each anchor's normal?: [x,y,z] (the ribbon's face normal there, world, turning with the part): its face is held at those anchors and along each rounded corner (flat around the bend without a normal), and twists evenly between them. guide?: {occurrence, point: [x,y,z] on the edge before rounding, along: [x,y,z] pointing over the edge, normal: [x,y,z] out of the support face, radius: mm} — the rounded corner the installed cable wraps (the guide `route.check` reads): solving, `route.accept` and the Cable body keep the cable around it as the parts move — pushed, never pulled. Needs `od` and `lengths` or `cut_length`; not with a ribbon `section`. One undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "trace",
  "id": "route.create",
  "label": "New Cable Route",
  "panel": "",
  "params": "anchors: [{occurrence: id|name or occurrence path, point: [x,y,z] world point on it, radius?: mm, round?: true}…] (2…64, in order along the route, as `route.check` takes them); name? (default: Route and the first number no route has); od?: the cable's outside diameter (mm, above 0) → route (its id), name, anchors. Each anchor is resolved to the part as shown and kept in that part's local coordinates. A component name must select one placement. If an occurrence has several parent placements, give the full occurrence path. A rounded corner needs its own `radius`. A part under a linked source also keeps the source's fingerprint, so a re-sourced link breaks the anchor instead of silently moving the point. A cable of a set length: lengths?: [mm, one a span] or cut_length?: mm (shared out over the spans as laid at the pose shown), with each anchor's direction?: [x,y,z] (the cable's world direction there, which turns with the part) and slides?: true (a ring or guide, not a tie; corners only); `route.check` then solves the shape the cable takes. A route with lengths passes through every anchor: `round` is refused with them. A flat cable (ribbon): section?: {kind: ribbon, width, thickness} (mm; no `od`, no lengths), with each anchor's normal?: [x,y,z] (the ribbon's face normal there, world, turning with the part): its face is held at those anchors and along each rounded corner (flat around the bend without a normal), and twists evenly between them. guide?: {occurrence, point: [x,y,z] on the edge before rounding, along: [x,y,z] pointing over the edge, normal: [x,y,z] out of the support face, radius: mm} — the rounded corner the installed cable wraps (the guide `route.check` reads): solving, `route.accept` and the Cable body keep the cable around it as the parts move — pushed, never pulled. Needs `od` and `lengths` or `cut_length`; not with a ribbon `section`. One undo step",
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
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | metadata changed | input: modified |
| 0.57.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
