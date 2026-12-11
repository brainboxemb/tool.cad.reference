{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "file.insert_mesh",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/file.insert_mesh.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/file.insert_mesh.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/file.insert_mesh.json)

## Input JSON Schema

Insert a 3MF, STL, OBJ, PLY or glTF mesh file into the design as mesh bodies, in a new component named after the file and placed in the active component. A glTF file's node tree becomes nested components held as one rigid group until \`component.unlock\`, a mesh placed again becomes another occurrence, its materials become the bodies' appearances, and its metres become millimetres.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The file to insert: \`.3mf\`, \`.stl\`, \`.obj\`, \`.ply\` (with faces), \`.glb\`, \`.gltf\`, or OpenUSD's \`.usd\`, \`.usda\`, \`.usdc\` or \`.usdz\` (any case), not blank and fewer than 4096 UTF-8 bytes. Any other kind of file is refused. Its meshes join the design as mesh bodies in a new component, placed in the active component. | maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` crease_angle_degrees ` | ` number \| null ` | No | Shading crease angle in degrees, from 0 through 180. Zero clears imported normals for the previous flat-shading behavior; positive angles regenerate angle-weighted normals across manifold edges below this angle. Omitted or null keeps authored OBJ normals and smoothing groups, or flat shading when absent. Geometry stays unchanged. | minimum: ` 0.0 `; maximum: ` 180.0 `; format: ` "double" ` |
| ` folder ` | ` not specified ` | No | Read only when \`up\` is given for a glTF or OpenUSD file, where it is checked and changes nothing: true or false. It is whether a STEP import goes into a history folder (\`file.insert\_step\`). |  |
| ` geometry ` | [` GeometryParam `](#input-json-schema-type-geometryparam) \| ` null ` | No | For an OpenUSD file only (any other file is refused it): what it brings in. \`meshes\` (the default) reads its meshes as mesh bodies, as before; \`exact\` reads its exact B-rep where it has one (a \`BrepArray\`'s solids and shells) as B-rep bodies of an Import feature, and only its meshes with no B-rep as mesh bodies, the reply saying \`geometry: "exact"\` (\`crease\_angle\_degrees\` is refused with it). |  |
| ` name ` | ` string \| null ` | No | The new component's name, and the feature's. Default (also when blank): the file's name without its extension. | default: ` null ` |
| ` names ` | ` not specified ` | No | Read only when \`up\` is given for a glTF or OpenUSD file, where it is checked and changes nothing: \`auto\`, \`solid\`, \`product\` or \`instance\`, in any case. It is how a STEP file's bodies are named (\`file.insert\_step\`). |  |
| ` origin ` | ` boolean \| null ` | No | Whether, once the mesh is read, scaled and stood up, the import's occurrence is moved so the box around its bodies is centred on X and Y of the active component with its lowest point on Z = 0 (the reply gives the shift as \`moved\_to\_origin\`). Default: false, so the mesh keeps the coordinates its file gives it. |  |
| ` units ` | [` MeshUnits `](#input-json-schema-type-meshunits) \| ` null ` | No | For an STL, OBJ or PLY file: the unit its coordinates are in, scaled to millimetres as the file is read: \`mm\`, \`cm\`, \`m\`, \`in\` or \`ft\`, in any case. Default: mm. A 3MF, glTF or OpenUSD file states its own, and is refused \`units\`. The design keeps the millimetre mesh and not the unit, so insert the file again to try another. |  |
| ` up ` | [` UpAxis `](#input-json-schema-type-upaxis) \| ` null ` | No | For a glTF or OpenUSD file only (any other file is refused it): \`y\` turns the import's component a quarter turn about X, so Y becomes Z, and the reply gives its occurrence as \`stand\_up\`; \`z\` keeps the file's axes. Any case. Default: \`y\` for glTF (glTF has Y up), and for OpenUSD the axis the file says is up (Y when it says nothing). |  |


### Structure: ` geometry `

- ` anyOf 1 ` — [` GeometryParam `](#input-json-schema-type-geometryparam)
- ` anyOf 2 ` — ` null `

### Structure: ` units `

- ` anyOf 1 ` — [` MeshUnits `](#input-json-schema-type-meshunits)
- ` anyOf 2 ` — ` null `

### Structure: ` up `

- ` anyOf 1 ` — [` UpAxis `](#input-json-schema-type-upaxis)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type GeometryParam

` string `

For an OpenUSD file: meshes (the default) reads its meshes as mesh bodies; exact reads its exact B-rep where it has one as B-rep bodies of an Import feature, and only its meshes with no B-rep as mesh bodies. Matching ignores case and surrounding spaces. pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([mM][eE][sS][hH][eE][sS]\|[eE][xX][aA][cC][tT])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


#### Input JSON Schema type MeshUnits

` string `

\`mm\`, \`cm\`, \`m\`, \`in\` or \`ft\`, in any case. pattern: ` "^([mM][mM]\|[cC][mM]\|[mM]\|[iI][nN]\|[fF][tT])$" `


#### Input JSON Schema type StepNamesParam

` string `

\`auto\`, \`solid\`, \`product\` or \`instance\`, in any case. pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([aA][uU][tT][oO]\|[sS][oO][lL][iI][dD]\|[pP][rR][oO][dD][uU][cC][tT]\|[iI][nN][sS][tT][aA][nN][cC][eE])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


#### Input JSON Schema type UpAxis

` string `

\`z\` (the file's axes are kept) or \`y\` (the file has Y up: its Y becomes Z), in any case. pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([zZ]\|[yY])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "GeometryParam": {
      "description": "For an OpenUSD file: meshes (the default) reads its meshes as mesh bodies; exact reads its exact B-rep where it has one as B-rep bodies of an Import feature, and only its meshes with no B-rep as mesh bodies. Matching ignores case and surrounding spaces.",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([mM][eE][sS][hH][eE][sS]|[eE][xX][aA][cC][tT])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    "MeshUnits": {
      "description": "`mm`, `cm`, `m`, `in` or `ft`, in any case.",
      "pattern": "^([mM][mM]|[cC][mM]|[mM]|[iI][nN]|[fF][tT])$",
      "type": "string"
    },
    "StepNamesParam": {
      "description": "`auto`, `solid`, `product` or `instance`, in any case.",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([aA][uU][tT][oO]|[sS][oO][lL][iI][dD]|[pP][rR][oO][dD][uU][cC][tT]|[iI][nN][sS][tT][aA][nN][cC][eE])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    "UpAxis": {
      "description": "`z` (the file's axes are kept) or `y` (the file has Y up: its Y becomes Z), in any case.",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([zZ]|[yY])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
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
  ],
  "description": "Insert a 3MF, STL, OBJ, PLY or glTF mesh file into the design as mesh bodies, in a new component named after the file and placed in the active component. A glTF file's node tree becomes nested components held as one rigid group until `component.unlock`, a mesh placed again becomes another occurrence, its materials become the bodies' appearances, and its metres become millimetres.",
  "properties": {
    "crease_angle_degrees": {
      "description": "Shading crease angle in degrees, from 0 through 180. Zero clears imported normals for\nthe previous flat-shading behavior; positive angles regenerate angle-weighted normals\nacross manifold edges below this angle. Omitted or null keeps authored OBJ normals and\nsmoothing groups, or flat shading when absent. Geometry stays unchanged.",
      "format": "double",
      "maximum": 180.0,
      "minimum": 0.0,
      "type": [
        "number",
        "null"
      ]
    },
    "folder": {
      "description": "Read only when `up` is given for a glTF or OpenUSD file, where it is checked and changes\nnothing: true or false. It is whether a STEP import goes into a history folder (`file.insert_step`)."
    },
    "geometry": {
      "anyOf": [
        {
          "$ref": "#/$defs/GeometryParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "For an OpenUSD file only (any other file is refused it): what it brings in. `meshes` (the\ndefault) reads its meshes as mesh bodies, as before; `exact` reads its exact B-rep where it\nhas one (a `BrepArray`'s solids and shells) as B-rep bodies of an Import\nfeature, and only its meshes with no B-rep as mesh bodies, the reply saying `geometry:\n\"exact\"` (`crease_angle_degrees` is refused with it)."
    },
    "name": {
      "default": null,
      "description": "The new component's name, and the feature's. Default (also when blank): the file's name\nwithout its extension.",
      "type": [
        "string",
        "null"
      ]
    },
    "names": {
      "description": "Read only when `up` is given for a glTF or OpenUSD file, where it is checked and changes\nnothing: `auto`, `solid`, `product` or `instance`, in any case. It is how a STEP file's bodies are\nnamed (`file.insert_step`)."
    },
    "origin": {
      "description": "Whether, once the mesh is read, scaled and stood up, the import's occurrence is moved so\nthe box around its bodies is centred on X and Y of the active component with its lowest\npoint on Z = 0 (the reply gives the shift as `moved_to_origin`). Default: false, so the\nmesh keeps the coordinates its file gives it.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "path": {
      "description": "The file to insert: `.3mf`, `.stl`, `.obj`, `.ply` (with faces), `.glb`, `.gltf`, or\nOpenUSD's `.usd`, `.usda`, `.usdc` or `.usdz` (any case), not blank and fewer than 4096 UTF-8 bytes. Any other kind of file is refused. Its\nmeshes join the design as mesh bodies in a new component, placed in the active component.",
      "maxLength": 4095,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "units": {
      "anyOf": [
        {
          "$ref": "#/$defs/MeshUnits"
        },
        {
          "type": "null"
        }
      ],
      "description": "For an STL, OBJ or PLY file: the unit its coordinates are in, scaled to millimetres as the\nfile is read: `mm`, `cm`, `m`, `in` or `ft`, in any case. Default: mm. A 3MF, glTF or\nOpenUSD file states its own, and is refused `units`. The design keeps the millimetre mesh and not the\nunit, so insert the file again to try another."
    },
    "up": {
      "anyOf": [
        {
          "$ref": "#/$defs/UpAxis"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a glTF or OpenUSD file only (any other file is refused it): `y` turns the import's\ncomponent a quarter turn about X, so Y becomes Z, and the reply gives its occurrence as\n`stand_up`; `z` keeps the file's axes. Any case. Default: `y` for glTF (glTF has Y up), and\nfor OpenUSD the axis the file says is up (Y when it says nothing)."
    }
  },
  "required": [
    "path"
  ],
  "title": "InsertMeshParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.insert\_mesh\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies the import made, by name. |  |
| ` component ` | ` integer ` | Yes | The new component's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` component_name ` | ` string ` | Yes | The new component's name. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The same names as \`bodies\`. |  |
| ` feature ` | ` integer ` | Yes | The mesh import feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The feature's name. |  |
| ` occurrence ` | ` integer \| null ` | Yes | The component's occurrence in the active component; null when it has none. | minimum: ` 0 `; format: ` "uint64" ` |
| ` path ` | ` string ` | Yes | The file, as given. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What the file reader noticed and put right. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` geometry ` | ` string \| null ` | No | \`exact\` when an OpenUSD file was read for its exact geometry (\`geometry: "exact"\`): the feature is then an Import feature, its B-reps B-rep bodies. Absent for meshes. |  |
| ` moved_to_origin ` | ` array \| null ` | No | With \`origin\`: the shift, \[x, y, z\] in mm, that moved the import to the origin; absent when it was not moved. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` rigid_members ` | ` integer \| null ` | No | How many occurrences its rigid group holds together. Only when \`subcomponents\` is given. | minimum: ` 0 `; format: ` "uint" ` |
| ` stand_up ` | ` integer \| null ` | No | For a glTF file stood up from Y up to Z up: the occurrence that was turned. | minimum: ` 0 `; format: ` "uint64" ` |
| ` subcomponents ` | ` integer \| null ` | No | How many components were made below it (a glTF file's nodes). Only when there are some. | minimum: ` 0 `; format: ` "uint" ` |
| ` units ` | ` string \| null ` | No | The unit the file's coordinates were read in, when \`units\` was given. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` created_bodies `

- ` Array item ` — ` string `

### Structure: ` moved_to_origin `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.insert_mesh` returns.",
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
    "created_bodies": {
      "description": "The same names as `bodies`.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "feature": {
      "description": "The mesh import feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "geometry": {
      "description": "`exact` when an OpenUSD file was read for its exact geometry (`geometry: \"exact\"`): the\nfeature is then an Import feature, its B-reps B-rep bodies. Absent for meshes.",
      "type": [
        "string",
        "null"
      ]
    },
    "moved_to_origin": {
      "description": "With `origin`: the shift, [x, y, z] in mm, that moved the import to the origin; absent\nwhen it was not moved.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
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
    "rigid_members": {
      "description": "How many occurrences its rigid group holds together. Only when `subcomponents` is given.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "stand_up": {
      "description": "For a glTF file stood up from Y up to Z up: the occurrence that was turned.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "subcomponents": {
      "description": "How many components were made below it (a glTF file's nodes). Only when there are some.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "units": {
      "description": "The unit the file's coordinates were read in, when `units` was given.",
      "type": [
        "string",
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
    "component",
    "component_name",
    "occurrence"
  ],
  "title": "MeshInserted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: .3mf, .stl, .obj, .ply (with faces), .glb or .gltf file (its meshes join the design as mesh bodies in a new component named after the file → component, component_name, occurrence; a glTF file's node tree becomes nested components held as one rigid group until component.unlock, a mesh placed again another occurrence, its materials the bodies' appearances, and its metres millimetres); name?; up?: z|y for a glTF file (default y: glTF has Y up, so the import's component is turned a quarter turn about X, Y becoming Z → stand_up: its occurrence; z: the file's axes are kept); units?: mm|cm|m|in|ft for an STL or OBJ file, or a PLY file with faces (default mm): the unit its coordinates are in, scaled to millimetres as the file is read (a 3MF or glTF file states its own). The design keeps the millimetre mesh and not the unit, so insert the file again to try another; origin?: bool (default false: the mesh keeps its file's coordinates; true: once read, scaled and stood up, the import's occurrence is moved so the box around its bodies is centred on X and Y of the active component with its lowest point on Z = 0 → moved_to_origin: [x, y, z], the shift made); crease_angle_degrees?: 0..180 (0 clears imported shading normals for the previous flat-shading behavior; positive angles regenerate angle-weighted normals across manifold edges below this crease angle; omitted keeps authored OBJ normals/smoothing groups, or flat shading when absent; geometry stays unchanged); geometry?: meshes|exact for an OpenUSD file (default meshes: its meshes as mesh bodies, a B-rep with no mesh left out; exact: its exact B-rep where it has one, a BrepArray's solids and shells, comes in as B-rep bodies of an Import feature, as file.insert_step brings a FreeCAD file read with reader: cadmpeg, its prims a product tree, a mesh that only shows a B-rep not read again, and only its meshes with no B-rep as mesh bodies → geometry: "exact"; up and origin work as for its meshes; crease_angle_degrees is refused)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "file.insert_mesh",
  "label": "Insert Mesh",
  "panel": "INSERT",
  "params": "path: .3mf, .stl, .obj, .ply (with faces), .glb or .gltf file (its meshes join the design as mesh bodies in a new component named after the file → component, component_name, occurrence; a glTF file's node tree becomes nested components held as one rigid group until component.unlock, a mesh placed again another occurrence, its materials the bodies' appearances, and its metres millimetres); name?; up?: z|y for a glTF file (default y: glTF has Y up, so the import's component is turned a quarter turn about X, Y becoming Z → stand_up: its occurrence; z: the file's axes are kept); units?: mm|cm|m|in|ft for an STL or OBJ file, or a PLY file with faces (default mm): the unit its coordinates are in, scaled to millimetres as the file is read (a 3MF or glTF file states its own). The design keeps the millimetre mesh and not the unit, so insert the file again to try another; origin?: bool (default false: the mesh keeps its file's coordinates; true: once read, scaled and stood up, the import's occurrence is moved so the box around its bodies is centred on X and Y of the active component with its lowest point on Z = 0 → moved_to_origin: [x, y, z], the shift made); crease_angle_degrees?: 0..180 (0 clears imported shading normals for the previous flat-shading behavior; positive angles regenerate angle-weighted normals across manifold edges below this crease angle; omitted keeps authored OBJ normals/smoothing groups, or flat shading when absent; geometry stays unchanged); geometry?: meshes|exact for an OpenUSD file (default meshes: its meshes as mesh bodies, a B-rep with no mesh left out; exact: its exact B-rep where it has one, a BrepArray's solids and shells, comes in as B-rep bodies of an Import feature, as file.insert_step brings a FreeCAD file read with reader: cadmpeg, its prims a product tree, a mesh that only shows a B-rep not read again, and only its meshes with no B-rep as mesh bodies → geometry: \"exact\"; up and origin work as for its meshes; crease_angle_degrees is refused)",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/file.insert_mesh.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.insert_mesh.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/file.insert_mesh.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/file.insert_mesh.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.insert_mesh.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.insert_mesh.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.insert_mesh.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.insert_mesh.md) | metadata changed | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/file.insert_mesh.md) | unchanged | input: modified, output: modified |
| [0.43.0](../../0.43.0/commands/file.insert_mesh.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/file.insert_mesh.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
