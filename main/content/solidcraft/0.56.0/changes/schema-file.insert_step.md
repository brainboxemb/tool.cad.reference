{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "file.insert_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-file.insert_step.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/file.insert_step.md)

[Current command](../commands/file.insert_step.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/ComponentRef ` | **Not present** | ` {"description": "A component's id (a number) or its name.", "type": ["number", "string"]} ` |
| ` /$defs/Direction3 ` | See value pair 2 | See value pair 2 |
| ` /$defs/MoveAngle ` | **Not present** | ` {"description": "An angle in radians (a number) or an angle expression such as \"30 deg\".", "type": ["number", "string"]} ` |
| ` /$defs/Point3 ` | See value pair 4 | See value pair 4 |
| ` /$defs/Translation ` | See value pair 5 | See value pair 5 |
| ` /properties/angle ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/MoveAngle"}, {"type": "null"}], "description": "Importer placement, as component.insert_design accepts it."} ` |
| ` /properties/axis ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Direction3"}, {"type": "null"}], "description": "Importer placement, as component.insert_design accepts it."} ` |
| ` /properties/format ` | **Not present** | ` {"default": null, "description": "Importer id; applies only to files outside the built-in STEP family.", "type": ["string", "null"]} ` |
| ` /properties/options ` | **Not present** | ` {"additionalProperties": true, "default": null, "description": "Options passed to the importer.", "type": ["object", "null"]} ` |
| ` /properties/origin ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Point3"}, {"type": "null"}], "description": "Importer placement, as component.insert_design accepts it."} ` |
| ` /properties/parent ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/ComponentRef"}, {"type": "null"}], "description": "Importer placement, as component.insert_design accepts it."} ` |
| ` /properties/path/description ` | `` "The file to insert: `.step`, `.stp`, `.igs`, `.iges`, `.fcstd` or `.3dm` (any case), not\nblank and fewer than 4096 UTF-8 bytes. Any other kind of file is refused." `` | `` "The file to insert: `.step`, `.stp`, `.igs`, `.iges`, `.fcstd` or `.3dm` (any case), not\nblank and fewer than 4096 UTF-8 bytes; also accepts files an installed importer reads." `` |
| ` /properties/translate ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Translation"}, {"type": "null"}], "description": "Importer placement, as component.insert_design accepts it."} ` |

#### Value pair 2: ` /$defs/Direction3 `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "anyOf": [
    {
      "items": {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "properties": {
        "x": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "y": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "z": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        }
      },
      "required": [
        "x",
        "y",
        "z"
      ],
      "type": "object"
    }
  ],
  "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
}
```

#### Value pair 4: ` /$defs/Point3 `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "anyOf": [
    {
      "items": {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "properties": {
        "x": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "y": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "z": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        }
      },
      "required": [
        "x",
        "y",
        "z"
      ],
      "type": "object"
    }
  ],
  "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
}
```

#### Value pair 5: ` /$defs/Translation `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "anyOf": [
    {
      "items": {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "properties": {
        "x": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "y": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "z": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        }
      },
      "required": [
        "x",
        "y",
        "z"
      ],
      "type": "object"
    }
  ],
  "description": "A distance in mm, as [x, y, z] or {\"x\", \"y\", \"z\"}."
}
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/InsertDesignResult ` | See value pair 1 | See value pair 1 |
| ` /$defs/StepImportHeader ` | See value pair 2 | See value pair 2 |
| ` /$defs/StepInserted ` | See value pair 3 | See value pair 3 |
| ` /anyOf ` | **Not present** | ` [{"$ref": "#/$defs/StepInserted"}, {"$ref": "#/$defs/InsertDesignResult"}] ` |
| ` /description ` | `` "What `file.insert_step` returns." `` | ` "Built-in files return the STEP reply; importer files return Insert Design's reply." ` |
| ` /properties ` | See value pair 6 | See value pair 6 |
| ` /required ` | ` ["path", "feature", "name", "bodies", "created_bodies", "warnings", "system", "content_sha256", "component", "component_name", "occurrence"] ` | **Not present** |
| ` /title ` | ` "StepInserted" ` | ` "InsertPartResult" ` |
| ` /type ` | ` "object" ` | **Not present** |

#### Value pair 1: ` /$defs/InsertDesignResult `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "anyOf": [
    {
      "description": "With `reuse`, a link to the file existed: only a new placement of its component.",
      "properties": {
        "component": {
          "description": "The linked component, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joints": {
          "description": "The design's joints made here for the new occurrence, when it was asked for flexible\nand the design has any.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "occurrence": {
          "description": "The new placement, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "warnings": {
          "description": "What of the call the link did not take, and what did not come across.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "occurrence",
        "component"
      ],
      "type": "object"
    },
    {
      "description": "A new component, linked to the file.",
      "properties": {
        "bodies": {
          "description": "The bodies the link brought in.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "component": {
          "description": "The new component, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "created_bodies": {
          "description": "The same bodies, as the commands that make bodies report them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "feature": {
          "description": "The Import feature that holds the bodies, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joints": {
          "description": "The design's joints made here, when the link is flexible and the design has any.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "name": {
          "description": "The component's name.",
          "type": "string"
        },
        "occurrence": {
          "description": "Its placement, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "path": {
          "description": "The file as the link stores it (relative to this design's folder when it is saved).\nEmpty when the design came from the session and has no file yet.",
          "type": "string"
        },
        "subcomponents": {
          "description": "The components made inside the new one for the design's own components, when it\nhas any.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "warnings": {
          "description": "What the design file gave that did not come in (such as mesh bodies).",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "component",
        "occurrence",
        "name",
        "feature",
        "path",
        "bodies",
        "created_bodies",
        "warnings"
      ],
      "type": "object"
    }
  ],
  "description": "What `component.insert_design` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "type": "object"
}
```

