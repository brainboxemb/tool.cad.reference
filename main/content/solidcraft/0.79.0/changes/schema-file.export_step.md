{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "file.export_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-file.export_step.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.export_step.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/StepEditionParam/description ` | ` "1 (ISO 10303-242:2014, the default), 3 (2022) or 4 (2025)" ` | ` "1 (ISO 10303-242:2014, the default), 2 (2020), 3 (2022) or 4 (2025)" ` |
| ` /$defs/StepEditionParam/enum ` | ` [1, 3, 4] ` | ` [1, 2, 3, 4] ` |
| ` /properties/check_uncertainty ` | **Not present** | ` {"default": null, "description": "Read the final AP242 file before replacing the destination. Refuse duplicate\nuncertainty names within a context or an inconclusive check. Default: false.", "type": ["boolean", "null"]} ` |
| ` /properties/dry_run ` | **Not present** | `` {"default": null, "description": "True, with `pmi: true`, answers what the export would say of the PMI, what it leaves out\nand why, without writing a file. Default: false.", "type": ["boolean", "null"]} `` |
| ` /properties/path/default ` | **Not present** | ` null ` |
| ` /properties/path/description ` | ` "The file to write." ` | `` "The file to write. Required, but with `dry_run`, which writes none." `` |
| ` /properties/path/type ` | ` "string" ` | ` ["string", "null"] ` |
| ` /required ` | ` ["path"] ` | **Not present** |

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/AttributeReport ` | See value pair 1 | See value pair 1 |
| ` /$defs/ExportResult ` | See value pair 2 | See value pair 2 |
| ` /$defs/FileState ` | See value pair 3 | See value pair 3 |
| ` /$defs/JointReadBack ` | See value pair 4 | See value pair 4 |
| ` /$defs/JointReport ` | See value pair 5 | See value pair 5 |
| ` /$defs/JointSettingsReport ` | See value pair 6 | See value pair 6 |
| ` /$defs/JointState ` | **Not present** | ` {"description": "Whether a joint is part of the run or the file.", "enum": ["simulated", "written", "left_out"], "type": "string"} ` |
| ` /$defs/MotionSense ` | See value pair 8 | See value pair 8 |
| ` /$defs/MovingSide ` | See value pair 9 | See value pair 9 |
| ` /$defs/PositiveMotion ` | See value pair 10 | See value pair 10 |
| ` /$defs/ReadState ` | See value pair 11 | See value pair 11 |
| ` /$defs/SettingName ` | **Not present** | ` {"description": "A saved number of a joint value.", "enum": ["damping", "friction", "armature", "effort_limit", "speed_limit", "drive_stiffness", "drive_damping", "drive_target", "lower_limit", "upper_limit"], "type": "string"} ` |
| ` /$defs/SettingReport ` | See value pair 13 | See value pair 13 |
| ` /$defs/SettingRole ` | See value pair 14 | See value pair 14 |
| ` /$defs/SettingSource ` | See value pair 15 | See value pair 15 |
| ` /$defs/SettingsOf ` | See value pair 16 | See value pair 16 |
| ` /$defs/SideReport ` | See value pair 17 | See value pair 17 |
| ` /$defs/SidesRead ` | See value pair 18 | See value pair 18 |
| ` /$defs/StepDryRun ` | See value pair 19 | See value pair 19 |
| ` /$defs/StepEditionParam ` | **Not present** | ` {"description": "1 (ISO 10303-242:2014, the default), 2 (2020), 3 (2022) or 4 (2025)", "enum": [1, 2, 3, 4], "type": "integer"} ` |
| ` /$defs/ValueInput ` | See value pair 21 | See value pair 21 |
| ` /$defs/ValueReport ` | See value pair 22 | See value pair 22 |
| ` /anyOf ` | **Not present** | `` [{"$ref": "#/$defs/ExportResult", "description": "The file written."}, {"$ref": "#/$defs/StepDryRun", "description": "With `dry_run`: what the file would hold."}] `` |
| ` /description ` | `` "What `file.export_step`, `file.export_stl`, `file.export_3mf` and `file.export_obj` return." `` | `` "What `file.export_step` returns." `` |
| ` /properties ` | See value pair 25 | See value pair 25 |
| ` /required ` | ` ["path", "bytes", "format"] ` | **Not present** |
| ` /title ` | ` "ExportResult" ` | ` "StepExportResult" ` |
| ` /type ` | ` "object" ` | **Not present** |

#### Value pair 1: ` /$defs/AttributeReport `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "An OpenUSD attribute that holds a setting.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "found": {
      "description": "With `read_back`: the value found, in the setting's `unit`.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "name": {
      "type": "string"
    },
    "read_back": {
      "anyOf": [
        {
          "$ref": "#/$defs/ReadState"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `read_back`: whether the file read again holds the value."
    }
  },
  "required": [
    "name"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/ExportResult `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "What `file.export_step`, `file.export_stl`, `file.export_3mf` and `file.export_obj` return.",
  "properties": {
    "ap242_edition": {
      "anyOf": [
        {
          "$ref": "#/$defs/StepEditionParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "STEP with `ap242_edition`: the edition the file declares."
    },
    "bytes": {
      "description": "Its size in bytes.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "files": {
      "description": "OBJ only: every file written, the material library first and the mesh file last.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "description": "The format written: Step, StlBinary, ThreeMf or Obj (and for `file.export` and\n`file.save_mesh` also StlAscii or ThreeMfTagged, and for `file.export` also Design, Glb, Usd\nand Rhino).",
      "type": "string"
    },
    "joint_settings": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointSettingsReport"
        },
        {
          "type": "null"
        }
      ],
      "description": "`file.export` of OpenUSD with `physics: true`, when it writes the physics: the saved settings\nof the joints and where the file holds each."
    },
    "modelled_threads": {
      "description": "`file.export` with `model_threads`: how many thread features were modelled in the copy the\nfile is written from, those on bodies `bodies` leaves out included (a thread does not always\nrecord its body).",
      "format": "uint",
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
      "description": "The file written.",
      "type": "string"
    },
    "pmi": {
      "anyOf": [
        {
          "$ref": "#/$defs/PmiWritten"
        },
        {
          "type": "null"
        }
      ],
      "description": "STEP with `pmi: true`: the semantic PMI written and what was not."
    },
    "print_faces": {
      "description": "With `lay_on_print_faces` only: the bodies that were written laid on their print face.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "skipped": {
      "description": "Bodies that could not be meshed and were skipped in the export (#18780).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "stamp": {
      "anyOf": [
        {
          "$ref": "#/$defs/StampReport"
        },
        {
          "type": "null"
        }
      ],
      "description": "STEP with `stamp: true`: the provenance stamp its header carries."
    },
    "warnings": {
      "description": "STL, OBJ and 3MF: a warning for each face the mesh path left short of its smallest angle\nor chord tolerance (and each edge whose sampling stopped off it), led by its body's name.\nWith `lay_on_print_faces`, also one for each body that has a print face but was written\nas it lies.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "path",
    "bytes",
    "format"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/FileState `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "How far an exported file was checked.",
  "oneOf": [
    {
      "const": "written",
      "description": "Written, not read again.",
      "type": "string"
    },
    {
      "const": "read_back",
      "description": "Written and read again (`read_back: true`): each attribute says what was found.",
      "type": "string"
    }
  ]
}
```

#### Value pair 4: ` /$defs/JointReadBack `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "A joint found in a file read again.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "parts": {
      "description": "The parts it joins (`physics:body0`, then `physics:body1`; empty for the world).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "positive": {
      "anyOf": [
        {
          "$ref": "#/$defs/PositiveMotion"
        },
        {
          "type": "null"
        }
      ],
      "description": "What a growing value moves in the file, where the design says the same of its one value."
    },
    "prim": {
      "description": "Its prim; none when the file does not hold the joint.",
      "type": [
        "string",
        "null"
      ]
    },
    "sides": {
      "$ref": "#/$defs/SidesRead"
    }
  },
  "required": [
    "sides"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /$defs/JointReport `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "A read-only breakdown of one joint.",
  "properties": {
    "child": {
      "$ref": "#/$defs/SideReport",
      "description": "Side B: a positive value moves it against the parent."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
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
    "parent": {
      "$ref": "#/$defs/SideReport",
      "description": "Side A."
    },
    "read_back": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointReadBack"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `read_back`: the joint as the file holds it."
    },
    "reason": {
      "description": "Why it is left out.",
      "type": [
        "string",
        "null"
      ]
    },
    "state": {
      "$ref": "#/$defs/JointState"
    },
    "type": {
      "description": "revolute, slider, cylindrical, …",
      "type": "string"
    },
    "values": {
      "description": "Its values, one for each degree of freedom; none for a rigid joint.",
      "items": {
        "$ref": "#/$defs/ValueReport"
      },
      "type": "array"
    }
  },
  "required": [
    "joint",
    "name",
    "type",
    "state",
    "parent",
    "child"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /$defs/JointSettingsReport `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "Every joint of the assembly with its saved settings, value by value. Read-only: it changes\nneither the run nor the file.",
  "properties": {
    "collision": {
      "$ref": "#/$defs/SettingRole",
      "description": "What the bodies' collision shapes (`body.collision`) do."
    },
    "file": {
      "anyOf": [
        {
          "$ref": "#/$defs/FileState"
        },
        {
          "type": "null"
        }
      ],
      "description": "An export: whether the file was read again. `written` says only that the file holds the\nvalues, not what a simulator does with them."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "joints": {
      "items": {
        "$ref": "#/$defs/JointReport"
      },
      "type": "array"
    },
    "of": {
      "$ref": "#/$defs/SettingsOf"
    }
  },
  "required": [
    "of",
    "collision",
    "joints"
  ],
  "type": "object"
}
```

#### Value pair 8: ` /$defs/MotionSense `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "How a joint value moves.",
  "oneOf": [
    {
      "const": "turns_right_handed",
      "description": "Turns right-handed about the axis.",
      "type": "string"
    },
    {
      "const": "slides_along",
      "description": "Slides along the axis.",
      "type": "string"
    }
  ]
}
```

#### Value pair 9: ` /$defs/MovingSide `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "The side of a joint that moves as its value grows.",
  "oneOf": [
    {
      "const": "child",
      "description": "The child: the parent is fixed.",
      "type": "string"
    },
    {
      "const": "parent",
      "description": "The parent: the child is fixed.",
      "type": "string"
    },
    {
      "const": "child_against_parent",
      "description": "The child against the parent: neither is fixed.",
      "type": "string"
    }
  ]
}
```

#### Value pair 10: ` /$defs/PositiveMotion `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "What moves in the world as a joint value grows. Two joints that differ only in which side is\nthe parent have opposite axes and opposite values for one motion.",
  "properties": {
    "axis": {
      "description": "The axis, a world unit vector.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "moves": {
      "$ref": "#/$defs/MovingSide"
    },
    "origin": {
      "description": "The joint's origin on its parent, world mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "sense": {
      "$ref": "#/$defs/MotionSense"
    }
  },
  "required": [
    "moves",
    "sense",
    "axis",
    "origin"
  ],
  "type": "object"
}
```

