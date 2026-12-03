{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "file.package — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-file.package.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/file.package.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "MeshQualityParam": {
        "description": "How closely an exported mesh follows curved faces.",
        "oneOf": [
          {
            "const": "standard",
            "description": "A chord tolerance of 2e-4 of each body's size.",
            "type": "string"
          },
          {
            "const": "fine",
            "description": "5e-5 of each body's size.",
            "type": "string"
          },
          {
            "const": "finest",
            "description": "1e-5 of each body's size.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "File → Package: save a copy of the design and everything it links as one plain design file\nfor sending. Every linked design, and every design those link, all the way down, comes in as\na component with its own history, as Break Link brings it; the links are cut and the rebuild\ncache is left out (opening the file rebuilds it). Imported bodies stay, since they are the\nsource. The open design, its file and its linked files are not changed, and the design stays\non its own file. A link whose history can't come in (its file is missing, say) keeps the\nbodies it last read and is named in `not_included`. Not an undo step.",
    "properties": {
      "as_mesh": {
        "description": "With `keep_history: false`: the bodies, by name, to package as meshes; the others stay\nexact B-rep. A name the design has no body for is refused.",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "chord": {
        "default": null,
        "description": "With `as_mesh`, instead of `quality`: one chord tolerance in mm, from 0.001 to 1000, as\nthe mesh exports take it. Refused with `quality`.",
        "maximum": 1000.0,
        "minimum": 0.001,
        "type": [
          "number",
          "null"
        ]
      },
      "compression": {
        "description": "fast or compact. Default: compact, as a package is made to be sent. The handler refuses\nany other word.",
        "enum": [
          "fast",
          "compact"
        ],
        "type": "string"
      },
      "format": {
        "description": "container (`.sc`) or json. Default: json for a path ending in `.json`, otherwise\ncontainer. The handler refuses any other word.",
        "enum": [
          "container",
          "json"
        ],
        "type": "string"
      },
      "keep_history": {
        "default": null,
        "description": "Keep the history: true (the default) packages the timeline, linked designs coming in with\ntheirs; false packages the bodies only, with no timeline, each as exact B-rep, or as a\nmesh for the bodies `as_mesh` names.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "path": {
        "description": "The new design file to write: text, not blank, under 4096 bytes. Not the design's own file\nor a file it links.",
        "maxLength": 4095,
        "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
        "type": "string"
      },
      "quality": {
        "anyOf": [
          {
            "$ref": "#/$defs/MeshQualityParam"
          },
          {
            "type": "null"
          }
        ],
        "description": "With `as_mesh`: how closely the meshes follow curved faces, as the mesh exports take it.\nDefault: standard."
      }
    },
    "required": [
      "path"
    ],
    "title": "PackageParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `file.package` returns.",
    "properties": {
      "breps": {
        "description": "With `keep_history: false`: the bodies packaged as exact B-rep, by name.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "brought_in": {
        "description": "The linked files whose history came in, nested ones too, as their links name them.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "bytes": {
        "description": "Its size in bytes.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "left_out": {
        "description": "With `keep_history: false`: what a package without history leaves out (joints, drawings\nand the like), one sentence each.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "meshes": {
        "description": "With `keep_history: false`: the bodies packaged as meshes, by name.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "not_included": {
        "description": "The links whose history could not come in: each keeps the bodies it last read, without\nhistory, and the sentence says which file and why. Empty when everything came in.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "notices": {
        "description": "What came in as it was: a STEP or importer link has no history and keeps its bodies.",
        "items": {
          "type": "string"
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
      "path": {
        "description": "The file written.",
        "type": "string"
      },
      "warnings": {
        "description": "Anything else to know: joints the history now places, and the save's own warnings.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "path",
      "bytes",
      "brought_in",
      "not_included",
      "notices",
      "warnings"
    ],
    "title": "PackageResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
