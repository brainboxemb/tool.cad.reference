{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "mesh.section_stack — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-mesh.section_stack.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/mesh.section_stack.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "LengthExpr": {
        "anyOf": [
          {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          {
            "maxLength": 4096,
            "minLength": 1,
            "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
            "type": "string"
          }
        ],
        "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
      },
      "Point3": {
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
      },
      "PointExpr3": {
        "anyOf": [
          {
            "items": {
              "$ref": "#/$defs/LengthExpr"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "properties": {
              "x": {
                "$ref": "#/$defs/LengthExpr"
              },
              "y": {
                "$ref": "#/$defs/LengthExpr"
              },
              "z": {
                "$ref": "#/$defs/LengthExpr"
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
        "description": "A point: [x, y, z] or {\"x\", \"y\", \"z\"}, each a number in mm or a length expression."
      },
      "SketchPlane": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "maximum": 18446744073709551615,
            "minimum": 0,
            "type": "integer"
          },
          {
            "properties": {
              "body": {
                "description": "Goes with `index`: give both or neither.",
                "minLength": 1,
                "type": "string"
              },
              "face": {
                "$ref": "#/$defs/Point3"
              },
              "fixed": {
                "type": "boolean"
              },
              "index": {
                "description": "Goes with `body`: give both or neither.",
                "minimum": 0,
                "type": "integer"
              },
              "path": {
                "items": {
                  "minimum": 1,
                  "type": "integer"
                },
                "maxItems": 64,
                "type": "array"
              }
            },
            "required": [
              "face"
            ],
            "type": "object"
          },
          {
            "not": {
              "required": [
                "face"
              ]
            },
            "properties": {
              "origin": {
                "anyOf": [
                  {
                    "$ref": "#/$defs/PointExpr3"
                  },
                  {
                    "type": "null"
                  }
                ]
              },
              "x_dir": {
                "$ref": "#/$defs/Point3"
              },
              "y_dir": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "x_dir",
              "y_dir"
            ],
            "type": "object"
          }
        ],
        "description": "A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, a picked planar face {\"face\": [x, y, z], \"body\"?, \"index\"?, \"path\"?, \"fixed\"?}, or an explicit plane {\"origin\"?, \"x_dir\", \"y_dir\"}: two directions [x, y, z] that aren't parallel and an origin in mm, each coordinate a number or a length expression (default: the origin); an origin with parameters in it is kept, and the sketch follows them."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Cut a mesh body with a row of parallel planes and put one sketch on each plane, holding the\nlines, arcs and circles fitted to the mesh's section there (as Fit Curves to Mesh Section\nfits one). Optionally extrude each section to the next plane, each slab a body of its own,\nso the stack of slabs stands in for the mesh. One undo step; the sketches and extrudes go into\none timeline folder. A plane that misses the mesh makes no sketch.\n\nThe planes run along the normal of `plane`, from `from` to `to` every `spacing`, always\nincluding `to`; a last plane closer than 0.01 mm (or a tenth of the spacing) to `to` moves\nonto it. Both ends are kept 0.001 mm inside the body's reach along the normal, so no plane\nlies exactly on a flat end face. Whether the body exists and is a mesh, and the numbers'\nranges, stay the handler's to check.",
    "properties": {
      "body": {
        "default": null,
        "description": "The mesh body, by name. Default: the one selected body. A blank name also means the\nselected body. It is a body of the active component, or, with the design's top level\nactive, of any component in it placed once (where Insert Mesh puts a scan): that body is\ncut where it is placed.",
        "type": [
          "string",
          "null"
        ]
      },
      "extrude": {
        "default": null,
        "description": "Extrude each section's material (its outlines, not the holes in them) to the next\nplane, whether or not that plane met the mesh, the last one a spacing on but never past\nthe body, each slab a new body named after the mesh body (`<body> slab 1`, …). They are\nnot joined: neighbouring slabs meet on outlines fitted section by section, which a boolean\nwould have to merge. A slab that cannot be built is listed in `skipped`, with why, and\nthe rest stand. Default: false.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "from": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The first section's distance from `plane` along its normal. Default: where the body\nstarts along the normal."
      },
      "max_sections": {
        "default": null,
        "description": "The most sections the stack may make, from 1 to 1000. Default: 100. A stack that needs\nmore is refused, naming the spacing that fits.",
        "format": "uint32",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "name": {
        "default": null,
        "description": "The start of the sketches' names, at most 100 characters. Default: `Section`. When a\nsketch of the stack would take a name already in the design, the stack starts its names\nwith the first of `<name> 2`, `<name> 3`… that is free.",
        "type": [
          "string",
          "null"
        ]
      },
      "plane": {
        "$ref": "#/$defs/SketchPlane",
        "description": "The first plane, as `sketch.create` takes it: XY, XZ or YZ (also Top, Front, Right), a\nconstruction plane's name or id, a picked planar face `{face: [x, y, z], body?, index?,\npath?, fixed?}`, or an explicit plane `{origin?, x_dir, y_dir}` in mm. The stack runs\nalong its normal."
      },
      "spacing": {
        "$ref": "#/$defs/LengthExpr",
        "description": "The distance between sections, more than 0."
      },
      "to": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The last section's distance from `plane` along its normal. Default: where the body ends\nalong the normal. `from` and `to` may be given either way round; a range wholly outside\nthe body is refused."
      }
    },
    "required": [
      "plane",
      "spacing"
    ],
    "title": "MeshSectionStackParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "SkippedSection": {
        "description": "A section that made a sketch but no slab, and why.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "reason": {
            "description": "Why it made no slab.",
            "type": "string"
          },
          "sketch": {
            "description": "The sketch's id.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "sketch",
          "reason"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `mesh.section_stack` returns.",
    "properties": {
      "bodies": {
        "description": "The bodies the slabs make, one each (empty without `extrude`).",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "empty": {
        "description": "How many planes missed the mesh, so made no sketch.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "group": {
        "description": "The timeline folder holding the stack's features.",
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
      "planes": {
        "description": "How many planes the stack cut.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "sketches": {
        "description": "The sketches made, one for each plane that met the mesh, in order along the normal.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "skipped": {
        "description": "Sections that made no slab, and why.",
        "items": {
          "$ref": "#/$defs/SkippedSection"
        },
        "type": "array"
      },
      "slabs": {
        "description": "The extrude features made, in order.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      }
    },
    "required": [
      "sketches",
      "planes",
      "empty",
      "slabs",
      "bodies",
      "group"
    ],
    "title": "MeshSectionStackResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
