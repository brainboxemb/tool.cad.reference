{
  "referenceBackend": "solidcraft",
  "referenceCategory": "select",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "select.sharp_edges",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/select.sharp_edges.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/select.sharp_edges.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/select.sharp_edges.json)

## Input JSON Schema

Select the sharp edges of solid bodies: every edge between two faces whose outward normals turn by more than \`angle\_deg\` across it somewhere along it (0 for faces that continue each other, 90 at a box's corner). The angle is measured on the faces' exact surfaces, never on the display mesh, and tangent edges (within a degree) are never selected. \`body\` names one body; without it every shown solid body is searched. Mesh bodies are left out. What it selects is \`select.set\`'s own reply. Not an undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` add ` | ` boolean \| null ` | No | Add to the current selection instead of replacing it. Default: false. | default: ` null ` |
| ` angle_deg ` | ` number \| null ` | No | The threshold in degrees, 1 to 179: an edge is selected where its faces' normals turn by more than this. Default: 30. | default: ` null `; minimum: ` 1.0 `; maximum: ` 179.0 `; format: ` "double" ` |
| ` body ` | ` string \| null ` | No | The name of a solid body in the design. Default: every shown solid body. | default: ` null ` |
| ` convexity ` | [` EdgeConvexity `](#input-json-schema-type-edgeconvexity) \| ` null ` | No | Which of the sharp edges: \`convex\` (an outward corner, the edges to break or round), \`concave\` (an inward corner, where faces meet in a valley) or \`any\`. Sharp edges that cannot be classified are in neither and are listed as \`unclassified\`. Default: any. |  |


### Structure: ` convexity `

- ` anyOf 1 ` — [` EdgeConvexity `](#input-json-schema-type-edgeconvexity)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type EdgeConvexity

` "convex" ` \| ` "concave" ` \| ` "any" `

Which side of a sharp edge the material is on.

- ` oneOf 1 ` — ` "convex" `: An outward corner: the faces' material is on the inside of the turn.
- ` oneOf 2 ` — ` "concave" `: An inward corner, where the faces meet in a valley.
- ` oneOf 3 ` — ` "any" `: Both (the default).

### Exact Input JSON Schema

```json
{
  "$defs": {
    "EdgeConvexity": {
      "description": "Which side of a sharp edge the material is on.",
      "oneOf": [
        {
          "const": "convex",
          "description": "An outward corner: the faces' material is on the inside of the turn.",
          "type": "string"
        },
        {
          "const": "concave",
          "description": "An inward corner, where the faces meet in a valley.",
          "type": "string"
        },
        {
          "const": "any",
          "description": "Both (the default).",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Select the sharp edges of solid bodies: every edge between two faces whose outward normals\nturn by more than `angle_deg` across it somewhere along it (0 for faces that continue each\nother, 90 at a box's corner). The angle is measured on the faces' exact surfaces, never on the\ndisplay mesh, and tangent edges (within a degree) are never selected. `body` names one body;\nwithout it every shown solid body is searched. Mesh bodies are left out. What it selects is\n`select.set`'s own reply. Not an undo step.",
  "properties": {
    "add": {
      "default": null,
      "description": "Add to the current selection instead of replacing it. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "angle_deg": {
      "default": null,
      "description": "The threshold in degrees, 1 to 179: an edge is selected where its faces' normals turn by\nmore than this. Default: 30.",
      "format": "double",
      "maximum": 179.0,
      "minimum": 1.0,
      "type": [
        "number",
        "null"
      ]
    },
    "body": {
      "default": null,
      "description": "The name of a solid body in the design. Default: every shown solid body.",
      "type": [
        "string",
        "null"
      ]
    },
    "convexity": {
      "anyOf": [
        {
          "$ref": "#/$defs/EdgeConvexity"
        },
        {
          "type": "null"
        }
      ],
      "description": "Which of the sharp edges: `convex` (an outward corner, the edges to break or round),\n`concave` (an inward corner, where faces meet in a valley) or `any`. Sharp edges that\ncannot be classified are in neither and are listed as `unclassified`. Default: any."
    }
  },
  "title": "SharpEdgesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`select.sharp\_edges\` returns: what \`select.set\` returns, and with a \`convexity\` the sharp edges it could not classify.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` selected ` | ` integer ` | Yes | How many items are selected now. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` unclassified ` | ` array ` of ([` UnclassifiedEdge `](#output-json-schema-type-unclassifiededge)) | No | With \`convexity\` \`convex\` or \`concave\`: the sharp edges the kernel could not classify as outward or inward (an edge that bounds no two distinct faces, such as a seam of one face or an edge of three or more, one whose adjacent faces cannot be evaluated or disagree, one whose sampled stations are all smooth or reverse direction, or one whose query failed). They are in neither selection. Left out when there are none. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` unclassified `

- ` Array item ` — [` UnclassifiedEdge `](#output-json-schema-type-unclassifiededge)

### Referenced types

#### Output JSON Schema type UnclassifiedEdge

` object `

A sharp edge \`convexity\` could not classify.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body it belongs to. |  |
| ` edge ` | ` integer ` | Yes | Its index, as \`model.edges\` lists it. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "UnclassifiedEdge": {
      "description": "A sharp edge `convexity` could not classify.",
      "properties": {
        "body": {
          "description": "The body it belongs to.",
          "type": "string"
        },
        "edge": {
          "description": "Its index, as `model.edges` lists it.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "body",
        "edge"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `select.sharp_edges` returns: what `select.set` returns, and with a `convexity` the sharp\nedges it could not classify.",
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
    "selected": {
      "description": "How many items are selected now.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "unclassified": {
      "description": "With `convexity` `convex` or `concave`: the sharp edges the kernel could not classify as\noutward or inward (an edge that bounds no two distinct faces, such as a seam of one face or\nan edge of three or more, one whose adjacent faces cannot be evaluated or disagree, one\nwhose sampled stations are all smooth or reverse direction, or one whose query failed). They\nare in neither selection. Left out when there are none.",
      "items": {
        "$ref": "#/$defs/UnclassifiedEdge"
      },
      "type": "array"
    }
  },
  "required": [
    "selected"
  ],
  "title": "SharpEdgesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
angle_deg?: 1…179 (default 30), body?: solid body name (default: every shown solid body), add?: bool, convexity?: convex | concave | any (default any: convex takes the outward corners only, the edges to break or round, concave the inward ones; sharp edges that cannot be classified are in neither and come back as unclassified: [{body, edge}]) → selects the edges whose faces' normals turn by more than angle_deg, measured on the exact surfaces; tangent edges never
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "select.sharp_edges",
  "label": "Select Sharp Edges",
  "panel": "",
  "params": "angle_deg?: 1…179 (default 30), body?: solid body name (default: every shown solid body), add?: bool, convexity?: convex | concave | any (default any: convex takes the outward corners only, the edges to break or round, concave the inward ones; sharp edges that cannot be classified are in neither and come back as unclassified: [{body, edge}]) → selects the edges whose faces' normals turn by more than angle_deg, measured on the exact surfaces; tangent edges never",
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
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
