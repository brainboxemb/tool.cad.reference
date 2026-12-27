{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "parameters.users — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-parameters.users.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/parameters.users.md)

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/ParameterUser/oneOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/ParameterUser/oneOf `

**0.73.0**

```json
[
  {
    "description": "Another parameter's expression (a stored one or a feature input).",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "type": {
        "const": "parameter",
        "type": "string"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "description": "A feature input (`input` is its label, e.g. `Distance`).",
    "properties": {
      "feature": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "input": {
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "type": {
        "const": "feature",
        "type": "string"
      }
    },
    "required": [
      "type",
      "feature",
      "name",
      "input"
    ],
    "type": "object"
  },
  {
    "description": "A sketch dimension (`constraint` is its id).",
    "properties": {
      "constraint": {
        "type": "string"
      },
      "feature": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "type": {
        "const": "dimension",
        "type": "string"
      }
    },
    "required": [
      "type",
      "feature",
      "name",
      "constraint"
    ],
    "type": "object"
  },
  {
    "description": "A configured column or an expression saved in a configuration row.",
    "properties": {
      "column": {
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "row": {
        "type": [
          "string",
          "null"
        ]
      },
      "type": {
        "const": "configuration",
        "type": "string"
      }
    },
    "required": [
      "type",
      "row",
      "column"
    ],
    "type": "object"
  },
  {
    "description": "A joint's offset, angle or value, or a motion link's gear, rack or screw length (`input`\nsays which).",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "input": {
        "type": "string"
      },
      "joint": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "name": {
        "type": "string"
      },
      "type": {
        "const": "joint",
        "type": "string"
      }
    },
    "required": [
      "type",
      "joint",
      "name",
      "input"
    ],
    "type": "object"
  },
  {
    "description": "A component's quantity in bills of materials (its `bom_quantity`).",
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
      "name": {
        "type": "string"
      },
      "type": {
        "const": "quantity",
        "type": "string"
      }
    },
    "required": [
      "type",
      "component",
      "name"
    ],
    "type": "object"
  },
  {
    "description": "A sheet metal or plastic rule's value (`kind` says which, `field` which value).",
    "properties": {
      "field": {
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "type": {
        "const": "rule",
        "type": "string"
      }
    },
    "required": [
      "type",
      "kind",
      "name",
      "field"
    ],
    "type": "object"
  },
  {
    "description": "The plane a canvas lies on (`input` is its label, e.g. `Offset`).",
    "properties": {
      "canvas": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "input": {
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "type": {
        "const": "canvas",
        "type": "string"
      }
    },
    "required": [
      "type",
      "canvas",
      "name",
      "input"
    ],
    "type": "object"
  },
  {
    "description": "The plane a mirrored occurrence is placed across (`input` is its label, e.g. `Offset`).",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "input": {
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "occurrence": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "const": "mirror",
        "type": "string"
      }
    },
    "required": [
      "type",
      "occurrence",
      "name",
      "input"
    ],
    "type": "object"
  },
  {
    "description": "An occurrence moved by an expression (`input` names the axis, e.g. `translate y`).",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "input": {
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "occurrence": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "const": "occurrence",
        "type": "string"
      }
    },
    "required": [
      "type",
      "occurrence",
      "name",
      "input"
    ],
    "type": "object"
  },
  {
    "description": "A part number built from an expression (its `part_number_expression`): a component's, or\nthe design's own (component 0).",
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
      "name": {
        "type": "string"
      },
      "type": {
        "const": "part_number",
        "type": "string"
      }
    },
    "required": [
      "type",
      "component",
      "name"
    ],
    "type": "object"
  }
]
```

**0.74.0**

```json
[
  {
    "description": "Another parameter's expression (a stored one or a feature input).",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "type": {
        "const": "parameter",
        "type": "string"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "description": "A feature input (`input` is its label, e.g. `Distance`).",
    "properties": {
      "feature": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "input": {
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "type": {
        "const": "feature",
        "type": "string"
      }
    },
    "required": [
      "type",
      "feature",
      "name",
      "input"
    ],
    "type": "object"
  },
  {
    "description": "A sketch dimension (`constraint` is its id).",
    "properties": {
      "constraint": {
        "type": "string"
      },
      "feature": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "type": {
        "const": "dimension",
        "type": "string"
      }
    },
    "required": [
      "type",
      "feature",
      "name",
      "constraint"
    ],
    "type": "object"
  },
  {
    "description": "A configured column or an expression saved in a configuration row.",
    "properties": {
      "column": {
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "row": {
        "type": [
          "string",
          "null"
        ]
      },
      "type": {
        "const": "configuration",
        "type": "string"
      }
    },
    "required": [
      "type",
      "row",
      "column"
    ],
    "type": "object"
  },
  {
    "description": "A joint's offset, angle or value, or a motion link's gear, rack or screw length (`input`\nsays which).",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "input": {
        "type": "string"
      },
      "joint": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "name": {
        "type": "string"
      },
      "type": {
        "const": "joint",
        "type": "string"
      }
    },
    "required": [
      "type",
      "joint",
      "name",
      "input"
    ],
    "type": "object"
  },
  {
    "description": "A component's quantity in bills of materials (its `bom_quantity`).",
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
      "name": {
        "type": "string"
      },
      "type": {
        "const": "quantity",
        "type": "string"
      }
    },
    "required": [
      "type",
      "component",
      "name"
    ],
    "type": "object"
  },
  {
    "description": "A sheet metal or plastic rule's value (`kind` says which, `field` which value).",
    "properties": {
      "field": {
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "type": {
        "const": "rule",
        "type": "string"
      }
    },
    "required": [
      "type",
      "kind",
      "name",
      "field"
    ],
    "type": "object"
  },
  {
    "description": "The plane a canvas lies on (`input` is its label, e.g. `Offset`).",
    "properties": {
      "canvas": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "input": {
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "type": {
        "const": "canvas",
        "type": "string"
      }
    },
    "required": [
      "type",
      "canvas",
      "name",
      "input"
    ],
    "type": "object"
  },
  {
    "description": "The plane a mirrored occurrence is placed across (`input` is its label, e.g. `Offset`).",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "input": {
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "occurrence": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "const": "mirror",
        "type": "string"
      }
    },
    "required": [
      "type",
      "occurrence",
      "name",
      "input"
    ],
    "type": "object"
  },
  {
    "description": "An occurrence moved by an expression (`input` names the axis, e.g. `translate y`).",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "input": {
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "occurrence": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "const": "occurrence",
        "type": "string"
      }
    },
    "required": [
      "type",
      "occurrence",
      "name",
      "input"
    ],
    "type": "object"
  },
  {
    "description": "A saved plane's distance from its support.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "plane": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "section": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "const": "section",
        "type": "string"
      }
    },
    "required": [
      "type",
      "section",
      "name",
      "plane"
    ],
    "type": "object"
  },
  {
    "description": "A part number built from an expression (its `part_number_expression`): a component's, or\nthe design's own (component 0).",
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
      "name": {
        "type": "string"
      },
      "type": {
        "const": "part_number",
        "type": "string"
      }
    },
    "required": [
      "type",
      "component",
      "name"
    ],
    "type": "object"
  },
  {
    "description": "A weld sized by an expression (`field` says which of its settings, e.g. `size.a`).",
    "properties": {
      "field": {
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "type": {
        "const": "weld",
        "type": "string"
      },
      "weld": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "type",
      "weld",
      "name",
      "field"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
