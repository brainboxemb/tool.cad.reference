{
  "referenceBackend": "solidcraft",
  "referenceCategory": "route",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "route.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/route.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/route.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/route.edit.json)

## Input JSON Schema

Change a saved route: its name, its outside diameter, or its whole list of anchors. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` route ` | ` number \| string ` | Yes | A saved route, by id (a number) or name. |  |
| ` anchors ` | ` array \| null ` | No | The route's new anchors, replacing them all, in \`route.check\`'s form. Default: keep them. |  |
| ` cut_length ` | ` number \| null ` | No | A new cut length, shared out over the spans as laid at the pose shown, as \`route.create\` takes it. Not with \`lengths\`. | default: ` null `; format: ` "double" ` |
| ` guide ` | [` RouteGuideParam `](#input-json-schema-type-routeguideparam) \| ` null ` | No | The route's new rounded-edge support, as \`route.create\` takes it. \`null\` clears it (the cable is solved free of supports); omit to keep it. Changing it clears the accepted installation. |  |
| ` lengths ` | ` array \| null ` | No | The cable's new length on each span, in mm, as \`route.create\` takes it. \`null\` clears the lengths (the route becomes a path); omit to keep them. |  |
| ` name ` | ` string \| null ` | No | The route's new name; blank text keeps the name. | default: ` null ` |
| ` od ` | ` number \| null ` | No | The route's new outside diameter, in mm (above 0). \`null\` clears it; omit to keep it. | format: ` "double" ` |
| ` section ` | [` RouteSectionParam `](#input-json-schema-type-routesectionparam) \| ` null ` | No | The route's new cross-section, as \`route.create\` takes it. \`null\` clears it (a round cable again); omit to keep it. |  |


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
    "cut_length": {
      "default": null,
      "description": "A new cut length, shared out over the spans as laid at the pose shown, as\n`route.create` takes it. Not with `lengths`.",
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
      "description": "The route's new rounded-edge support, as `route.create` takes it. `null` clears it\n(the cable is solved free of supports); omit to keep it. Changing it clears the\naccepted installation."
    },
    "lengths": {
      "description": "The cable's new length on each span, in mm, as `route.create` takes it. `null` clears\nthe lengths (the route becomes a path); omit to keep them.",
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
      "description": "The route's new cross-section, as `route.create` takes it. `null` clears it (a round\ncable again); omit to keep it."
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
route: id|name; anchors?: [{occurrence, point, radius?, round?}…] (replace them all, `route.create`'s form); name?; od? (null clears the diameter; omit to keep it); lengths? (null clears them; omit to keep them) or cut_length? (shared out over the spans as laid at the pose shown); section? (null clears it; omit to keep it); guide? (null clears the support; omit to keep it; changing it clears the acceptance) → route (unchanged), name. One undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "route.edit",
  "label": "Edit Cable Route",
  "panel": "",
  "params": "route: id|name; anchors?: [{occurrence, point, radius?, round?}…] (replace them all, `route.create`'s form); name?; od? (null clears the diameter; omit to keep it); lengths? (null clears them; omit to keep them) or cut_length? (shared out over the spans as laid at the pose shown); section? (null clears it; omit to keep it); guide? (null clears the support; omit to keep it; changing it clears the acceptance) → route (unchanged), name. One undo step",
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
