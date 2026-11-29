{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "file.revert_saved — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-file.revert_saved.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/file.revert_saved.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Read the active design again from the file it was opened or saved as, as File > Revert to\nSaved does. It takes nothing and never asks: unsaved changes are lost.",
    "title": "RevertSavedParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ImportedDesign": {
        "description": "What an importer made: the new design, and what it could not carry over.",
        "properties": {
          "bodies": {
            "description": "How many bodies it has.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "errors": {
            "description": "How many of them failed to evaluate.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "features": {
            "description": "How many features the design has.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "format": {
            "description": "The importer that read it, as `plugin_id.entry`.",
            "type": "string"
          },
          "loss_report": {
            "$ref": "#/$defs/LossReport",
            "description": "What could not be carried over: a summary and one item per loss."
          },
          "name": {
            "description": "The new design's name.",
            "type": "string"
          },
          "param_warnings": {
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "path": {
            "description": "The file imported.",
            "type": "string"
          },
          "plugin": {
            "description": "That importer plugin's name.",
            "type": "string"
          }
        },
        "required": [
          "path",
          "format",
          "plugin",
          "name",
          "features",
          "errors",
          "bodies",
          "loss_report"
        ],
        "type": "object"
      },
      "LossItem": {
        "additionalProperties": false,
        "description": "One thing an importer could not carry over as it was.",
        "properties": {
          "code": {
            "description": "The importer's stable code for this kind of loss, for bug reports. Shown under Details.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "message": {
            "type": "string"
          },
          "severity": {
            "$ref": "#/$defs/LossSeverity"
          },
          "subject": {
            "default": "",
            "description": "What it is about: a feature, body or part name. May be empty.",
            "type": "string"
          },
          "title": {
            "description": "What kind of loss it is, in the user's words, the same for every item of that kind\n(\"Parts of the file kept as they are\"): the host shows one line per title with its count.\nMay be empty; the item then stands on its own.",
            "type": "string"
          }
        },
        "required": [
          "severity",
          "subject",
          "message"
        ],
        "type": "object"
      },
      "LossReport": {
        "additionalProperties": false,
        "description": "What an importer returns besides the design: what it could not carry over. The host shows\nthe summary and items to the user; `details` is the importer's own data, kept for programs.",
        "properties": {
          "details": true,
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "items": {
            "default": [],
            "items": {
              "$ref": "#/$defs/LossItem"
            },
            "type": "array"
          },
          "summary": {
            "default": "",
            "type": "string"
          }
        },
        "required": [
          "summary",
          "items"
        ],
        "type": "object"
      },
      "LossSeverity": {
        "description": "How bad one loss is: kept with a note, carried over in a lesser form, or left out.",
        "enum": [
          "info",
          "degraded",
          "dropped"
        ],
        "type": "string"
      },
      "NewerFileReport": {
        "description": "What `doc.open` says about a design a newer SolidCraft saved.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "format": {
            "description": "The design file format it was saved in.",
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "not_understood": {
            "description": "What this version couldn't read, by name; saving keeps it.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "notice": {
            "description": "What to tell the user.",
            "type": "string"
          },
          "reads_up_to": {
            "description": "The newest format this version reads.",
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "unknown_changes": {
            "description": "The format changes it names that this version doesn't know.",
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "format",
          "reads_up_to",
          "unknown_changes",
          "not_understood",
          "notice"
        ],
        "type": "object"
      },
      "OpenElsewhere": {
        "description": "Another SolidCraft that has the design open, from its lock file.",
        "properties": {
          "app": {
            "description": "The SolidCraft version that holds the lock.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "host": {
            "description": "The computer's name.",
            "type": "string"
          },
          "opened": {
            "description": "When it opened the design (Unix seconds).",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "user": {
            "description": "The user's name.",
            "type": "string"
          }
        },
        "required": [
          "host",
          "user",
          "app",
          "opened"
        ],
        "type": "object"
      },
      "OpenedDesign": {
        "description": "What `doc.open` returns for a design.",
        "properties": {
          "errors": {
            "description": "How many of them failed to evaluate.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "features": {
            "description": "How many features the design has.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "name": {
            "description": "The design's name.",
            "type": "string"
          },
          "newer_file": {
            "anyOf": [
              {
                "$ref": "#/$defs/NewerFileReport"
              },
              {
                "type": "null"
              }
            ],
            "description": "Only when a newer SolidCraft saved the design: it opened all the same, and what this\nversion can't read is named here and kept by saving."
          },
          "open_elsewhere": {
            "anyOf": [
              {
                "$ref": "#/$defs/OpenElsewhere"
              },
              {
                "type": "null"
              }
            ],
            "description": "Only when another SolidCraft has the design open (its lock file is fresh)."
          },
          "param_warnings": {
            "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "path": {
            "description": "The file opened.",
            "type": "string"
          },
          "read_only": {
            "description": "Only with `read_only`: true.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "signature": {
            "anyOf": [
              {
                "$ref": "#/$defs/SignatureReport"
              },
              {
                "type": "null"
              }
            ],
            "description": "With `verify: true`, when the file carries a signature: what verification found."
          },
          "warnings": {
            "description": "Only with `newer_file`: its notice, then a line for each part this version didn't read.",
            "items": {
              "type": "string"
            },
            "type": [
              "array",
              "null"
            ]
          }
        },
        "required": [
          "path",
          "features",
          "errors",
          "name"
        ],
        "type": "object"
      },
      "OpenedDrawing": {
        "description": "What `doc.open` returns for a `.dxf` or `.svg` drawing: what `sketch.insert_dxf` or\n`sketch.insert_svg` returned for it, and the new design's.",
        "properties": {
          "created_sketch": {
            "description": "The sketch made for it; null when one was already being edited.",
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "curves": {
            "description": "How many curves were added.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "errors": {
            "description": "How many of them failed to evaluate.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "features": {
            "description": "How many features the design has.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "info": {
            "description": "The sketch's solve report, `{solved, dof}`, or null when it has none."
          },
          "name": {
            "description": "The design's name.",
            "type": "string"
          },
          "param_warnings": {
            "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "path": {
            "description": "The file opened.",
            "type": "string"
          },
          "sketch": {
            "description": "The sketch that holds the drawing.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "texts": {
            "description": "How many texts were added.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "sketch",
          "created_sketch",
          "curves",
          "texts",
          "info",
          "path",
          "name",
          "features",
          "errors"
        ],
        "type": "object"
      },
      "OpenedFile": {
        "description": "What `doc.open` returns for a STEP, IGES, FreeCAD, Rhino, 3MF, STL, OBJ or glTF file.",
        "properties": {
          "board_path": {
            "description": "A KiCad PCB opened from a project file: the board file that was read.",
            "type": [
              "string",
              "null"
            ]
          },
          "board_solid": {
            "description": "A KiCad PCB whose substrate came in as a solid rather than a mesh.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "bodies": {
            "description": "The bodies the file made, by name.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "component": {
            "description": "The component made for the file (its id); it is the one being worked in.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "component_name": {
            "description": "The component's name.",
            "type": "string"
          },
          "content_sha256": {
            "description": "STEP and IGES only: the SHA-256 of the file's exact bytes, as lower-case hex.",
            "type": [
              "string",
              "null"
            ]
          },
          "errors": {
            "description": "How many of them failed to evaluate.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "exporter": {
            "description": "STEP and IGES only, when the program that wrote the file is known to have a fixed up\ndirection: its name.",
            "type": [
              "string",
              "null"
            ]
          },
          "exporter_up": {
            "description": "With `exporter`: the direction that program's files have up, `z` or `y`.",
            "type": [
              "string",
              "null"
            ]
          },
          "features": {
            "description": "How many features the design has.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "history": {
            "description": "A FreeCAD file only: `\"features\"` when its sketches and features were rebuilt; absent\nwhen its solids came in as one Import feature.",
            "type": [
              "string",
              "null"
            ]
          },
          "import_reused": {
            "description": "STEP and IGES only: true when an unchanged earlier import was reused from the local\nsaved-model cache, false when the file was imported afresh.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "moved_to_origin": {
            "description": "A mesh file opened with `origin`: the shift [x, y, z] that moved it to the origin.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "type": [
              "array",
              "null"
            ]
          },
          "occurrence": {
            "description": "The component's occurrence in the design; null when it has none.",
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
            "description": "The file opened.",
            "type": "string"
          },
          "rigid_members": {
            "description": "How many occurrences the import's rigid group holds together; only when there are subcomponents.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "stand_up": {
            "description": "Only when `up` turned the file Y up to Z up: the occurrence that was turned.",
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "subcomponents": {
            "description": "How many components below it an assembly's parts and sub-assemblies made; only when there\nare some.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "system": {
            "description": "STEP and IGES only: the system that wrote the file, as its header says.",
            "type": [
              "string",
              "null"
            ]
          },
          "warnings": {
            "description": "What the reading could not carry over.",
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "path",
          "features",
          "errors",
          "bodies",
          "warnings",
          "component",
          "component_name",
          "occurrence"
        ],
        "type": "object"
      },
      "OpenedPointCloud": {
        "description": "What `doc.open` returns for a point cloud file.",
        "properties": {
          "bounds": {
            "description": "The box round the cloud in the design, `[[x, y, z], [x, y, z]]` in mm; null for no points.",
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": [
              "array",
              "null"
            ]
          },
          "cloud": {
            "description": "The cloud's id.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "errors": {
            "description": "Always 0.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "features": {
            "description": "Always 0: a point cloud is not a feature.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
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
          },
          "path": {
            "description": "The file opened.",
            "type": "string"
          },
          "points": {
            "description": "How many points were kept.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "source_points": {
            "description": "How many points the file has.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "warnings": {
            "description": "What the reading could not carry over.",
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "path",
          "features",
          "errors",
          "cloud",
          "points",
          "source_points",
          "bounds",
          "warnings"
        ],
        "type": "object"
      },
      "SignatureRecord": {
        "description": "One signed save, as a signature check reports it.",
        "properties": {
          "author": {
            "description": "The name the signer wrote, if any.",
            "type": [
              "string",
              "null"
            ]
          },
          "covered": {
            "description": "This record covers the file's current content.",
            "type": "boolean"
          },
          "created": {
            "description": "The signer's clock, in Unix seconds, if it wrote one; not authenticated.",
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
          "format": {
            "description": "The design format that save wrote.",
            "type": "string"
          },
          "key_id": {
            "description": "The OpenPGP signing key's fingerprint, or the COSE key's SHA-256, in hex.",
            "type": "string"
          },
          "method": {
            "description": "`ed25519` for a COSE record, `openpgp` for a GnuPG one.",
            "type": "string"
          },
          "user_id": {
            "description": "The OpenPGP key's primary user id.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "method",
          "key_id",
          "format",
          "covered"
        ],
        "type": "object"
      },
      "SignatureReport": {
        "description": "What a signature check found: the reply of `file.verify`, and part of `doc.open`'s when it\nverified the design.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "reason": {
            "description": "Why the signature is invalid or unsupported.",
            "type": [
              "string",
              "null"
            ]
          },
          "records": {
            "description": "The records, oldest first; the last is the newest save.",
            "items": {
              "$ref": "#/$defs/SignatureRecord"
            },
            "type": "array"
          },
          "status": {
            "description": "`unsigned`, `valid`, `not_covered`, `invalid` or `unsupported`.",
            "type": "string"
          },
          "truncated": {
            "description": "Older records were dropped: the history is incomplete but the newest record names this\nfile's first record.",
            "type": "boolean"
          }
        },
        "required": [
          "status",
          "truncated",
          "records"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "anyOf": [
      {
        "$ref": "#/$defs/OpenedDesign",
        "description": "A SolidCraft design."
      },
      {
        "$ref": "#/$defs/OpenedDrawing",
        "description": "A `.dxf` or `.svg` drawing."
      },
      {
        "$ref": "#/$defs/OpenedPointCloud",
        "description": "A point cloud."
      },
      {
        "$ref": "#/$defs/OpenedFile",
        "description": "A STEP, IGES, FreeCAD, Rhino or mesh file."
      },
      {
        "$ref": "#/$defs/ImportedDesign",
        "description": "A file an importer plugin made into a new, unsaved design, with its loss report."
      }
    ],
    "description": "What `doc.open` returns: the shape depends on the kind of file opened.",
    "title": "OpenResult"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
