{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "inspect.fastener_rationalize — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-inspect.fastener_rationalize.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.fastener_rationalize.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`inspect.fastener_rationalize`: the library fasteners of the assembly by SKU, and the rare\nones that a longer screw of the common SKU can replace.",
    "properties": {
      "max_extension_mm": {
        "default": null,
        "description": "The most the common SKU's length may exceed the rare one's, in mm (0 to 1000, default 5).",
        "format": "double",
        "maximum": 1000.0,
        "minimum": 0.0,
        "type": [
          "number",
          "null"
        ]
      },
      "max_orphan_count": {
        "default": null,
        "description": "A SKU with this many fasteners or fewer is rare, a candidate to fold into another (a\nwhole number from 0, default 2).",
        "format": "uint64",
        "maximum": 100000,
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "title": "FastenerRationalizeParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Candidate": {
        "description": "A rare SKU folded into a common one of the same family, size and thread, longer by a little.",
        "properties": {
          "affected_occurrences": {
            "description": "The occurrences that would change, by id.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "delta_length_mm": {
            "description": "How much longer the common SKU is, in mm.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "from_sku": {
            "description": "The rare SKU, as `family size x length`.",
            "type": "string"
          },
          "reason": {
            "description": "Why this one, and what was checked.",
            "type": "string"
          },
          "safe_verified": {
            "description": "Every affected screw was found in a hole and the longer one fits it: it stops short of a\nblind hole's floor, or its extra length lies in free space.",
            "type": "boolean"
          },
          "to_sku": {
            "description": "The common SKU that replaces it.",
            "type": "string"
          }
        },
        "required": [
          "from_sku",
          "to_sku",
          "affected_occurrences",
          "delta_length_mm",
          "reason",
          "safe_verified"
        ],
        "type": "object"
      },
      "Sku": {
        "description": "One SKU: a family, size, length and thread.",
        "properties": {
          "count": {
            "description": "How many occurrences it has.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "family": {
            "description": "The part family, as `parts.library` names it.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "length": {
            "description": "The length, in mm.",
            "format": "double",
            "type": "number"
          },
          "occurrences": {
            "description": "Their ids.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "size": {
            "description": "The size (`M6`).",
            "type": "string"
          },
          "thread": {
            "description": "How the thread is made: `cosmetic` or `modeled`.",
            "type": "string"
          }
        },
        "required": [
          "family",
          "size",
          "length",
          "thread",
          "count",
          "occurrences"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "`inspect.fastener_rationalize`'s reply.",
    "properties": {
      "consolidation_candidates": {
        "description": "The rare SKUs a common one can replace, one per rare SKU.",
        "items": {
          "$ref": "#/$defs/Candidate"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "potential_sku_reduction": {
        "description": "How many SKUs would go if every candidate with `safe_verified` true were taken.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "skus": {
        "description": "Each SKU with its count, by family, size, length and thread.",
        "items": {
          "$ref": "#/$defs/Sku"
        },
        "type": "array"
      },
      "total_fasteners": {
        "description": "How many library fasteners with a length (screws, bolts, set screws, pins) are placed.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "unique_skus": {
        "description": "How many different SKUs they make.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "total_fasteners",
      "unique_skus",
      "skus",
      "consolidation_candidates",
      "potential_sku_reduction"
    ],
    "title": "FastenerRationalize",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
