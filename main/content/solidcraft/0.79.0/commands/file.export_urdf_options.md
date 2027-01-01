{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "file.export_urdf_options",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/file.export_urdf_options.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/file.export_urdf_options.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/file.export_urdf_options.json)

## Input JSON Schema

Export the whole assembly as a robot description (URDF), with an STL mesh for each link written next to it (docs/urdf.md).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The \`.urdf\` file to write; the meshes go in its folder unless \`mesh\_prefix\` names another. |  |
| ` chord ` | ` number \| null ` | No | Instead of \`quality\`: one chord tolerance for every body, in mm, from 0.001 to 1000 (the farthest a facet may stand off a curved face; coarser gives fewer triangles). Refused with \`quality\`. Default: none, \`quality\` decides. | default: ` null `; minimum: ` 0.001 `; maximum: ` 1000.0 ` |
| ` effort ` | ` number \| null ` | No | The effort limit of joints with none saved (\`joint.dynamics\`), a positive number. Default: 1000. | default: ` null `; format: ` "double" ` |
| ` expand_linked ` | ` boolean \| null ` | No | Read the designs linked components name and put their links, joints, motion links (\`\<mimic\>\` with \`mimic\`), joint dynamics and physical overrides into the robot, each element named behind its placement path (\`Arm/Elbow\`, written \`Arm\_Elbow\`). False keeps every linked component one welded link, as before. A design that cannot be read, links back to one being expanded or is nested more than 8 levels deep stays welded, with its reason in \`report\`. Default: false. | default: ` null ` |
| ` images ` | ` boolean \| null ` | No | Also write each picture shown on the model (Canvas or Decal) as a textured COLLADA quad and its image, in one more \`\<visual\>\` of its part's link. Default: false. | default: ` null ` |
| ` mesh_prefix ` | ` string \| null ` | No | Put before each mesh file name in the URDF, such as \`meshes/\` or \`package://robot/meshes/\`; a folder in it is where the meshes are written, made if missing. Default: none. | default: ` null ` |
| ` mimic ` | ` boolean \| null ` | No | Write motion links as \`\<mimic\>\`. Default: false (each joint free). | default: ` null ` |
| ` place_meshes ` | ` boolean \| null ` | No | Write the meshes where \`mesh\_prefix\` points, making its folder if missing; false keeps every mesh next to the \`.urdf\` whatever the prefix says. Default: false. | default: ` null ` |
| ` pose ` | [` RobotPose `](#input-json-schema-type-robotpose) \| ` null ` | No | The joint values the file is written at: \`current\` or \`reference\` (every joint at its zero, moved into its limits). A URDF has no starting pose (its joints are at their zero), so both give the same file; MJCF and SDF write their bodies and joints at it. Default: current. |  |
| ` quality ` | [` MeshQualityParam `](#input-json-schema-type-meshqualityparam) \| ` null ` | No | How closely the link meshes follow curved faces. Default: standard. |  |
| ` velocity ` | ` number \| null ` | No | The velocity limit of joints with none saved (\`joint.dynamics\`), a positive number. Default: 10. | default: ` null `; format: ` "double" ` |


### Structure: ` pose `

- ` anyOf 1 ` — [` RobotPose `](#input-json-schema-type-robotpose)
- ` anyOf 2 ` — ` null `

### Structure: ` quality `

- ` anyOf 1 ` — [` MeshQualityParam `](#input-json-schema-type-meshqualityparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type MeshQualityParam

` "standard" ` \| ` "fine" ` \| ` "finest" `

How closely an exported mesh follows curved faces.

- ` oneOf 1 ` — ` "standard" `: A chord tolerance of 2e-4 of each body's size.
- ` oneOf 2 ` — ` "fine" `: 5e-5 of each body's size.
- ` oneOf 3 ` — ` "finest" `: 1e-5 of each body's size.

#### Input JSON Schema type RobotPose

` "current" ` \| ` "reference" `

The joint values a robot file is written at (\`pose\`).

- ` oneOf 1 ` — ` "current" `: The design as it is now.
- ` oneOf 2 ` — ` "reference" `: Every joint at its zero, moved into its limits, motion links applied.

### Exact Input JSON Schema

```json
{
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
    },
    "RobotPose": {
      "description": "The joint values a robot file is written at (`pose`).",
      "oneOf": [
        {
          "const": "current",
          "description": "The design as it is now.",
          "type": "string"
        },
        {
          "const": "reference",
          "description": "Every joint at its zero, moved into its limits, motion links applied.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Export the whole assembly as a robot description (URDF), with an STL mesh for each link\nwritten next to it (docs/urdf.md).",
  "properties": {
    "chord": {
      "default": null,
      "description": "Instead of `quality`: one chord tolerance for every body, in mm, from 0.001 to 1000 (the\nfarthest a facet may stand off a curved face; coarser gives fewer triangles). Refused with\n`quality`. Default: none, `quality` decides.",
      "maximum": 1000.0,
      "minimum": 0.001,
      "type": [
        "number",
        "null"
      ]
    },
    "effort": {
      "default": null,
      "description": "The effort limit of joints with none saved (`joint.dynamics`), a positive number. Default: 1000.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "expand_linked": {
      "default": null,
      "description": "Read the designs linked components name and put their links, joints, motion links\n(`<mimic>` with `mimic`), joint dynamics and physical overrides into the robot, each element\nnamed behind its placement path (`Arm/Elbow`, written `Arm_Elbow`). False keeps every linked\ncomponent one welded link, as before. A design that cannot be read, links back to one being\nexpanded or is nested more than 8 levels deep stays welded, with its reason in `report`.\nDefault: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "images": {
      "default": null,
      "description": "Also write each picture shown on the model (Canvas or Decal) as a textured COLLADA quad\nand its image, in one more `<visual>` of its part's link. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "mesh_prefix": {
      "default": null,
      "description": "Put before each mesh file name in the URDF, such as `meshes/` or\n`package://robot/meshes/`; a folder in it is where the meshes are written, made if missing.\nDefault: none.",
      "type": [
        "string",
        "null"
      ]
    },
    "mimic": {
      "default": null,
      "description": "Write motion links as `<mimic>`. Default: false (each joint free).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "path": {
      "description": "The `.urdf` file to write; the meshes go in its folder unless `mesh_prefix` names another.",
      "type": "string"
    },
    "place_meshes": {
      "default": null,
      "description": "Write the meshes where `mesh_prefix` points, making its folder if missing; false keeps\nevery mesh next to the `.urdf` whatever the prefix says. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "pose": {
      "anyOf": [
        {
          "$ref": "#/$defs/RobotPose"
        },
        {
          "type": "null"
        }
      ],
      "description": "The joint values the file is written at: `current` or `reference` (every joint at its zero,\nmoved into its limits). A URDF has no starting pose (its joints are at their zero), so both\ngive the same file; MJCF and SDF write their bodies and joints at it. Default: current."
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
      "description": "How closely the link meshes follow curved faces. Default: standard."
    },
    "velocity": {
      "default": null,
      "description": "The velocity limit of joints with none saved (`joint.dynamics`), a positive number. Default: 10.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "path"
  ],
  "title": "ExportUrdfParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.export\_urdf\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` files ` | ` array ` of (` string `) | Yes | Every file written, the meshes first and the \`.urdf\` last. |  |
| ` format ` | ` string ` | Yes | Always Urdf. |  |
| ` joints ` | ` integer ` | Yes | How many joints the robot has. | minimum: ` 0 `; format: ` "uint" ` |
| ` links ` | ` integer ` | Yes | How many links the robot has. | minimum: ` 0 `; format: ` "uint" ` |
| ` path ` | ` string ` | Yes | The \`.urdf\` file written. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What the export could not carry over as it is in the design. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` modelled_threads ` | ` integer \| null ` | No | \`file.export\` with \`model\_threads\`: how many thread features were modelled in the copy the files are written from (the same count as the other formats' replies). | minimum: ` 0 `; format: ` "uint" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` report ` | [` RobotExportReport `](#output-json-schema-type-robotexportreport) \| ` null ` | No | The joints that came out of expanded linked designs, the joints left out with their reasons, and the components held as one welded block. Only when the call gave \`expand\_linked\` or \`pose\`. |  |


### Structure: ` files `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` report `

- ` anyOf 1 ` — [` RobotExportReport `](#output-json-schema-type-robotexportreport)
- ` anyOf 2 ` — ` null `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ExpandedJointReport

` object `

A joint of an expanded linked design.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` string ` | Yes | The joint's own name in its design. |  |
| ` kind ` | ` string ` | Yes | The joint's kind in the design: \`revolute\`, \`slider\`, \`rigid\`... |  |
| ` name ` | ` string ` | Yes | The element's name in the file. |  |
| ` occurrence_path ` | ` string ` | Yes | The placement path of the linked design it came from, \`A/B\` for a design linked in \`B\` inside a design linked as \`A\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RobotExportReport

` object `

What a robot export (URDF, MJCF, SDF with its kinematics) did with the design's joints and linked designs.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` expanded ` | ` array ` of ([` ExpandedJointReport `](#output-json-schema-type-expandedjointreport)) | Yes | The joints that came out of expanded linked designs (\`expand\_linked\`). |  |
| ` skipped ` | ` array ` of ([` SkippedJointReport `](#output-json-schema-type-skippedjointreport)) | Yes | The joints the file does not hold as joints, and why: one that closes a loop (MJCF holds those it can as equality constraints), a relation with no joint of its own, a suppressed one, one whose origins do not resolve. |  |
| ` welded ` | ` array ` of ([` WeldedComponentReport `](#output-json-schema-type-weldedcomponentreport)) | Yes | The components held as one welded block: a linked design that was not expanded (with the reason), and a placement fixed where it is because no joint reaches it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SkippedJointReport

` object `

A joint a robot file leaves out or holds fixed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` string ` | Yes | The joint's name in its design. |  |
| ` occurrence_path ` | ` string ` | Yes | The placement path of the linked design it is in; empty for the design itself. |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type WeldedComponentReport

` object `

A component the file holds as one welded block.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` string ` | Yes | The component's name, or the link's. |  |
| ` occurrence_path ` | ` string ` | Yes | The placement path of the linked design it is in; empty for the design itself. |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ExpandedJointReport": {
      "description": "A joint of an expanded linked design.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint's own name in its design.",
          "type": "string"
        },
        "kind": {
          "description": "The joint's kind in the design: `revolute`, `slider`, `rigid`...",
          "type": "string"
        },
        "name": {
          "description": "The element's name in the file.",
          "type": "string"
        },
        "occurrence_path": {
          "description": "The placement path of the linked design it came from, `A/B` for a design linked in `B`\ninside a design linked as `A`.",
          "type": "string"
        }
      },
      "required": [
        "name",
        "joint",
        "occurrence_path",
        "kind"
      ],
      "type": "object"
    },
    "RobotExportReport": {
      "description": "What a robot export (URDF, MJCF, SDF with its kinematics) did with the design's joints and\nlinked designs.",
      "properties": {
        "expanded": {
          "description": "The joints that came out of expanded linked designs (`expand_linked`).",
          "items": {
            "$ref": "#/$defs/ExpandedJointReport"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "skipped": {
          "description": "The joints the file does not hold as joints, and why: one that closes a loop (MJCF holds\nthose it can as equality constraints), a relation with no joint of its own, a suppressed\none, one whose origins do not resolve.",
          "items": {
            "$ref": "#/$defs/SkippedJointReport"
          },
          "type": "array"
        },
        "welded": {
          "description": "The components held as one welded block: a linked design that was not expanded (with the\nreason), and a placement fixed where it is because no joint reaches it.",
          "items": {
            "$ref": "#/$defs/WeldedComponentReport"
          },
          "type": "array"
        }
      },
      "required": [
        "expanded",
        "skipped",
        "welded"
      ],
      "type": "object"
    },
    "SkippedJointReport": {
      "description": "A joint a robot file leaves out or holds fixed.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint's name in its design.",
          "type": "string"
        },
        "occurrence_path": {
          "description": "The placement path of the linked design it is in; empty for the design itself.",
          "type": "string"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "joint",
        "occurrence_path",
        "reason"
      ],
      "type": "object"
    },
    "WeldedComponentReport": {
      "description": "A component the file holds as one welded block.",
      "properties": {
        "component": {
          "description": "The component's name, or the link's.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence_path": {
          "description": "The placement path of the linked design it is in; empty for the design itself.",
          "type": "string"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "component",
        "occurrence_path",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.export_urdf` returns.",
  "properties": {
    "files": {
      "description": "Every file written, the meshes first and the `.urdf` last.",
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
      "description": "Always Urdf.",
      "type": "string"
    },
    "joints": {
      "description": "How many joints the robot has.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "links": {
      "description": "How many links the robot has.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "modelled_threads": {
      "description": "`file.export` with `model_threads`: how many thread features were modelled in the copy the\nfiles are written from (the same count as the other formats' replies).",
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
      "description": "The `.urdf` file written.",
      "type": "string"
    },
    "report": {
      "anyOf": [
        {
          "$ref": "#/$defs/RobotExportReport"
        },
        {
          "type": "null"
        }
      ],
      "description": "The joints that came out of expanded linked designs, the joints left out with their\nreasons, and the components held as one welded block. Only when the call gave\n`expand_linked` or `pose`."
    },
    "warnings": {
      "description": "What the export could not carry over as it is in the design.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "path",
    "format",
    "files",
    "links",
    "joints",
    "warnings"
  ],
  "title": "UrdfExportResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path; mesh_prefix? (before each mesh file name); place_meshes? (default false: the meshes next to the .urdf; true: where mesh_prefix points, its folder made); effort? (default 1000), velocity? (default 10): for joints with none saved; quality?: standard|fine|finest (default standard: the link meshes, as file.export_stl); chord?: mm, 0.001 to 1000 (instead of quality: the farthest a facet may stand off a curved face, the same for every body; coarser gives fewer triangles); mimic? (default false; true: motion links as <mimic>); images?: bool (default false); expand_linked?: bool (default false: each linked component is one welded link; true: the links, joints, <mimic> links, joint dynamics and mass overrides of the designs linked components name are read, through the folders you may use, and put in the robot, each element named behind its placement path such as Arm_Elbow; a design that cannot be read, links back to one being expanded or is nested more than 8 levels deep stays one welded link, with its reason in report); pose?: current|reference (default current; a URDF has no starting pose, its joints are at their zero, so both give the same file) → {path, format, files, links, joints, warnings, report?: {expanded, skipped, welded} (with expand_linked or pose)}: the whole assembly as a robot, with STL meshes written next to it, or where mesh_prefix points with place_meshes; called from a script or MCP it exports as file.export_urdf does; in the app it opens the export's options (mesh prefix, limits, mimic, where the meshes go) first; docs/urdf.md
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.export_urdf_options",
  "label": "Export URDF with Options",
  "panel": "",
  "params": "path; mesh_prefix? (before each mesh file name); place_meshes? (default false: the meshes next to the .urdf; true: where mesh_prefix points, its folder made); effort? (default 1000), velocity? (default 10): for joints with none saved; quality?: standard|fine|finest (default standard: the link meshes, as file.export_stl); chord?: mm, 0.001 to 1000 (instead of quality: the farthest a facet may stand off a curved face, the same for every body; coarser gives fewer triangles); mimic? (default false; true: motion links as <mimic>); images?: bool (default false); expand_linked?: bool (default false: each linked component is one welded link; true: the links, joints, <mimic> links, joint dynamics and mass overrides of the designs linked components name are read, through the folders you may use, and put in the robot, each element named behind its placement path such as Arm_Elbow; a design that cannot be read, links back to one being expanded or is nested more than 8 levels deep stays one welded link, with its reason in report); pose?: current|reference (default current; a URDF has no starting pose, its joints are at their zero, so both give the same file) → {path, format, files, links, joints, warnings, report?: {expanded, skipped, welded} (with expand_linked or pose)}: the whole assembly as a robot, with STL meshes written next to it, or where mesh_prefix points with place_meshes; called from a script or MCP it exports as file.export_urdf does; in the app it opens the export's options (mesh prefix, limits, mimic, where the meshes go) first; docs/urdf.md",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | input: modified, output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
