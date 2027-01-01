{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_export_on_save",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_export_on_save.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_export_on_save.json)

Export on Save

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_export_on_save.json)

## Native command JSON Schema

Export on Save: which files each save the user makes writes besides the design, of the bodies it shows, with export's options, and where. Off in a new design. Nothing is written by this command, and a save by document\_save writes the files only with export\_on\_save true. One undo step unless nothing changes. Result: changed, on, written, formats, folder. Its reference: model\_reference \{"command": "set\_export\_on\_save"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_export_on_save" ` | Yes |  |  |
| ` folder ` | ` object \| null ` | No | Where the files go: beside the design (the default, also null), a folder inside the design's own folder (design) or its project (project) by its path, or a folder the user chooses on each computer (computer), which only the user can choose; left out keeps it |  |
| ` formats ` | ` object \| null ` | No | Every format written, each with its options (\{\} or null for export's own); an empty object turns Export on Save off; left out keeps them |  |


### Structure: ` folder `

- ` in ` — ` string ` (required in this object): enum: ` ["beside", "design", "project", "computer"] `
- ` path ` — ` string `: For design and project: the folder, relative, with / between names; it cannot lead outside

### Structure: ` formats `

- ` 3mf ` — ` object \| null `: A 3MF file's options
    - ` center ` — ` boolean `: With on\_bed or dialect: the pieces centered on the plate
    - ` coordinates ` — ` not specified `: Where the bodies are written: design (where the design shows them, the default), component (each in its component's coordinates), or \{"frame": "F5"\} in a coordinate system
    - ` dialect ` — ` string `: The slicer whose print settings go with the bodies; enum: ` ["bambu_studio", "orcaslicer", "qidi_studio", "prusaslicer", "cura"] `
    - ` drop ` — ` boolean `: With on\_bed: the lowest point on the bed
    - ` on_bed ` — ` boolean `: Each piece on its print bed face
    - ` plate ` — ` string `: One print plate, by id or name, instead of the shown bodies
    - ` plates ` — ` string `: Every print plate of the design in the one file, instead of the shown bodies; enum: ` ["one_file"] `
    - ` refinement ` — ` not specified `: The mesh: low, medium (the default) or high, or \{"deviation": mm, "angle": radians\}
- ` step ` — ` object \| null `: A STEP file's options
    - ` coordinates ` — ` not specified `: Where the bodies are written: design (where the design shows them, the default), component (each in its component's coordinates), or \{"frame": "F5"\} in a coordinate system
    - ` schema ` — ` string `: enum: ` ["ap214", "ap242"] `
    - ` unit ` — ` string `: enum: ` ["mm", "cm", "m", "in", "ft"] `
- ` stl ` — ` object \| null `: An STL file's options
    - ` ascii ` — ` boolean `: Text instead of binary
    - ` coordinates ` — ` not specified `: Where the bodies are written: design (where the design shows them, the default), component (each in its component's coordinates), or \{"frame": "F5"\} in a coordinate system
    - ` refinement ` — ` not specified `: The mesh: low, medium (the default) or high, or \{"deviation": mm, "angle": radians\}

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_export_on_save",
    "formats": {
      "3mf": {},
      "step": {
        "schema": "ap242"
      }
    }
  },
  {
    "cmd": "set_export_on_save",
    "folder": {
      "in": "design",
      "path": "to print"
    }
  },
  {
    "cmd": "set_export_on_save",
    "formats": {}
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Export on Save: which files each save the user makes writes besides the design, of the bodies it shows, with export's options, and where. Off in a new design. Nothing is written by this command, and a save by document_save writes the files only with export_on_save true. One undo step unless nothing changes. Result: changed, on, written, formats, folder. Its reference: model_reference {\"command\": \"set_export_on_save\"}.",
  "examples": [
    {
      "cmd": "set_export_on_save",
      "formats": {
        "3mf": {},
        "step": {
          "schema": "ap242"
        }
      }
    },
    {
      "cmd": "set_export_on_save",
      "folder": {
        "in": "design",
        "path": "to print"
      }
    },
    {
      "cmd": "set_export_on_save",
      "formats": {}
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_export_on_save"
    },
    "folder": {
      "additionalProperties": false,
      "description": "Where the files go: beside the design (the default, also null), a folder inside the design's own folder (design) or its project (project) by its path, or a folder the user chooses on each computer (computer), which only the user can choose; left out keeps it",
      "properties": {
        "in": {
          "enum": [
            "beside",
            "design",
            "project",
            "computer"
          ],
          "type": "string"
        },
        "path": {
          "description": "For design and project: the folder, relative, with / between names; it cannot lead outside",
          "type": "string"
        }
      },
      "required": [
        "in"
      ],
      "type": [
        "object",
        "null"
      ]
    },
    "formats": {
      "additionalProperties": false,
      "description": "Every format written, each with its options ({} or null for export's own); an empty object turns Export on Save off; left out keeps them",
      "properties": {
        "3mf": {
          "additionalProperties": false,
          "description": "A 3MF file's options",
          "properties": {
            "center": {
              "description": "With on_bed or dialect: the pieces centered on the plate",
              "type": "boolean"
            },
            "coordinates": {
              "description": "Where the bodies are written: design (where the design shows them, the default), component (each in its component's coordinates), or {\"frame\": \"F5\"} in a coordinate system"
            },
            "dialect": {
              "description": "The slicer whose print settings go with the bodies",
              "enum": [
                "bambu_studio",
                "orcaslicer",
                "qidi_studio",
                "prusaslicer",
                "cura"
              ],
              "type": "string"
            },
            "drop": {
              "description": "With on_bed: the lowest point on the bed",
              "type": "boolean"
            },
            "on_bed": {
              "description": "Each piece on its print bed face",
              "type": "boolean"
            },
            "plate": {
              "description": "One print plate, by id or name, instead of the shown bodies",
              "type": "string"
            },
            "plates": {
              "description": "Every print plate of the design in the one file, instead of the shown bodies",
              "enum": [
                "one_file"
              ],
              "type": "string"
            },
            "refinement": {
              "description": "The mesh: low, medium (the default) or high, or {\"deviation\": mm, \"angle\": radians}"
            }
          },
          "type": [
            "object",
            "null"
          ]
        },
        "step": {
          "additionalProperties": false,
          "description": "A STEP file's options",
          "properties": {
            "coordinates": {
              "description": "Where the bodies are written: design (where the design shows them, the default), component (each in its component's coordinates), or {\"frame\": \"F5\"} in a coordinate system"
            },
            "schema": {
              "enum": [
                "ap214",
                "ap242"
              ],
              "type": "string"
            },
            "unit": {
              "enum": [
                "mm",
                "cm",
                "m",
                "in",
                "ft"
              ],
              "type": "string"
            }
          },
          "type": [
            "object",
            "null"
          ]
        },
        "stl": {
          "additionalProperties": false,
          "description": "An STL file's options",
          "properties": {
            "ascii": {
              "description": "Text instead of binary",
              "type": "boolean"
            },
            "coordinates": {
              "description": "Where the bodies are written: design (where the design shows them, the default), component (each in its component's coordinates), or {\"frame\": \"F5\"} in a coordinate system"
            },
            "refinement": {
              "description": "The mesh: low, medium (the default) or high, or {\"deviation\": mm, \"angle\": radians}"
            }
          },
          "type": [
            "object",
            "null"
          ]
        }
      },
      "type": [
        "object",
        "null"
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "set_export_on_save",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Export on Save

| Command | Fields | Result |
|---|---|---|
| `set_export_on_save` | optional `formats` (all the formats written, each with its options or null: `{"step": {"schema": "ap242"}, "stl": {}}`; `{}` turns it off; left out keeps them), optional `folder` (left out keeps it; null is beside the design) | `on`, `written`, `formats`, `folder` as the query's, `changed`. One undo step, `Export on Save`; no step when nothing changed. Nothing is written |

## Export on Save

**The folder** (`in`): `beside` the design file; `design` with the `path` of a
folder inside the design's own folder; `project` with the `path` of a folder
of its project (empty: the project's own); `computer`, a folder each
computer's user chooses, which the design never names. The paths are
relative, with `/` between names. A path that leads out of the design's
folder or its project is refused by `set_export_on_save`, and by the write
too when a design file has one, also through a link.
A folder kept in the design is made when it is not there; one of this
computer is not.

```json
{"cmd": "set_export_on_save", "formats": {"step": {"schema": "ap242"}, "3mf": {}},
 "folder": {"in": "design", "path": "to print"}}
{"cmd": "write_export_on_save", "design": "/designs/Bracket.mitcad"}
```

A save by a command, `mitcad-cli` or MCP writes the design alone. The files
follow when the caller asks: `write_export_on_save` after the save,
`mitcad-cli run … --save <file> --export-on-save` or `document_save`'s
`export_on_save` ([docs/mcp.md](../../../../docs/mcp.md)).