#### Value pair 11: ` /$defs/ReadState `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "What reading a file again found of a value.",
  "oneOf": [
    {
      "const": "same",
      "description": "The same number, to the file's single precision.",
      "type": "string"
    },
    {
      "const": "different",
      "description": "Another number.",
      "type": "string"
    },
    {
      "const": "missing",
      "description": "None.",
      "type": "string"
    }
  ]
}
```

#### Value pair 13: ` /$defs/SettingReport `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "One setting of a joint value.",
  "properties": {
    "attributes": {
      "description": "The OpenUSD attributes that hold it. OpenUSD states angles in degrees, so the numbers in\nthe file differ from `effective`.",
      "items": {
        "$ref": "#/$defs/AttributeReport"
      },
      "type": "array"
    },
    "effective": {
      "description": "The number that acted in the run or that the file holds; none when the setting did\nnothing there.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "note": {
      "type": [
        "string",
        "null"
      ]
    },
    "role": {
      "$ref": "#/$defs/SettingRole"
    },
    "saved": {
      "description": "The number the design saves; none when it was worked out.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "setting": {
      "$ref": "#/$defs/SettingName"
    },
    "source": {
      "$ref": "#/$defs/SettingSource"
    },
    "unit": {
      "description": "Of `saved`, `effective` and the values read back.",
      "type": "string"
    }
  },
  "required": [
    "setting",
    "unit",
    "source",
    "role"
  ],
  "type": "object"
}
```

