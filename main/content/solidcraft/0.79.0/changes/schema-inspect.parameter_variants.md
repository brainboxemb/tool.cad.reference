{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.parameter_variants — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-inspect.parameter_variants.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.parameter_variants.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/ParameterVariant/anyOf ` | **Not present** | ` [{"required": ["set"]}, {"required": ["suppress"]}] ` |
| ` /$defs/ParameterVariant/description ` | **Not present** | `` "Give `set`, `suppress` or both." `` |
| ` /$defs/ParameterVariant/properties/set/default ` | **Not present** | ` null ` |
| ` /$defs/ParameterVariant/properties/suppress ` | See value pair 4 | See value pair 4 |
| ` /$defs/ParameterVariant/required ` | ` ["name", "set"] ` | ` ["name"] ` |
| ` /$defs/VariantExportParams ` | See value pair 6 | See value pair 6 |
| ` /description ` | ` "Compare independent sets of parameter values without editing the design." ` | ` "Compare independent sets of parameter values, and of features switched on or off, without editing\nthe design." ` |
| ` /properties/export ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/VariantExportParams"}, {"type": "null"}], "description": "Export a selected variant from its rebuilt copy."} ` |

#### Value pair 4: ` /$defs/ParameterVariant/properties/suppress `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "additionalProperties": {
    "type": "boolean"
  },
  "default": null,
  "description": "One to 16 existing features, each by name or by its id as text: true switches the feature\noff, false switches it on. Applied after `set`, so it wins over a configuration rule that\na changed parameter switches.",
  "maxProperties": 16,
  "minProperties": 1,
  "type": "object"
}
```

#### Value pair 6: ` /$defs/VariantExportParams `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "additionalProperties": false,
  "properties": {
    "paths": {
      "description": "One .stl path, one .3mf path, or one of each.",
      "items": {
        "type": "string"
      },
      "maxItems": 2,
      "minItems": 1,
      "type": "array"
    },
    "variant": {
      "description": "The name of one of the variants in this request.",
      "type": "string"
    }
  },
  "required": [
    "variant",
    "paths"
  ],
  "type": "object"
}
```

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/VariantMeshExports ` | See value pair 1 | See value pair 1 |
| ` /$defs/VariantMeshFile ` | See value pair 2 | See value pair 2 |
| ` /$defs/VariantResult/properties/export ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/VariantMeshExports"}, {"type": "null"}], "description": "Present only for the variant selected for export."} ` |

#### Value pair 1: ` /$defs/VariantMeshExports `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "properties": {
    "error": {
      "description": "Why no export was attempted.",
      "type": [
        "string",
        "null"
      ]
    },
    "files": {
      "items": {
        "$ref": "#/$defs/VariantMeshFile"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "files"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/VariantMeshFile `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "anyOf": [
    {
      "properties": {
        "bytes": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "type": "string"
        },
        "warnings": {
          "description": "What the export left out or changed, as `file.export` reports it: for example a body\nthat collapses at the mesh's 32-bit precision and is missing from the file.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "path",
        "bytes"
      ],
      "type": "object"
    },
    {
      "properties": {
        "error": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "type": "string"
        }
      },
      "required": [
        "path",
        "error"
      ],
      "type": "object"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
