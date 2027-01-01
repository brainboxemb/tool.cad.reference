{
  "referenceBackend": "solidcraft",
  "referenceCategory": "generator",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "generator.insert",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/generator.insert.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/generator.insert.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/generator.insert.json)

## Input JSON Schema

Insert a generator's part: a component linked to the package's parametric design, built for an ordering code (or for field values) with its configuration row and parameters, as one undo step. The part stays parametric: \`component.set\_link\_parameters\` changes its values later.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` code ` | ` string \| null ` | No | The ordering code. Give this or \`parameters\`. |  |
| ` generator ` | ` string \| null ` | No | The generator: an installed package's id, or the path of its folder. Omit with \`code\` to pick the installed generator whose prefixes match the code. |  |
| ` options ` | ` object \| null ` | No | With \`code\`: choices the code does not carry, as \`generator.parse\` takes them. |  |
| ` parameters ` | ` object \| null ` | No | Field values, as a parse gives them, instead of a code. |  |
| ` placement ` | ` object \| null ` | No | Where to put it: any of \`parent\`, \`translate\`, \`axis\`, \`angle\`, \`origin\`, \`matrix\`, \`to\_matrix\`, \`tolerance\`, as \`component.insert\_design\` takes them. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Insert a generator's part: a component linked to the package's parametric design, built for\nan ordering code (or for field values) with its configuration row and parameters, as one undo\nstep. The part stays parametric: `component.set_link_parameters` changes its values later.",
  "properties": {
    "code": {
      "description": "The ordering code. Give this or `parameters`.",
      "type": [
        "string",
        "null"
      ]
    },
    "generator": {
      "description": "The generator: an installed package's id, or the path of its folder. Omit with `code` to\npick the installed generator whose prefixes match the code.",
      "type": [
        "string",
        "null"
      ]
    },
    "options": {
      "additionalProperties": true,
      "description": "With `code`: choices the code does not carry, as `generator.parse` takes them.",
      "type": [
        "object",
        "null"
      ]
    },
    "parameters": {
      "additionalProperties": true,
      "description": "Field values, as a parse gives them, instead of a code.",
      "type": [
        "object",
        "null"
      ]
    },
    "placement": {
      "additionalProperties": true,
      "description": "Where to put it: any of `parent`, `translate`, `axis`, `angle`, `origin`, `matrix`,\n`to_matrix`, `tolerance`, as `component.insert_design` takes them.",
      "type": [
        "object",
        "null"
      ]
    }
  },
  "title": "GeneratorInsertParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`generator.insert\` made.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies the part brought in. |  |
| ` code ` | ` string ` | Yes | The ordering code, printed back; it is the component's part number. |  |
| ` component ` | ` integer ` | Yes | The new component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` generator ` | ` string ` | Yes |  |  |
| ` parameters ` | ` object ` | Yes |  |  |
| ` bbox_mm ` | ` array \| null ` | No | The part's bounding-box size in mm, \`\[x, y, z\]\`. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` configuration ` | ` string \| null ` | No |  |  |
| ` description ` | ` string \| null ` | No |  |  |
| ` faces ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` occurrence ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` provenance ` | [` GeneratorProvenance `](#output-json-schema-type-generatorprovenance) \| ` null ` | No |  |  |
| ` volume_mm3 ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` bbox_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` provenance `

- ` anyOf 1 ` — [` GeneratorProvenance `](#output-json-schema-type-generatorprovenance)
- ` anyOf 2 ` — ` null `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type GeneratorProvenance

` object `

Where a configuration row's numbers come from.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` row ` | ` string ` | Yes | The configuration row. |  |
| ` source ` | ` string ` | Yes | The source document or catalogue. |  |
| ` status ` | ` string ` | Yes | \`verified\`, \`needs\_review\` or \`not\_modelled\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string ` | No |  |  |
| ` page ` | ` string \| null ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "GeneratorProvenance": {
      "description": "Where a configuration row's numbers come from.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "note": {
          "type": "string"
        },
        "page": {
          "type": [
            "string",
            "null"
          ]
        },
        "row": {
          "description": "The configuration row.",
          "type": "string"
        },
        "source": {
          "description": "The source document or catalogue.",
          "type": "string"
        },
        "status": {
          "description": "`verified`, `needs_review` or `not_modelled`.",
          "type": "string"
        }
      },
      "required": [
        "row",
        "source",
        "status"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `generator.insert` made.",
  "properties": {
    "bbox_mm": {
      "description": "The part's bounding-box size in mm, `[x, y, z]`.",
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
    "bodies": {
      "description": "The bodies the part brought in.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "code": {
      "description": "The ordering code, printed back; it is the component's part number.",
      "type": "string"
    },
    "component": {
      "description": "The new component, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "configuration": {
      "type": [
        "string",
        "null"
      ]
    },
    "description": {
      "type": [
        "string",
        "null"
      ]
    },
    "faces": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "generator": {
      "type": "string"
    },
    "occurrence": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "parameters": {
      "additionalProperties": {
        "type": "string"
      },
      "type": "object"
    },
    "provenance": {
      "anyOf": [
        {
          "$ref": "#/$defs/GeneratorProvenance"
        },
        {
          "type": "null"
        }
      ]
    },
    "volume_mm3": {
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "generator",
    "code",
    "component",
    "parameters",
    "bodies"
  ],
  "title": "GeneratorInsertResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
generator?: an installed package's id or its folder (omit with code to pick the installed generator whose prefixes match it); code?: the ordering code, or parameters?: field values as generator.parse gives them; placement?: {parent, translate, axis, angle, origin, matrix, to_matrix, tolerance} as component.insert_design takes them → generator, code, component, occurrence?, configuration?, parameters, description?, provenance?, warnings, bodies, volume_mm3?, bbox_mm? [x, y, z], faces?. A new component linked to the generator's parametric design, built with the code's configuration row and parameters, its part number the printed code; one undo step. component.set_link_parameters changes its values later. A refused code is an error and leaves the design as it was
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "component",
  "id": "generator.insert",
  "label": "Insert Part From Ordering Code",
  "panel": "",
  "params": "generator?: an installed package's id or its folder (omit with code to pick the installed generator whose prefixes match it); code?: the ordering code, or parameters?: field values as generator.parse gives them; placement?: {parent, translate, axis, angle, origin, matrix, to_matrix, tolerance} as component.insert_design takes them → generator, code, component, occurrence?, configuration?, parameters, description?, provenance?, warnings, bodies, volume_mm3?, bbox_mm? [x, y, z], faces?. A new component linked to the generator's parametric design, built with the code's configuration row and parameters, its part number the printed code; one undo step. component.set_link_parameters changes its values later. A refused code is an error and leaves the design as it was",
  "ribbon": [
    {
      "group": "Library",
      "in_menu": true,
      "label": "Insert Part From Ordering Code",
      "tab": "Insert"
    }
  ],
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
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
