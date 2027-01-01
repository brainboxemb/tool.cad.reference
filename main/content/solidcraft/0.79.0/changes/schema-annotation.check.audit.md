{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "annotation.check.audit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-annotation.check.audit.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.check.audit.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "Applicability": {
        "oneOf": [
          {
            "enum": [
              "applicable"
            ],
            "type": "string"
          },
          {
            "additionalProperties": false,
            "properties": {
              "uncertain": {
                "type": "string"
              }
            },
            "required": [
              "uncertain"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "not_applicable": {
                "type": "string"
              }
            },
            "required": [
              "not_applicable"
            ],
            "type": "object"
          }
        ]
      },
      "Catalog": {
        "additionalProperties": false,
        "properties": {
          "obligations": {
            "description": "The entire expected set, including rules with no implementation.",
            "items": {
              "$ref": "#/$defs/Obligation"
            },
            "type": "array"
          },
          "scope": {
            "$ref": "#/$defs/Scope"
          }
        },
        "required": [
          "scope",
          "obligations"
        ],
        "type": "object"
      },
      "Check": {
        "additionalProperties": false,
        "properties": {
          "evidence": {
            "description": "Observation, finding or reason the checker could not decide.",
            "type": "string"
          },
          "implementation": {
            "type": "string"
          },
          "key": {
            "$ref": "#/$defs/Key"
          },
          "outcome": {
            "$ref": "#/$defs/Outcome"
          }
        },
        "required": [
          "key",
          "implementation",
          "outcome",
          "evidence"
        ],
        "type": "object"
      },
      "Edition": {
        "description": "Exactly the editions supported by the model's GD&T settings.",
        "enum": [
          "iso1101_2017_iso5459_2024",
          "asme_y14_5_2018"
        ],
        "type": "string"
      },
      "Key": {
        "additionalProperties": false,
        "properties": {
          "rule": {
            "type": "string"
          },
          "target": {
            "$ref": "#/$defs/Target"
          }
        },
        "required": [
          "rule",
          "target"
        ],
        "type": "object"
      },
      "Obligation": {
        "additionalProperties": false,
        "properties": {
          "applicability": {
            "$ref": "#/$defs/Applicability"
          },
          "basis": {
            "description": "Reference or rationale supplied by the catalog author.",
            "type": "string"
          },
          "dependencies": {
            "default": [],
            "description": "Additional model references needed for this check, on the same plane.",
            "items": {
              "$ref": "#/$defs/Target"
            },
            "type": "array"
          },
          "key": {
            "$ref": "#/$defs/Key"
          },
          "review": {
            "anyOf": [
              {
                "$ref": "#/$defs/Review"
              },
              {
                "type": "null"
              }
            ]
          },
          "source": {
            "$ref": "#/$defs/Source"
          },
          "waiver": {
            "anyOf": [
              {
                "$ref": "#/$defs/Waiver"
              },
              {
                "type": "null"
              }
            ]
          }
        },
        "required": [
          "key",
          "source",
          "basis",
          "applicability"
        ],
        "type": "object"
      },
      "Outcome": {
        "enum": [
          "passed",
          "finding",
          "missing_geometry",
          "uncertain"
        ],
        "type": "string"
      },
      "Report": {
        "additionalProperties": false,
        "properties": {
          "checks": {
            "items": {
              "$ref": "#/$defs/Check"
            },
            "type": "array"
          },
          "scope": {
            "$ref": "#/$defs/Scope"
          }
        },
        "required": [
          "scope",
          "checks"
        ],
        "type": "object"
      },
      "Review": {
        "additionalProperties": false,
        "properties": {
          "implementation": {
            "type": "string"
          },
          "negative_test": {
            "type": "string"
          },
          "positive_test": {
            "type": "string"
          }
        },
        "required": [
          "implementation",
          "positive_test",
          "negative_test"
        ],
        "type": "object"
      },
      "Scope": {
        "additionalProperties": false,
        "description": "Both producers identify the same document revision, checklist version and model plane.",
        "properties": {
          "catalog_version": {
            "type": "string"
          },
          "document": {
            "description": "Caller-assigned document and revision identifier.",
            "type": "string"
          },
          "edition": {
            "$ref": "#/$defs/Edition"
          },
          "plane": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "document",
          "plane",
          "edition",
          "catalog_version"
        ],
        "type": "object"
      },
      "Source": {
        "enum": [
          "normative_requirement",
          "exchange_recommendation",
          "internal_advice"
        ],
        "type": "string"
      },
      "Target": {
        "oneOf": [
          {
            "additionalProperties": false,
            "properties": {
              "dimension": {
                "type": "string"
              }
            },
            "required": [
              "dimension"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "datum": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              }
            },
            "required": [
              "datum"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "frame": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              }
            },
            "required": [
              "frame"
            ],
            "type": "object"
          }
        ]
      },
      "Waiver": {
        "additionalProperties": false,
        "properties": {
          "accepted_by": {
            "type": "string"
          },
          "reason": {
            "type": "string"
          }
        },
        "required": [
          "accepted_by",
          "reason"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "catalog": {
        "$ref": "#/$defs/Catalog"
      },
      "report": {
        "$ref": "#/$defs/Report"
      }
    },
    "required": [
      "catalog",
      "report"
    ],
    "title": "AuditParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Applicability": {
        "oneOf": [
          {
            "enum": [
              "applicable"
            ],
            "type": "string"
          },
          {
            "additionalProperties": false,
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "uncertain": {
                "type": "string"
              }
            },
            "required": [
              "uncertain"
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
              "not_applicable": {
                "type": "string"
              }
            },
            "required": [
              "not_applicable"
            ],
            "type": "object"
          }
        ]
      },
      "Assessment": {
        "enum": [
          "missing_check",
          "unknown_applicability",
          "missing_geometry",
          "inconclusive",
          "passed",
          "finding",
          "not_applicable"
        ],
        "type": "string"
      },
      "Check": {
        "additionalProperties": false,
        "properties": {
          "evidence": {
            "description": "Observation, finding or reason the checker could not decide.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "implementation": {
            "type": "string"
          },
          "key": {
            "$ref": "#/$defs/Key"
          },
          "outcome": {
            "$ref": "#/$defs/Outcome"
          }
        },
        "required": [
          "key",
          "implementation",
          "outcome",
          "evidence"
        ],
        "type": "object"
      },
      "Edition": {
        "description": "Exactly the editions supported by the model's GD&T settings.",
        "enum": [
          "iso1101_2017_iso5459_2024",
          "asme_y14_5_2018"
        ],
        "type": "string"
      },
      "Key": {
        "additionalProperties": false,
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "rule": {
            "type": "string"
          },
          "target": {
            "$ref": "#/$defs/Target"
          }
        },
        "required": [
          "rule",
          "target"
        ],
        "type": "object"
      },
      "Obligation": {
        "additionalProperties": false,
        "properties": {
          "applicability": {
            "$ref": "#/$defs/Applicability"
          },
          "basis": {
            "description": "Reference or rationale supplied by the catalog author.",
            "type": "string"
          },
          "dependencies": {
            "default": [],
            "description": "Additional model references needed for this check, on the same plane.",
            "items": {
              "$ref": "#/$defs/Target"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "key": {
            "$ref": "#/$defs/Key"
          },
          "review": {
            "anyOf": [
              {
                "$ref": "#/$defs/Review"
              },
              {
                "type": "null"
              }
            ]
          },
          "source": {
            "$ref": "#/$defs/Source"
          },
          "waiver": {
            "anyOf": [
              {
                "$ref": "#/$defs/Waiver"
              },
              {
                "type": "null"
              }
            ]
          }
        },
        "required": [
          "key",
          "source",
          "basis",
          "applicability",
          "dependencies",
          "review",
          "waiver"
        ],
        "type": "object"
      },
      "Outcome": {
        "enum": [
          "passed",
          "finding",
          "missing_geometry",
          "uncertain"
        ],
        "type": "string"
      },
      "Review": {
        "additionalProperties": false,
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "implementation": {
            "type": "string"
          },
          "negative_test": {
            "type": "string"
          },
          "positive_test": {
            "type": "string"
          }
        },
        "required": [
          "implementation",
          "positive_test",
          "negative_test"
        ],
        "type": "object"
      },
      "Row": {
        "properties": {
          "assessment": {
            "$ref": "#/$defs/Assessment"
          },
          "check": {
            "anyOf": [
              {
                "$ref": "#/$defs/Check"
              },
              {
                "type": "null"
              }
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "obligation": {
            "$ref": "#/$defs/Obligation"
          },
          "review_matches": {
            "description": "Whether the supplied test references cover the reported implementation version.",
            "type": "boolean"
          },
          "unavailable": {
            "description": "Model targets that could not be resolved now.",
            "items": {
              "$ref": "#/$defs/Target"
            },
            "type": "array"
          }
        },
        "required": [
          "obligation",
          "check",
          "assessment",
          "review_matches",
          "unavailable"
        ],
        "type": "object"
      },
      "Scope": {
        "additionalProperties": false,
        "description": "Both producers identify the same document revision, checklist version and model plane.",
        "properties": {
          "catalog_version": {
            "type": "string"
          },
          "document": {
            "description": "Caller-assigned document and revision identifier.",
            "type": "string"
          },
          "edition": {
            "$ref": "#/$defs/Edition"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "plane": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "document",
          "plane",
          "edition",
          "catalog_version"
        ],
        "type": "object"
      },
      "Source": {
        "enum": [
          "normative_requirement",
          "exchange_recommendation",
          "internal_advice"
        ],
        "type": "string"
      },
      "Target": {
        "oneOf": [
          {
            "additionalProperties": false,
            "properties": {
              "dimension": {
                "type": "string"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              }
            },
            "required": [
              "dimension"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "datum": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              }
            },
            "required": [
              "datum"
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
              "frame": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              }
            },
            "required": [
              "frame"
            ],
            "type": "object"
          }
        ]
      },
      "Waiver": {
        "additionalProperties": false,
        "properties": {
          "accepted_by": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "reason": {
            "type": "string"
          }
        },
        "required": [
          "accepted_by",
          "reason"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "applicable": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "component": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "declared": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "evaluated": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "explicit_standard": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "missing_checks": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "rows": {
        "items": {
          "$ref": "#/$defs/Row"
        },
        "type": "array"
      },
      "scope": {
        "$ref": "#/$defs/Scope"
      },
      "unmapped": {
        "items": {
          "$ref": "#/$defs/Check"
        },
        "type": "array"
      },
      "violations": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "scope",
      "component",
      "explicit_standard",
      "declared",
      "applicable",
      "evaluated",
      "violations",
      "missing_checks",
      "rows",
      "unmapped"
    ],
    "title": "AuditResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
