{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "file.insert_mesh — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-file.insert_mesh.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/file.insert_mesh.md)

[Current command](../commands/file.insert_mesh.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /anyOf ` | See value pair 1 | See value pair 1 |
| ` /properties/folder/description ` | `` "Read only when `up` is given for a glTF file, where it is checked and changes nothing:\ntrue or false. It is whether a STEP import goes into a history folder (`file.insert_step`)." `` | `` "Read only when `up` is given for a glTF or OpenUSD file, where it is checked and changes\nnothing: true or false. It is whether a STEP import goes into a history folder (`file.insert_step`)." `` |
| ` /properties/names/description ` | `` "Read only when `up` is given for a glTF file, where it is checked and changes nothing:\n`auto`, `solid`, `product` or `instance`, in any case. It is how a STEP file's bodies are\nnamed (`file.insert_step`)." `` | `` "Read only when `up` is given for a glTF or OpenUSD file, where it is checked and changes\nnothing: `auto`, `solid`, `product` or `instance`, in any case. It is how a STEP file's bodies are\nnamed (`file.insert_step`)." `` |
| ` /properties/path/description ` | See value pair 4 | See value pair 4 |
| ` /properties/units/description ` | See value pair 5 | See value pair 5 |
| ` /properties/up/description ` | See value pair 6 | See value pair 6 |

#### Value pair 1: ` /anyOf `

**0.43.0**

```json
[
  {
    "properties": {
      "up": {
        "type": "null"
      }
    }
  },
  {
    "properties": {
      "folder": {
        "description": "Read only when `up` is given for a glTF file, where it is checked and changes nothing:\ntrue or false. It is whether a STEP import goes into a history folder (`file.insert_step`).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "names": {
        "anyOf": [
          {
            "$ref": "#/$defs/StepNamesParam"
          },
          {
            "type": "null"
          }
        ],
        "description": "Read only when `up` is given for a glTF file, where it is checked and changes nothing:\n`auto`, `solid`, `product` or `instance`, in any case. It is how a STEP file's bodies are\nnamed (`file.insert_step`)."
      }
    }
  }
]
```

**0.45.0**

```json
[
  {
    "properties": {
      "up": {
        "type": "null"
      }
    }
  },
  {
    "properties": {
      "folder": {
        "description": "Read only when `up` is given for a glTF or OpenUSD file, where it is checked and changes\nnothing: true or false. It is whether a STEP import goes into a history folder (`file.insert_step`).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "names": {
        "anyOf": [
          {
            "$ref": "#/$defs/StepNamesParam"
          },
          {
            "type": "null"
          }
        ],
        "description": "Read only when `up` is given for a glTF or OpenUSD file, where it is checked and changes\nnothing: `auto`, `solid`, `product` or `instance`, in any case. It is how a STEP file's bodies are\nnamed (`file.insert_step`)."
      }
    }
  }
]
```

#### Value pair 4: ` /properties/path/description `

**0.43.0**

```json
"The file to insert: `.3mf`, `.stl`, `.obj`, `.ply` (with faces), `.glb` or `.gltf` (any\ncase), not blank and fewer than 4096 UTF-8 bytes. Any other kind of file is refused. Its\nmeshes join the design as mesh bodies in a new component, placed in the active component."
```

**0.45.0**

```json
"The file to insert: `.3mf`, `.stl`, `.obj`, `.ply` (with faces), `.glb`, `.gltf`, or\nOpenUSD's `.usd`, `.usda`, `.usdc` or `.usdz` (any case), not blank and fewer than 4096 UTF-8 bytes. Any other kind of file is refused. Its\nmeshes join the design as mesh bodies in a new component, placed in the active component."
```

#### Value pair 5: ` /properties/units/description `

**0.43.0**

```json
"For an STL, OBJ or PLY file: the unit its coordinates are in, scaled to millimetres as the\nfile is read: `mm`, `cm`, `m`, `in` or `ft`, in any case. Default: mm. A 3MF or glTF file\nstates its own, and is refused `units`. The design keeps the millimetre mesh and not the\nunit, so insert the file again to try another."
```

**0.45.0**

```json
"For an STL, OBJ or PLY file: the unit its coordinates are in, scaled to millimetres as the\nfile is read: `mm`, `cm`, `m`, `in` or `ft`, in any case. Default: mm. A 3MF, glTF or\nOpenUSD file states its own, and is refused `units`. The design keeps the millimetre mesh and not the\nunit, so insert the file again to try another."
```

#### Value pair 6: ` /properties/up/description `

**0.43.0**

```json
"For a glTF file only (any other file is refused it): `y` (the default: glTF has Y up)\nturns the import's component a quarter turn about X, so Y becomes Z, and the reply gives\nits occurrence as `stand_up`; `z` keeps the file's axes. Any case."
```

**0.45.0**

```json
"For a glTF or OpenUSD file only (any other file is refused it): `y` turns the import's\ncomponent a quarter turn about X, so Y becomes Z, and the reply gives its occurrence as\n`stand_up`; `z` keeps the file's axes. Any case. Default: `y` for glTF (glTF has Y up), and\nfor OpenUSD the axis the file says is up (Y when it says nothing)."
```

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/rigid_joints ` | `` {"description": "How many rigid joints hold its contents together. Only when `subcomponents` is given.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` | **Not present** |
| ` /properties/rigid_members ` | **Not present** | `` {"description": "How many occurrences its rigid group holds together. Only when `subcomponents` is given.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