#### Value pair 2: ` /$defs/StepImportHeader `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "The STEP header fields a split writes into the top-level `.sc` as `step.import`.",
  "properties": {
    "authorization": {
      "type": "string"
    },
    "authors": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "description": {
      "type": "string"
    },
    "file_name": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "organizations": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "originating_system": {
      "type": "string"
    },
    "preprocessor_version": {
      "type": "string"
    },
    "schema": {
      "type": "string"
    },
    "time_stamp": {
      "type": "string"
    }
  },
  "required": [
    "file_name",
    "time_stamp",
    "authors",
    "organizations",
    "authorization",
    "schema",
    "originating_system",
    "preprocessor_version",
    "description"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/StepInserted `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "What `file.insert_step` returns for built-in files.",
  "properties": {
    "bodies": {
      "description": "The bodies the import made, by name.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "component": {
      "description": "The new component's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "component_name": {
      "description": "The new component's name.",
      "type": "string"
    },
    "content_sha256": {
      "description": "The SHA-256 of the file's exact bytes, as lower-case hex.",
      "type": "string"
    },
    "created_bodies": {
      "description": "The same names as `bodies`.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "envelope": {
      "description": "With `envelope`: the envelope body's name.",
      "type": [
        "string",
        "null"
      ]
    },
    "exporter": {
      "description": "The exporter the file names, and which way up its files are known to be (`y` or `z`). Only\nfor a program whose files are known to need standing up.",
      "type": [
        "string",
        "null"
      ]
    },
    "exporter_up": {
      "type": [
        "string",
        "null"
      ]
    },
    "feature": {
      "description": "The Import feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "features_added": {
      "description": "FreeCAD only, with `history: features` or `sketches`: the ids of the features the rebuild\nadded (with `sketches`, the sketches).",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "group": {
      "description": "With `folder: true`: the history folder the import's feature went into. Only for an\nassembly's import.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "history": {
      "description": "A FreeCAD file only: `\"features\"` when its sketches and features were rebuilt;\n`\"sketches\"` when its solids came in as one Import feature with its sketches beside them;\nabsent when its solids came in alone.",
      "type": [
        "string",
        "null"
      ]
    },
    "name": {
      "description": "The feature's name.",
      "type": "string"
    },
    "occurrence": {
      "description": "The component's occurrence in the active component; null when it has none.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The file, as given.",
      "type": "string"
    },
    "profile": {
      "anyOf": [
        {
          "$ref": "#/$defs/ProfileReport"
        },
        {
          "type": "null"
        }
      ],
      "description": "While the profiler records: the import's share of what it recorded, as `diagnostics.profile`\nreports it."
    },
    "rigid_members": {
      "description": "How many occurrences its rigid group holds together. Only when `subcomponents` is given.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "split_files": {
      "description": "With `split_to_files`: every `.sc` written, including `split_root`.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "split_root": {
      "description": "With `split_to_files`: the top assembly (or part) `.sc` that was written and inserted.",
      "type": [
        "string",
        "null"
      ]
    },
    "stand_up": {
      "description": "With `up: y`: the occurrence that was turned.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "step_import": {
      "anyOf": [
        {
          "$ref": "#/$defs/StepImportHeader"
        },
        {
          "type": "null"
        }
      ],
      "description": "The STEP header the file gives, for `split_to_files` to write into the top-level `.sc` as\n`step.import`. Only for a STEP file read by SolidCraft's own reader."
    },
    "subcomponents": {
      "description": "How many components were made below it (an assembly's parts and sub-assemblies). Only when\nthere are some.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "surface_bodies": {
      "description": "The bodies that came in as open surfaces of their faces because no closed solid could be made\nof them (they have no volume, so clearance and interference checks cannot see them), each with\nwhy. Only when there are some.",
      "items": {
        "$ref": "#/$defs/SurfaceBody"
      },
      "type": "array"
    },
    "system": {
      "description": "The program the file's header names as writing it.",
      "type": "string"
    },
    "transform": {
      "description": "With `matrix`: the import's placement in the active component after the move, as the design\nstores a placement: 4 rows of 4 numbers, its translation in the last row.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": "array"
      },
      "maxItems": 4,
      "minItems": 4,
      "type": [
        "array",
        "null"
      ]
    },
    "warnings": {
      "description": "What the file reader noticed and put right.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "path",
    "feature",
    "name",
    "bodies",
    "created_bodies",
    "warnings",
    "system",
    "content_sha256",
    "component",
    "component_name",
    "occurrence"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /properties `

**0.54.1**

```json
{
  "bodies": {
    "description": "The bodies the import made, by name.",
    "items": {
      "type": "string"
    },
    "type": "array"
  },
  "component": {
    "description": "The new component's id.",
    "format": "uint64",
    "minimum": 0,
    "type": "integer"
  },
  "component_name": {
    "description": "The new component's name.",
    "type": "string"
  },
  "content_sha256": {
    "description": "The SHA-256 of the file's exact bytes, as lower-case hex.",
    "type": "string"
  },
  "created_bodies": {
    "description": "The same names as `bodies`.",
    "items": {
      "type": "string"
    },
    "type": "array"
  },
  "envelope": {
    "description": "With `envelope`: the envelope body's name.",
    "type": [
      "string",
      "null"
    ]
  },
  "exporter": {
    "description": "The exporter the file names, and which way up its files are known to be (`y` or `z`). Only\nfor a program whose files are known to need standing up.",
    "type": [
      "string",
      "null"
    ]
  },
  "exporter_up": {
    "type": [
      "string",
      "null"
    ]
  },
  "feature": {
    "description": "The Import feature's id.",
    "format": "uint64",
    "minimum": 0,
    "type": "integer"
  },
  "features_added": {
    "description": "FreeCAD only, with `history: features` or `sketches`: the ids of the features the rebuild\nadded (with `sketches`, the sketches).",
    "items": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "type": [
      "array",
      "null"
    ]
  },
  "finished_sketch": {
    "description": "Name of the sketch finished before this edit started.",
    "type": "string"
  },
  "group": {
    "description": "With `folder: true`: the history folder the import's feature went into. Only for an\nassembly's import.",
    "format": "uint64",
    "minimum": 0,
    "type": [
      "integer",
      "null"
    ]
  },
  "history": {
    "description": "A FreeCAD file only: `\"features\"` when its sketches and features were rebuilt;\n`\"sketches\"` when its solids came in as one Import feature with its sketches beside them;\nabsent when its solids came in alone.",
    "type": [
      "string",
      "null"
    ]
  },
  "name": {
    "description": "The feature's name.",
    "type": "string"
  },
  "occurrence": {
    "description": "The component's occurrence in the active component; null when it has none.",
    "format": "uint64",
    "minimum": 0,
    "type": [
      "integer",
      "null"
    ]
  },
  "param_warnings": {
    "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
    "items": {
      "type": "string"
    },
    "type": "array"
  },
  "path": {
    "description": "The file, as given.",
    "type": "string"
  },
  "profile": {
    "anyOf": [
      {
        "$ref": "#/$defs/ProfileReport"
      },
      {
        "type": "null"
      }
    ],
    "description": "While the profiler records: the import's share of what it recorded, as `diagnostics.profile`\nreports it."
  },
  "rigid_members": {
    "description": "How many occurrences its rigid group holds together. Only when `subcomponents` is given.",
    "format": "uint",
    "minimum": 0,
    "type": [
      "integer",
      "null"
    ]
  },
  "split_files": {
    "description": "With `split_to_files`: every `.sc` written, including `split_root`.",
    "items": {
      "type": "string"
    },
    "type": [
      "array",
      "null"
    ]
  },
  "split_root": {
    "description": "With `split_to_files`: the top assembly (or part) `.sc` that was written and inserted.",
    "type": [
      "string",
      "null"
    ]
  },
  "stand_up": {
    "description": "With `up: y`: the occurrence that was turned.",
    "format": "uint64",
    "minimum": 0,
    "type": [
      "integer",
      "null"
    ]
  },
  "subcomponents": {
    "description": "How many components were made below it (an assembly's parts and sub-assemblies). Only when\nthere are some.",
    "format": "uint",
    "minimum": 0,
    "type": [
      "integer",
      "null"
    ]
  },
  "surface_bodies": {
    "description": "The bodies that came in as open surfaces of their faces because no closed solid could be made\nof them (they have no volume, so clearance and interference checks cannot see them), each with\nwhy. Only when there are some.",
    "items": {
      "$ref": "#/$defs/SurfaceBody"
    },
    "type": "array"
  },
  "system": {
    "description": "The program the file's header names as writing it.",
    "type": "string"
  },
  "transform": {
    "description": "With `matrix`: the import's placement in the active component after the move, as the design\nstores a placement: 4 rows of 4 numbers, its translation in the last row.",
    "items": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 4,
      "minItems": 4,
      "type": "array"
    },
    "maxItems": 4,
    "minItems": 4,
    "type": [
      "array",
      "null"
    ]
  },
  "warnings": {
    "description": "What the file reader noticed and put right.",
    "items": {
      "type": "string"
    },
    "type": "array"
  }
}
```

**0.56.0**

Not present.

Native metadata comparison only; runtime compatibility is not verified.
