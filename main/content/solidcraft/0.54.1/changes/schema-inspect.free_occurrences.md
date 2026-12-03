{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "inspect.free_occurrences — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-inspect.free_occurrences.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/inspect.free_occurrences.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "PartRef": {
        "description": "An occurrence's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "List the top-level occurrences that are not grounded and have degrees of freedom left (or no\njoint at all), from the joint solve, with each one's nearest neighbour measured on the exact\nbodies, and the library fasteners (standard parts) with no joint to the part they touch.",
    "properties": {
      "occurrences": {
        "description": "Only these occurrences, each an id or a name (default or `null`: every top-level\noccurrence). A name that is no occurrence is refused.",
        "items": {
          "$ref": "#/$defs/PartRef"
        },
        "type": [
          "array",
          "null"
        ]
      }
    },
    "title": "FreeOccurrencesParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "FreeOccurrence": {
        "description": "One free occurrence.",
        "properties": {
          "dof": {
            "description": "The degrees of freedom the joints leave it (6: free).",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "is_fastener": {
            "description": "Whether it is a standard part from the library (a fastener, washer, nut, pin).",
            "type": "boolean"
          },
          "joints": {
            "description": "How many joints (not suppressed) join it.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "name": {
            "type": "string"
          },
          "nearest_neighbor": {
            "anyOf": [
              {
                "$ref": "#/$defs/NearestNeighbor"
              },
              {
                "type": "null"
              }
            ],
            "description": "The nearest other occurrence; `null` when it has no body or none could be measured."
          },
          "occurrence": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "unseated_fastener": {
            "description": "A fastener with no joint to a part it touches or to the part it is nearest to (or with no\njoint at all, when it has no neighbour). With nothing grounded the solver fixes the first\njoint's A side (dof 0), which is then not listed, as in `joint.list`.",
            "type": "boolean"
          }
        },
        "required": [
          "occurrence",
          "name",
          "dof",
          "joints",
          "nearest_neighbor",
          "is_fastener",
          "unseated_fastener"
        ],
        "type": "object"
      },
      "FreeOccurrencesSummary": {
        "description": "The count of each finding.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "free": {
            "description": "Occurrences listed.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "unseated_fasteners": {
            "description": "Of those, the unseated fasteners.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "free",
          "unseated_fasteners"
        ],
        "type": "object"
      },
      "NearestNeighbor": {
        "description": "The nearest other occurrence, by the distance between the exact bodies.",
        "properties": {
          "distance_mm": {
            "description": "The distance between the two parts (mm); 0 when they touch or overlap.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "name": {
            "type": "string"
          },
          "occurrence": {
            "description": "The top-level occurrence it belongs to (0: a body of the design itself).",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "touching": {
            "description": "Whether the two parts touch or overlap (distance 0).",
            "type": "boolean"
          }
        },
        "required": [
          "occurrence",
          "name",
          "distance_mm",
          "touching"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `inspect.free_occurrences` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "occurrences": {
        "items": {
          "$ref": "#/$defs/FreeOccurrence"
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
      "summary": {
        "$ref": "#/$defs/FreeOccurrencesSummary"
      },
      "unchecked_count": {
        "description": "Mesh bodies (not measured) plus pairs the distance check could not measure: non-zero means\nsome `nearest_neighbor` may be missing or farther than the truth.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "occurrences",
      "summary",
      "unchecked_count"
    ],
    "title": "FreeOccurrencesResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
