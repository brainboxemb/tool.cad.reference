{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "generator.insert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-generator.insert.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/generator.insert.md)

## Native metadata

```json
{
  "input": {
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
        "description": "The generator: an installed package's id, or the path of its folder.",
        "type": "string"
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
    "required": [
      "generator"
    ],
    "title": "GeneratorInsertParams",
    "type": "object"
  },
  "output": {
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