#### Value pair 14: ` /$defs/SettingRole `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "What became of a setting.",
  "oneOf": [
    {
      "const": "applied",
      "description": "The run used it: `effective` acted on the motion.",
      "type": "string"
    },
    {
      "const": "warning_only",
      "description": "The run did not use it, and only warns about it.",
      "type": "string"
    },
    {
      "const": "export_only",
      "description": "The run did not use it; an OpenUSD physics export of the joint writes it.",
      "type": "string"
    },
    {
      "const": "written",
      "description": "The file holds it. This does not say that a simulator uses it.",
      "type": "string"
    },
    {
      "const": "not_used",
      "description": "Neither the run nor an OpenUSD physics export takes it.",
      "type": "string"
    },
    {
      "const": "left_out",
      "description": "The file does not hold it.",
      "type": "string"
    },
    {
      "const": "unsupported",
      "description": "The saved number is out of the range a joint can hold, so it is ignored.",
      "type": "string"
    }
  ]
}
```

#### Value pair 15: ` /$defs/SettingSource `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "Where the effective value comes from.",
  "oneOf": [
    {
      "const": "joint_dynamics",
      "description": "Saved with `joint.dynamics`.",
      "type": "string"
    },
    {
      "const": "joint_limits",
      "description": "Saved with `joint.limits`.",
      "type": "string"
    },
    {
      "const": "motion_link",
      "description": "The range of the joint that drives it, through a motion link: the joint saves none.",
      "type": "string"
    }
  ]
}
```

