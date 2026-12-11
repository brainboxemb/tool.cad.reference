{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sketch.link_visibility",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sketch.link_visibility.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sketch.link_visibility.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sketch.link_visibility.json)

## Input JSON Schema

Show or hide links. Hidden links aren't drawn or picked; they still bound profiles, keep their constraints and follow their sources. Give \`link\`, \`links\` or \`entities\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entities ` | [` IdList `](#input-json-schema-type-idlist) | No | Curves or points (or 3D curves) of links: the links they belong to. |  |
| ` link ` | ` string \| null ` | No | One link, by id. | default: ` null ` |
| ` links ` | [` IdList `](#input-json-schema-type-idlist) | No | Links, by id. |  |
| ` sketch ` | [` SketchKey `](#input-json-schema-type-sketchkey) \| ` null ` | No | The sketch. Default: the sketch being edited. |  |
| ` visible ` | ` boolean \| null ` | No | Shown (true) or hidden (false). Default: shown if any of them is hidden, else hidden. | default: ` null ` |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchKey `](#input-json-schema-type-sketchkey)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type IdList

` array ` of (` string `)

A list of ids (only the first 10 000 are read).

- ` Array item ` — ` string `

#### Input JSON Schema type SketchKey

` number \| string `

A sketch's feature id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "IdList": {
      "description": "A list of ids (only the first 10 000 are read).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "SketchKey": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show or hide links. Hidden links aren't drawn or picked; they still bound profiles, keep\ntheir constraints and follow their sources. Give `link`, `links` or `entities`.",
  "properties": {
    "entities": {
      "$ref": "#/$defs/IdList",
      "description": "Curves or points (or 3D curves) of links: the links they belong to."
    },
    "link": {
      "default": null,
      "description": "One link, by id.",
      "type": [
        "string",
        "null"
      ]
    },
    "links": {
      "$ref": "#/$defs/IdList",
      "description": "Links, by id."
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchKey"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch. Default: the sketch being edited."
    },
    "visible": {
      "default": null,
      "description": "Shown (true) or hidden (false). Default: shown if any of them is hidden, else hidden.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "LinkVisibilityParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.link\_visibility\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` links ` | ` array ` of (` string `) | Yes | The links shown or hidden. |  |
| ` sketch ` | [` SolveInfo `](#output-json-schema-type-solveinfo) \| ` null ` | Yes | The sketch's solve after the edit, or \`null\` when it wasn't solved. |  |
| ` visible ` | ` boolean ` | Yes | Whether they are shown now. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` created `

- ` constraints ` — ` array ` of (` string `) (required in this object): Constraint ids, dimensions not among them.
    - ` Array item ` — ` string `
- ` curves ` — ` array ` of (` string `) (required in this object): Curve ids.
    - ` Array item ` — ` string `
- ` dimensions ` — ` array ` of (` string `) (required in this object): Dimension ids.
    - ` Array item ` — ` string `
- ` points ` — ` array ` of (` string `) (required in this object): Point ids.
    - ` Array item ` — ` string `
- ` wires ` — ` array ` of (` string `): The ids of 3D curves, when the command made any.
    - ` Array item ` — ` string `

### Structure: ` links `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SolveInfo `](#output-json-schema-type-solveinfo)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type SolveInfo

` object `

A solve's outcome after the edit.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | Degrees of freedom left. | minimum: ` 0 `; format: ` "uint" ` |
| ` solved ` | ` boolean ` | Yes | The sketch solved, keeping its shape's orientation. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "SolveInfo": {
      "description": "A solve's outcome after the edit.",
      "properties": {
        "dof": {
          "description": "Degrees of freedom left.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "solved": {
          "description": "The sketch solved, keeping its shape's orientation.",
          "type": "boolean"
        }
      },
      "required": [
        "solved",
        "dof"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.link_visibility` returns.",
  "properties": {
    "created": {
      "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
      "properties": {
        "constraints": {
          "description": "Constraint ids, dimensions not among them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "Curve ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "Dimension ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "points": {
          "description": "Point ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of 3D curves, when the command made any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "links": {
      "description": "The links shown or hidden.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SolveInfo"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch's solve after the edit, or `null` when it wasn't solved."
    },
    "visible": {
      "description": "Whether they are shown now.",
      "type": "boolean"
    }
  },
  "required": [
    "links",
    "visible",
    "sketch"
  ],
  "title": "LinkVisibilityResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
link?: id | links?: [ids] | entities?: [curve or point ids]; sketch?: id|name (default: the active sketch); visible?: bool (default toggles). Hidden links are not drawn or picked; they still bound profiles, keep their constraints and follow their sources
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "eye",
  "id": "sketch.link_visibility",
  "label": "Show/Hide Projection",
  "panel": "",
  "params": "link?: id | links?: [ids] | entities?: [curve or point ids]; sketch?: id|name (default: the active sketch); visible?: bool (default toggles). Hidden links are not drawn or picked; they still bound profiles, keep their constraints and follow their sources",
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
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/sketch.link_visibility.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.link_visibility.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.link_visibility.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.link_visibility.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.link_visibility.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.link_visibility.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
