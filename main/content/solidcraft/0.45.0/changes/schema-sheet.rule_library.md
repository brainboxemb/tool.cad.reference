{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sheet.rule_library — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sheet.rule_library.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/sheet.rule_library.md)

## Native metadata

```json
{
  "input": {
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
  },
  "output": {
    "$defs": {
      "LibraryRule": {
        "description": "One material in one gauge: the rule `sheet.manage_rules` makes from `material` and `gauge`.",
        "properties": {
          "chart": {
            "description": "Whose gauge chart `gauge` is from.",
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