#### Value pair 16: ` /$defs/SettingsOf `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "What the settings were worked out for.",
  "oneOf": [
    {
      "const": "run",
      "description": "A `motion.simulate` run.",
      "type": "string"
    },
    {
      "const": "openusd_export",
      "description": "An OpenUSD file with physics.",
      "type": "string"
    }
  ]
}
```

#### Value pair 17: ` /$defs/SideReport `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "One side of a joint.",
  "properties": {
    "collision_shapes": {
      "additionalProperties": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "description": "How many bodies of its component have each collision shape (auto, mesh, box, …).",
      "type": "object"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fixed": {
      "description": "Whether it stays put: grounded, or tied to something that is.",
      "type": "boolean"
    },
    "merged_count": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "merged_with": {
      "description": "Other occurrences that are one body with it (at most 16; `merged_count` counts them all).\nAn export writes each placement as a body of its own.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "occurrence": {
      "description": "0 for the design itself.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "path": {
      "description": "The occurrence names from the top of the assembly down (`/` between); empty for the design\nitself.",
      "type": "string"
    }
  },
  "required": [
    "occurrence",
    "path",
    "fixed",
    "merged_count",
    "collision_shapes"
  ],
  "type": "object"
}
```

#### Value pair 18: ` /$defs/SidesRead `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "How the two sides of a joint read from a file compare with the design's.",
  "oneOf": [
    {
      "enum": [
        "missing"
      ],
      "type": "string"
    },
    {
      "const": "same",
      "description": "The same parent and child, their frames in the same places.",
      "type": "string"
    },
    {
      "const": "swapped",
      "description": "Parent and child changed places: the values count the other way.",
      "type": "string"
    },
    {
      "const": "different",
      "description": "Other parts, or frames in other places.",
      "type": "string"
    }
  ]
}
```

#### Value pair 19: ` /$defs/StepDryRun `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "What `file.export_step` with `dry_run: true` returns: the export's reply without a file.",
  "properties": {
    "ap242_edition": {
      "description": "With `ap242_edition`: the edition the file would declare.",
      "format": "uint8",
      "maximum": 255,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "dry_run": {
      "description": "Always true: no file was written.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "description": "Always Step.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "pmi": {
      "$ref": "#/$defs/PmiWritten",
      "description": "The semantic PMI the file would hold and what it would leave out, as the export's reply says it."
    },
    "skipped": {
      "description": "Bodies the file would leave out: mesh bodies.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "warnings": {
      "description": "A line for each body left out, with why. What the export finds while it writes is not here.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "dry_run",
    "format",
    "pmi"
  ],
  "type": "object"
}
```

