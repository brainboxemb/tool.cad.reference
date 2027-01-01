{
  "referenceBackend": "solidcraft",
  "referenceCategory": "route",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "route.guide",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/route.guide.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/route.guide.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/route.guide.json)

## Input JSON Schema

Read an outside right-angle guide from a part, as \`route.edit\` keeps it. The guide extends indefinitely along the edge. Check the actual parts with \`route.check\`'s \`solved\_against\`. Changing the guide clears the accepted installation. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` edge ` | ` array ` of (` number `) | Yes | A world point (mm) within 0.001 mm of a single edge as shown: a convex straight corner or an end arc or tangent edge of an outside quarter round. Seams, splines and ambiguous picks (including vertices and coincident copies) are refused. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` route ` | ` number \| string ` | Yes | A saved route, by id (a number) or name. |  |
| ` flip ` | ` boolean \| null ` | No | Swap the support and far face directions. This does not change the obstacle or force contact on either face. Default: false. | default: ` null ` |
| ` radius ` | ` number ` | No | A sharp corner needs a virtual round's radius in mm (above 0, at most 1e6). This does not round the part or set the cable's minimum bend radius. For a real round this only checks the radius; the part's own radius is kept. | maximum: ` 1000000.0 `; exclusiveMinimum: ` 0 ` |


### Structure: ` edge `

- ` Array item ` — ` number `: format: ` "double" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read an outside right-angle guide from a part, as `route.edit` keeps it. The guide extends\nindefinitely along the edge. Check the actual parts with `route.check`'s `solved_against`.\nChanging the guide clears the accepted installation. One undo step.",
  "properties": {
    "edge": {
      "description": "A world point (mm) within 0.001 mm of a single edge as shown: a convex straight corner\nor an end arc or tangent edge of an outside quarter round. Seams, splines and ambiguous\npicks (including vertices and coincident copies) are refused.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "flip": {
      "default": null,
      "description": "Swap the support and far face directions. This does not change the obstacle or force\ncontact on either face. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "radius": {
      "description": "A sharp corner needs a virtual round's radius in mm (above 0, at most 1e6). This does\nnot round the part or set the cable's minimum bend radius. For a real round this only\nchecks the radius; the part's own radius is kept.",
      "exclusiveMinimum": 0,
      "maximum": 1000000.0,
      "type": "number"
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
    "edge",
    "route"
  ],
  "title": "RouteGuideReadParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`route.guide\` returns: the route now carrying the guide, and the guide as it was read.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` guide ` | [` RouteGuideShown `](#output-json-schema-type-routeguideshown) | Yes | The support as it was read from the edge and kept: the part it sits on, the corner's point, the two directions and the radius, all in world mm at the pose shown. |  |
| ` name ` | ` string ` | Yes | The route's name, unchanged. |  |
| ` route ` | ` integer ` | Yes | The route's id, unchanged. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Referenced types

#### Output JSON Schema type RouteGuideShown

` object `

A guide read off an edge, in world mm at the pose shown.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` along ` | ` array ` of (` number `) | Yes | Across the corner, from that face towards the far one. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` normal ` | ` array ` of (` number `) | Yes | Out of the face the cable leans on. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` occurrence ` | ` string ` | Yes | The part the corner sits on: an occurrence name, as \`route.list\` shows it. |  |
| ` point ` | ` array ` of (` number `) | Yes | The corner's point: on the edge, or where the rounded corner's faces would meet. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` radius ` | ` number ` | Yes | The corner's radius, in mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "RouteGuideShown": {
      "additionalProperties": false,
      "description": "A guide read off an edge, in world mm at the pose shown.",
      "properties": {
        "along": {
          "description": "Across the corner, from that face towards the far one.",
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
          "description": "Out of the face the cable leans on.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "occurrence": {
          "description": "The part the corner sits on: an occurrence name, as `route.list` shows it.",
          "type": "string"
        },
        "point": {
          "description": "The corner's point: on the edge, or where the rounded corner's faces would meet.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "radius": {
          "description": "The corner's radius, in mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "occurrence",
        "point",
        "normal",
        "along",
        "radius"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `route.guide` returns: the route now carrying the guide, and the guide as it was read.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "guide": {
      "$ref": "#/$defs/RouteGuideShown",
      "description": "The support as it was read from the edge and kept: the part it sits on, the corner's\npoint, the two directions and the radius, all in world mm at the pose shown."
    },
    "name": {
      "description": "The route's name, unchanged.",
      "type": "string"
    },
    "route": {
      "description": "The route's id, unchanged.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "route",
    "name",
    "guide"
  ],
  "title": "RouteGuided",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
route: id|name; edge: [x,y,z] a world point within 0.001 mm of just one edge as shown. Pick an end arc or tangent edge of an outside quarter round to read its radius, or a sharp convex right angle with radius: mm for a virtual round (the part stays sharp). flip?: true swaps the two face directions, not the obstacle. The guide extends indefinitely along the edge. It does not set a minimum cable bend radius or check the part for interference: use `route.check` with `solved_against`. Needs the route's `od` and `lengths`. → route, name, guide: {occurrence, point, normal, along, radius}. Kept like `route.edit`'s `guide`. One undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "trace",
  "id": "route.guide",
  "label": "Round the Cable by an Edge",
  "panel": "",
  "params": "route: id|name; edge: [x,y,z] a world point within 0.001 mm of just one edge as shown. Pick an end arc or tangent edge of an outside quarter round to read its radius, or a sharp convex right angle with radius: mm for a virtual round (the part stays sharp). flip?: true swaps the two face directions, not the obstacle. The guide extends indefinitely along the edge. It does not set a minimum cable bend radius or check the part for interference: use `route.check` with `solved_against`. Needs the route's `od` and `lengths`. → route, name, guide: {occurrence, point, normal, along, radius}. Kept like `route.edit`'s `guide`. One undo step",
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
