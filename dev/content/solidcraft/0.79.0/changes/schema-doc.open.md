{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "doc.open — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-doc.open.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/doc.open.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/DesignUnits ` | **Not present** | ` {"description": "The units the design shows lengths in.", "enum": ["mm", "cm", "m", "in", "ft"], "type": "string"} ` |
| ` /$defs/SvgPlacement/properties/flip_x ` | **Not present** | ` {"description": "Mirror left to right about the anchor before turning. Default: false.", "type": ["boolean", "null"]} ` |
| ` /$defs/SvgPlacement/properties/flip_y ` | **Not present** | ` {"description": "Mirror top to bottom about the anchor before turning. Default: false.", "type": ["boolean", "null"]} ` |
| ` /properties/design_units ` | See value pair 4 | See value pair 4 |
| ` /properties/unlocked ` | See value pair 5 | See value pair 5 |

#### Value pair 4: ` /properties/design_units `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/DesignUnits"
    },
    {
      "type": "null"
    }
  ],
  "description": "For a file of another kind that SolidCraft reads itself: the units the new design it opens as\nshows lengths in and reads a bare number in; the bodies keep their size. Refused for a\ndesign, its backup or a drawing, which keep their own, for a file an importer plugin opens,\nand with `split_to_files`. Default: mm."
}
```

#### Value pair 5: ` /properties/unlocked `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "default": null,
  "description": "For an imported assembly (a STEP, IGES, glTF file and the like): true leaves its parts free,\nas `component.unlock` does, so each can be moved at once. Ignored for other files and with\n`split_to_files`. Default: false: a rigid group holds them where the file has them.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/OpenedDrawing/properties/warnings ` | **Not present** | ` {"description": "Warnings from the drawing importer (for example, unmirrored text letters on a single flip).", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/OpenedFile/properties/step_tasks ` | **Not present** | `` {"description": "Source work instructions from an AP242 Edition 4 text file. See `file.insert_step`.", "items": {"$ref": "#/$defs/StepTask"}, "type": "array"} `` |
| ` /$defs/PmiRead/properties/table_sources ` | **Not present** | ` {"description": "Source records of STEP tables, without applying defaults or adding annotations.", "items": {"$ref": "#/$defs/PmiTableSource"}, "type": "array"} ` |
| ` /$defs/PmiTableLink ` | See value pair 4 | See value pair 4 |
| ` /$defs/PmiTableMeasure ` | See value pair 5 | See value pair 5 |
| ` /$defs/PmiTableSource ` | See value pair 6 | See value pair 6 |
| ` /$defs/StepTask ` | See value pair 7 | See value pair 7 |

#### Value pair 4: ` /$defs/PmiTableLink `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "One link. A target outside the table records may name a dimension, unit, view or shape.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "problem": {
      "description": "Why this reference is unresolved.",
      "type": [
        "string",
        "null"
      ]
    },
    "role": {
      "description": "Role within its owner, such as row, cell, dimension or range.",
      "type": "string"
    },
    "target": {
      "description": "File instance number when the slot contains a reference.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "role"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /$defs/PmiTableMeasure `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "A measure in the original file, with its own unit.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "quantity": {
      "description": "Type of the measure.",
      "type": "string"
    },
    "unit": {
      "description": "Stated unit name or SI prefix and base.",
      "type": "string"
    },
    "unit_id": {
      "description": "Source record of the unit.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "value": {
      "description": "Number before unit conversion.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "quantity",
    "value",
    "unit_id",
    "unit"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /$defs/PmiTableSource `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "One instance of the source file. IDs are local to this file, not model IDs.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "STEP instance number.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "kind": {
      "description": "Long STEP entity name.",
      "type": "string"
    },
    "links": {
      "description": "Outgoing references, preserving the slots of missing members.",
      "items": {
        "$ref": "#/$defs/PmiTableLink"
      },
      "type": "array"
    },
    "measure": {
      "anyOf": [
        {
          "$ref": "#/$defs/PmiTableMeasure"
        },
        {
          "type": "null"
        }
      ],
      "description": "A value in its source unit, never an effective tolerance."
    },
    "name": {
      "description": "Name of the item, representation or relationship.",
      "type": [
        "string",
        "null"
      ]
    },
    "ordered": {
      "description": "True for a list, false for a set. Absent when unknown or inapplicable.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "problem": {
      "description": "Why the instance itself is incomplete or ambiguous.",
      "type": [
        "string",
        "null"
      ]
    },
    "referenced_by": {
      "description": "Source records here that explicitly refer to this one. Empty without a known association.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "text": {
      "description": "Description of a text item.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "id",
    "kind",
    "links",
    "referenced_by"
  ],
  "type": "object"
}
```

#### Value pair 7: ` /$defs/StepTask `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "A supplied task, relationship, condition or target. References never denote design objects.",
  "properties": {
    "cycle": {
      "description": "For links in cycles: `loop_return` leaving a loop element, or `unmarked` for a cycle without one.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "Part 21 entity number within this file.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "issues": {
      "description": "Missing and unsupported references or invalid records. Conditions are never evaluated.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "kind": {
      "description": "STEP entity type, including the distinction between concurrent and simultaneous groups.",
      "type": "string"
    },
    "references": {
      "additionalProperties": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "description": "Named references, each with one entity number or the members of a SET in id order.",
      "type": "object"
    },
    "source_file": {
      "description": "For STEP XML, the selected part file relative to the assembly. All references stay in that file.",
      "type": [
        "string",
        "null"
      ]
    },
    "text": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "Literal attributes, including relationship names and condition descriptions.",
      "type": "object"
    }
  },
  "required": [
    "id",
    "kind",
    "text",
    "references",
    "issues"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
