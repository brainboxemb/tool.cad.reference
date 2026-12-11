{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sheet",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sheet.rule_library",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sheet.rule_library.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sheet.rule_library.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sheet.rule_library.json)

## Input JSON Schema

The standard library of sheet metal materials and gauges, each value with its sources.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` material ` | ` string \| null ` | No | Only this material's gauges (ignoring case). Default: every material. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The standard library of sheet metal materials and gauges, each value with its sources.",
  "properties": {
    "material": {
      "description": "Only this material's gauges (ignoring case). Default: every material.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "RuleLibraryParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The library and where its values come from.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` materials ` | ` array ` of (` string `) | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` note ` | ` string ` | Yes |  |  |
| ` rules ` | ` array ` of ([` LibraryRule `](#output-json-schema-type-libraryrule)) | Yes |  |  |
| ` sources ` | ` array ` of ([` LibrarySource `](#output-json-schema-type-librarysource)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` materials `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` rules `

- ` Array item ` — [` LibraryRule `](#output-json-schema-type-libraryrule)

### Structure: ` sources `

- ` Array item ` — [` LibrarySource `](#output-json-schema-type-librarysource)

### Referenced types

#### Output JSON Schema type LibraryRule

` object `

One material in one gauge: the rule \`sheet.manage\_rules\` makes from \`material\` and \`gauge\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` chart ` | ` string ` | Yes | Whose gauge chart \`gauge\` is from. |  |
| ` gauge ` | ` string ` | Yes |  |  |
| ` hardness ` | ` string \| null ` | Yes | The column of the generic K-factor chart the material reads: soft, medium or hard. |  |
| ` material ` | ` string ` | Yes |  |  |
| ` min_bend_radius ` | ` string \| null ` | Yes | The material's published minimum inside radius at this thickness (an expression, and in millimetres), when there is one. The working radius is the tooling's. |  |
| ` min_bend_radius_mm ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` sources ` | ` array ` of (` string `) | Yes | Ids of the sources of these values. |  |
| ` thickness ` | ` string ` | Yes | The thickness as the rule takes it, and in millimetres. |  |
| ` thickness_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LibrarySource

` object `

A source of the library's values.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes |  |  |
| ` title ` | ` string ` | Yes |  |  |
| ` url ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "LibraryRule": {
      "description": "One material in one gauge: the rule `sheet.manage_rules` makes from `material` and `gauge`.",
      "properties": {
        "chart": {
          "description": "Whose gauge chart `gauge` is from.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gauge": {
          "type": "string"
        },
        "hardness": {
          "description": "The column of the generic K-factor chart the material reads: soft, medium or hard.",
          "type": [
            "string",
            "null"
          ]
        },
        "material": {
          "type": "string"
        },
        "min_bend_radius": {
          "description": "The material's published minimum inside radius at this thickness (an expression, and in\nmillimetres), when there is one. The working radius is the tooling's.",
          "type": [
            "string",
            "null"
          ]
        },
        "min_bend_radius_mm": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "name": {
          "type": "string"
        },
        "sources": {
          "description": "Ids of the sources of these values.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "thickness": {
          "description": "The thickness as the rule takes it, and in millimetres.",
          "type": "string"
        },
        "thickness_mm": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "name",
        "material",
        "gauge",
        "chart",
        "thickness",
        "thickness_mm",
        "hardness",
        "min_bend_radius",
        "min_bend_radius_mm",
        "sources"
      ],
      "type": "object"
    },
    "LibrarySource": {
      "description": "A source of the library's values.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "title": {
          "type": "string"
        },
        "url": {
          "type": "string"
        }
      },
      "required": [
        "id",
        "title",
        "url"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The library and where its values come from.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "materials": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "name": {
      "type": "string"
    },
    "note": {
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "rules": {
      "items": {
        "$ref": "#/$defs/LibraryRule"
      },
      "type": "array"
    },
    "sources": {
      "items": {
        "$ref": "#/$defs/LibrarySource"
      },
      "type": "array"
    }
  },
  "required": [
    "name",
    "note",
    "materials",
    "sources",
    "rules"
  ],
  "title": "RuleLibraryResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
material? → the standard library: common materials in standard gauges, each with its thickness (expression and mm), the gauge's chart, the material's hardness for the generic K-factor chart, its published minimum inside radius where there is one, and the ids of the published tables they come from (sources). The working radius is the tooling's. sheet.manage_rules {name, material, gauge} makes a rule of one
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "sheet_rules",
  "id": "sheet.rule_library",
  "label": "Sheet Metal Standard Library",
  "panel": "",
  "params": "material? → the standard library: common materials in standard gauges, each with its thickness (expression and mm), the gauge's chart, the material's hardness for the generic K-factor chart, its published minimum inside radius where there is one, and the ids of the published tables they come from (sources). The working radius is the tooling's. sheet.manage_rules {name, material, gauge} makes a rule of one",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/sheet.rule_library.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sheet.rule_library.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sheet.rule_library.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sheet.rule_library.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sheet.rule_library.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sheet.rule_library.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sheet.rule_library.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sheet.rule_library.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sheet.rule_library.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
