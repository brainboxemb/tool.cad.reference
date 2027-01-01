{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "file.save_mesh — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-file.save_mesh.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.save_mesh.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /allOf ` | See value pair 1 | See value pair 1 |
| ` /properties/ascii/description ` | `` "STL only (read only when `format` is `stl`): true writes ASCII STL instead of binary.\nDefault: false." `` | `` "STL only: true writes ASCII STL instead of binary, whether `format` is `stl` or the\nSTL format comes from `path`. Its type is checked only when `format` is `stl`.\nDefault: false." `` |
| ` /properties/chord ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /allOf `

**0.77.0**

```json
[
  {
    "anyOf": [
      {
        "not": {
          "properties": {
            "format": {
              "enum": [
                "stl",
                "Stl",
                "sTl",
                "STl",
                "stL",
                "StL",
                "sTL",
                "STL"
              ]
            }
          },
          "required": [
            "format"
          ]
        }
      },
      {
        "properties": {
          "ascii": {
            "default": null,
            "description": "STL only (read only when `format` is `stl`): true writes ASCII STL instead of binary.\nDefault: false.",
            "type": [
              "boolean",
              "null"
            ]
          }
        }
      }
    ]
  },
  {
    "anyOf": [
      {
        "not": {
          "properties": {
            "slicer": {
              "type": "string"
            }
          },
          "required": [
            "slicer"
          ]
        }
      },
      {
        "properties": {
          "single_instance": {
            "default": null,
            "description": "Read only when `slicer` is given: true opens the file in the window the slicer already has\nopen, for slicers that load files that way (see `file.send_to_slicer`). Default: true.",
            "type": [
              "boolean",
              "null"
            ]
          }
        }
      }
    ]
  }
]
```

**0.79.0**

```json
[
  {
    "anyOf": [
      {
        "not": {
          "properties": {
            "format": {
              "enum": [
                "stl",
                "Stl",
                "sTl",
                "STl",
                "stL",
                "StL",
                "sTL",
                "STL"
              ]
            }
          },
          "required": [
            "format"
          ]
        }
      },
      {
        "properties": {
          "ascii": {
            "default": null,
            "description": "STL only: true writes ASCII STL instead of binary, whether `format` is `stl` or the\nSTL format comes from `path`. Its type is checked only when `format` is `stl`.\nDefault: false.",
            "type": [
              "boolean",
              "null"
            ]
          }
        }
      }
    ]
  },
  {
    "anyOf": [
      {
        "not": {
          "properties": {
            "slicer": {
              "type": "string"
            }
          },
          "required": [
            "slicer"
          ]
        }
      },
      {
        "properties": {
          "single_instance": {
            "default": null,
            "description": "Read only when `slicer` is given: true opens the file in the window the slicer already has\nopen, for slicers that load files that way (see `file.send_to_slicer`). Default: true.",
            "type": [
              "boolean",
              "null"
            ]
          }
        }
      }
    ]
  }
]
```

#### Value pair 3: ` /properties/chord `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "default": null,
  "description": "Instead of `quality`: one chord tolerance for every body, in mm, from 0.001 to 1000 (the\nfarthest a facet may stand off a curved face; coarser gives fewer triangles). Refused with\n`quality`. Default: none, `quality` decides.",
  "maximum": 1000.0,
  "minimum": 0.001,
  "type": [
    "number",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