#### Value pair 21: ` /$defs/ValueInput `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "What acts on a joint value beside gravity and contact with its limits.",
  "oneOf": [
    {
      "const": "imposed_motion",
      "description": "A drive of the run: the value follows a profile whatever effort that takes.",
      "type": "string"
    },
    {
      "const": "motor",
      "description": "A motor of the run: a given effort, and the motion that follows from it.",
      "type": "string"
    },
    {
      "const": "joint_spring",
      "description": "A joint spring of the run.",
      "type": "string"
    },
    {
      "const": "motion_link",
      "description": "A motion link that this value follows.",
      "type": "string"
    },
    {
      "const": "position_drive",
      "description": "The saved position drive, written in the file.",
      "type": "string"
    }
  ]
}
```

#### Value pair 22: ` /$defs/ValueReport `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "One value (degree of freedom) of a joint.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "index": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "inputs": {
      "description": "What drives it.",
      "items": {
        "$ref": "#/$defs/ValueInput"
      },
      "type": "array"
    },
    "name": {
      "description": "angle, distance, …",
      "type": "string"
    },
    "not_saved": {
      "description": "The settings it saves nothing for.",
      "items": {
        "$ref": "#/$defs/SettingName"
      },
      "type": "array"
    },
    "positive": {
      "anyOf": [
        {
          "$ref": "#/$defs/PositiveMotion"
        },
        {
          "type": "null"
        }
      ],
      "description": "What a growing value moves; none where neither side can move or the value has no axis of\nits own (a ball joint's)."
    },
    "settings": {
      "description": "The settings it saves, and those worked out for it.",
      "items": {
        "$ref": "#/$defs/SettingReport"
      },
      "type": "array"
    },
    "unit": {
      "description": "deg or mm.",
      "type": "string"
    },
    "value": {
      "description": "Where it stands (deg or mm).",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "index",
    "name",
    "value",
    "unit"
  ],
  "type": "object"
}
```

#### Value pair 25: ` /properties `

**0.77.0**

```json
{
  "ap242_edition": {
    "description": "STEP with `ap242_edition`: the edition the file declares.",
    "format": "uint8",
    "maximum": 255,
    "minimum": 0,
    "type": [
      "integer",
      "null"
    ]
  },
  "bytes": {
    "description": "Its size in bytes.",
    "format": "uint",
    "minimum": 0,
    "type": "integer"
  },
  "files": {
    "description": "OBJ only: every file written, the material library first and the mesh file last.",
    "items": {
      "type": "string"
    },
    "type": "array"
  },
  "finished_sketch": {
    "description": "Name of the sketch finished before this edit started.",
    "type": "string"
  },
  "format": {
    "description": "The format written: Step, StlBinary, ThreeMf or Obj (and for `file.export` and\n`file.save_mesh` also StlAscii or ThreeMfTagged, and for `file.export` also Design, Glb, Usd\nand Rhino).",
    "type": "string"
  },
  "modelled_threads": {
    "description": "`file.export` with `model_threads`: how many thread features were modelled in the copy the\nfile is written from, those on bodies `bodies` leaves out included (a thread does not always\nrecord its body).",
    "format": "uint",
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
    "description": "The file written.",
    "type": "string"
  },
  "pmi": {
    "anyOf": [
      {
        "$ref": "#/$defs/PmiWritten"
      },
      {
        "type": "null"
      }
    ],
    "description": "STEP with `pmi: true`: the semantic PMI written and what was not."
  },
  "print_faces": {
    "description": "With `lay_on_print_faces` only: the bodies that were written laid on their print face.",
    "items": {
      "type": "string"
    },
    "type": "array"
  },
  "skipped": {
    "description": "Bodies that could not be meshed and were skipped in the export (#18780).",
    "items": {
      "type": "string"
    },
    "type": "array"
  },
  "stamp": {
    "anyOf": [
      {
        "$ref": "#/$defs/StampReport"
      },
      {
        "type": "null"
      }
    ],
    "description": "STEP with `stamp: true`: the provenance stamp its header carries."
  },
  "warnings": {
    "description": "STL, OBJ and 3MF: a warning for each face the mesh path left short of its smallest angle\nor chord tolerance (and each edge whose sampling stopped off it), led by its body's name.\nWith `lay_on_print_faces`, also one for each body that has a print face but was written\nas it lies.",
    "items": {
      "type": "string"
    },
    "type": "array"
  }
}
```

**0.79.0**

Not present.

Native metadata comparison only; runtime compatibility is not verified.
