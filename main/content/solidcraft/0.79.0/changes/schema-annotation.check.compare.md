{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "annotation.check.compare — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-annotation.check.compare.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.check.compare.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "CoverageKey": {
        "additionalProperties": false,
        "description": "Stable within one design. Neither the order of the rows nor a rule revision identifies a check.",
        "properties": {
          "component": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "id": {
            "type": "string"
          },
          "kind": {
            "type": "string"
          },
          "occurrence": {
            "description": "Full path of occurrence IDs. Empty at the root.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "plane": {
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "rule": {
            "type": "string"
          },
          "sketch": {
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "target": {
            "description": "Target kind and a digest of its saved reference, without paths or body names in clear text.",
            "type": "string"
          }
        },
        "required": [
          "component",
          "occurrence",
          "kind",
          "id",
          "target",
          "rule"
        ],
        "type": "object"
      },
      "CoverageReport": {
        "additionalProperties": false,
        "description": "Snapshot of the checks actually offered by this checker. No inspection or compliance result.",
        "properties": {
          "checker_version": {
            "type": "string"
          },
          "design_sha256": {
            "description": "SHA-256 of the saved file, or `unsaved:` plus a digest valid only for this checker version.",
            "type": "string"
          },
          "format": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "rows": {
            "items": {
              "$ref": "#/$defs/CoverageRow"
            },
            "type": "array"
          },
          "scope": {
            "description": "`all` or `component:<id>`.",
            "type": "string"
          },
          "standards": {
            "items": {
              "$ref": "#/$defs/CoverageStandard"
            },
            "type": "array"
          }
        },
        "required": [
          "format",
          "design_sha256",
          "scope",
          "standards",
          "checker_version",
          "rows"
        ],
        "type": "object"
      },
      "CoverageRow": {
        "additionalProperties": false,
        "properties": {
          "key": {
            "$ref": "#/$defs/CoverageKey"
          },
          "outcome": {
            "$ref": "#/$defs/Outcome"
          },
          "revision": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "key",
          "revision",
          "outcome"
        ],
        "type": "object"
      },
      "CoverageStandard": {
        "additionalProperties": false,
        "properties": {
          "component": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "edition": {
            "type": "string"
          },
          "standard": {
            "type": "string"
          }
        },
        "required": [
          "component",
          "standard",
          "edition"
        ],
        "type": "object"
      },
      "Outcome": {
        "oneOf": [
          {
            "enum": [
              "evaluated",
              "not_applicable"
            ],
            "type": "string"
          },
          {
            "additionalProperties": false,
            "properties": {
              "finding": {
                "type": "string"
              }
            },
            "required": [
              "finding"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "unchecked": {
                "type": "string"
              }
            },
            "required": [
              "unchecked"
            ],
            "type": "object"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "after": {
        "$ref": "#/$defs/CoverageReport"
      },
      "before": {
        "$ref": "#/$defs/CoverageReport"
      }
    },
    "required": [
      "before",
      "after"
    ],
    "title": "CompareChecks",
    "type": "object"
  },
  "output": {
    "$defs": {
      "CoverageChange": {
        "properties": {
          "after": {
            "anyOf": [
              {
                "$ref": "#/$defs/Outcome"
              },
              {
                "type": "null"
              }
            ]
          },
          "before": {
            "anyOf": [
              {
                "$ref": "#/$defs/Outcome"
              },
              {
                "type": "null"
              }
            ],
            "description": "Null means that the report did not include this row."
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "key": {
            "$ref": "#/$defs/CoverageKey"
          }
        },
        "required": [
          "key",
          "before",
          "after"
        ],
        "type": "object"
      },
      "CoverageKey": {
        "additionalProperties": false,
        "description": "Stable within one design. Neither the order of the rows nor a rule revision identifies a check.",
        "properties": {
          "component": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "type": "string"
          },
          "kind": {
            "type": "string"
          },
          "occurrence": {
            "description": "Full path of occurrence IDs. Empty at the root.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "plane": {
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "rule": {
            "type": "string"
          },
          "sketch": {
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "target": {
            "description": "Target kind and a digest of its saved reference, without paths or body names in clear text.",
            "type": "string"
          }
        },
        "required": [
          "component",
          "occurrence",
          "plane",
          "sketch",
          "kind",
          "id",
          "target",
          "rule"
        ],
        "type": "object"
      },
      "Outcome": {
        "oneOf": [
          {
            "enum": [
              "evaluated",
              "not_applicable"
            ],
            "type": "string"
          },
          {
            "additionalProperties": false,
            "properties": {
              "finding": {
                "type": "string"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              }
            },
            "required": [
              "finding"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "unchecked": {
                "type": "string"
              }
            },
            "required": [
              "unchecked"
            ],
            "type": "object"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "changed_findings": {
        "items": {
          "$ref": "#/$defs/CoverageChange"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "incompatible": {
        "description": "Any entry prevents comparison.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "lost_coverage": {
        "items": {
          "$ref": "#/$defs/CoverageChange"
        },
        "type": "array"
      },
      "newly_evaluated": {
        "items": {
          "$ref": "#/$defs/CoverageChange"
        },
        "type": "array"
      },
      "unknown": {
        "items": {
          "$ref": "#/$defs/CoverageChange"
        },
        "type": "array"
      }
    },
    "required": [
      "incompatible",
      "lost_coverage",
      "newly_evaluated",
      "changed_findings",
      "unknown"
    ],
    "title": "CoverageDiff",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
