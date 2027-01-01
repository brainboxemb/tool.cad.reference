{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "file.export",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/file.export.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/file.export.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/file.export.json)

## Input JSON Schema

Export bodies, or the whole design, to a file. \`format\` names the format; without it the path's extension does. STL, OBJ and 3MF take \`quality\` or \`chord\` (and 3MF \`objects\`); URDF takes \`mesh\_prefix\`, \`effort\`, \`velocity\`, \`mimic\`, \`place\_meshes\`, \`images\`, \`quality\` and \`chord\` and, as MJCF does, exports the whole assembly; SDF takes \`name\`, \`static\`, \`gravity\`, \`mesh\_uris\`, \`model\_uris\`, \`simple\_collisions\`, \`quality\` and \`chord\` and writes a model folder; URDF, MJCF and SDF also take \`expand\_linked\` (the linked designs' own links and joints) and \`pose\` (\`current\` or \`reference\`), and SDF \`kinematics\` (every link and joint instead of one link); with any of them the reply carries \`report\`; design JSON the complete document.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string \| null ` | Yes | The file to write. A multi-file plugin writes a zip for a .zip ending, otherwise a folder. | default: ` null ` |
| ` base_frame ` | ` string \| null ` | No | OpenUSD physics only: a named joint origin (\`joint.origin\`) on a part placed in the design itself: that part's link is written about the origin's point (an IMU's, so the base's velocity is the one it measures), its axes kept; its meshes, mass and joint frames follow, so nothing moves in the world. Default: the part's own frame. | default: ` null ` |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to export, by name. Default: every body. Design JSON, URDF and MJCF export the complete design, so they refuse a list. |  |
| ` chord ` | ` number \| null ` | No | Instead of \`quality\`, for the same formats: one chord tolerance for every body, in mm, from 0.001 to 1000. Refused with \`quality\`. Default: none, \`quality\` decides. | default: ` null `; minimum: ` 0.001 `; maximum: ` 1000.0 ` |
| ` couplings ` | [` UsdCouplings `](#input-json-schema-type-usdcouplings) \| ` null ` | No | OpenUSD physics only: how motion links are written. \`joints\`: PhysX gear and rack-and-pinion joints beside the articulation, which Newton does not read; \`mimic\`: a mimic constraint on the follower joint (\`PhysxMimicJointAPI\`), inside the articulation, read by Newton and PhysX (a link whose driver has no limits, or whose joints are in different articulations, stays a joint, with a warning). Default: joints. |  |
| ` curved_faces ` | [` CurvedFacesParam `](#input-json-schema-type-curvedfacesparam) \| ` null ` | No | STL, 3MF and OBJ only: how the curved faces are meshed, shaped (refined to the chord, then shaped to a smallest angle of 25 degrees) or chord (refined to the chord alone; far fewer triangles on narrow or long faces); refused for the other formats. Default: shaped. |  |
| ` effort ` | ` number \| null ` | No | URDF only: each joint's effort limit, a positive number. Default: 1000. | default: ` null `; format: ` "double" ` |
| ` exact_brep ` | ` boolean \| null ` | No | OpenUSD only: write each body's exact shape (B-rep) beside its mesh. Default: from \`purpose\` (true for interchange, false for distribution). | default: ` null ` |
| ` expand_linked ` | ` boolean \| null ` | No | URDF, MJCF and SDF only: read the designs linked components name and put their links, joints, motion links, joint dynamics and physical overrides into the robot, in place of one welded block each (SDF: implies \`kinematics\`). Default: false. | default: ` null ` |
| ` face_ids ` | ` boolean \| null ` | No | GLB only: true gives every vertex the number of the B-rep face it is on, as the vertex attribute \`\_FACE\_ID\` (0-based, in the body's own face order, as 3mf-tagged has it); refused for the other formats. Default: false. | default: ` null ` |
| ` flat_faces ` | [` FlatFacesParam `](#input-json-schema-type-flatfacesparam) \| ` null ` | No | STL, 3MF and OBJ only: how the faces on a plane are meshed, shaped (as every curved face) or compact (from the face's boundary alone; a box is 12 triangles); refused for the other formats. Default: shaped. |  |
| ` floating_base ` | ` boolean \| null ` | No | OpenUSD physics only: leave each grounded placement free rather than fixed to the world, so a robot floats; its articulation stays rooted there. Default: false. | default: ` null ` |
| ` follower_margin ` | ` number \| null ` | No | OpenUSD physics only: how far past its leader's range a follower without limits of its own may move (degrees for a revolute follower, mm for a slider), so that the leader's limit stops the pair first. Default: 0. | default: ` null `; format: ` "double" ` |
| ` format ` | ` string \| null ` | No | The format: stl, stla, obj, osd, step, 3mf, 3mf-tagged, glb, usd, 3dm, urdf, mjcf, sdf, scad (the design's steps as OpenSCAD code, docs/openscad.md) or json, or a file name whose extension names it (a \`.xml\` path alone is not MJCF), or an installed exporter plugin as \`plugin\_id.entry\` (\`plugin.list\`'s \`exporters\`). Default: from the path's extension; an extension SolidCraft does not write goes to the exporter plugin that claims it. | default: ` null ` |
| ` gravity ` | ` boolean \| null ` | No | SDF only: false writes \`\<gravity\>false\</gravity\>\` on every link. Default: true. | default: ` null ` |
| ` hierarchy ` | ` boolean \| null ` | No | GLB only: true writes each component occurrence as a node named after it, holding its part's bodies in the part's frame, so a viewer can move each part on its own; false writes every body directly under the root in world coordinates, named as the model names it (as SolidCraft 0.40 did). Default: true. Not read for the other formats. | default: ` null ` |
| ` images ` | ` boolean \| null ` | No | URDF and OpenUSD only: also write each picture shown on the model as a textured visual (OpenUSD: in a \`.usdz\` package). Default: false. | default: ` null ` |
| ` instance_suffix ` | ` boolean \| null ` | No | STEP assembly only: true, the default, keeps the \`:1\`, \`:2\`, ... occurrence index suffix on exported occurrence names; false strips the trailing \`:n\` suffix to preserve clean base names (#31153). Not read for the other formats. | default: ` null ` |
| ` kinematics ` | ` boolean \| null ` | No | SDF only: write every link and joint of the assembly, not the one link the bodies make. Default: false. | default: ` null ` |
| ` lay_on_print_faces ` | ` boolean \| null ` | No | STL and 3MF only: true writes each body with a print face laid on it, as \`file.export\_stl\` has it; refused for the other formats. Default: false. Not read for URDF. | default: ` null ` |
| ` link_names ` | [` UsdLinkNames `](#input-json-schema-type-usdlinknames) \| ` null ` | No | OpenUSD only: \`occurrence\` names each placement as the design does (\`Arm\_1\`); \`component\` names a component placed once after the component (\`Arm\`). Default: occurrence. |  |
| ` mesh_prefix ` | ` string \| null ` | No | URDF only: put before each mesh file name, such as \`package://robot/meshes/\`. Default: none. | default: ` null ` |
| ` mesh_uris ` | [` MeshUrisParam `](#input-json-schema-type-meshurisparam) \| ` null ` | No | SDF only: how \`model.sdf\` names its meshes and images, \`relative\`, \`model\` (\`model://\`), \`file\` (\`file://\` and the model folder's full path) or \`both\` (\`model.sdf\` with \`model://\` and \`model\_file\_uris.sdf\` with \`file://\`). Default: relative. |  |
| ` mimic ` | ` boolean \| null ` | No | URDF only: write motion links as \`\<mimic\>\`. Default: false, each joint free. | default: ` null ` |
| ` model_threads ` | ` null ` \| ` enum ` \| ` array ` of (` string `) | No | The cosmetic threads to write as modelled threads in the file only (#24613): \`none\`, \`all\`, or a list of thread and hole feature names. The design keeps them cosmetic; a thread that cannot be modelled stays cosmetic in the file, with a warning. Refused for design JSON, which writes the design as it is. Default: none. |  |
| ` model_uris ` | ` boolean \| null ` | No | SDF only, older: true is \`mesh\_uris: model\`, false \`relative\`; refused when it says otherwise than a given \`mesh\_uris\`. Default: false. | default: ` null ` |
| ` name ` | ` string \| null ` | No | SDF and OpenUSD only: the model's name (OpenUSD: the root prim's). Default: the folder's name (SDF); the design's name (OpenUSD). | default: ` null ` |
| ` objects ` | [` ObjectsParam `](#input-json-schema-type-objectsparam) \| ` null ` | No | What each object in a 3MF file holds. Default: body; \`component\` is refused for the other formats. Not read for URDF. |  |
| ` options ` | ` object \| null ` | No | An exporter plugin's options, as its slot declares them. Refused for SolidCraft's own formats. Default: the slot's defaults. | default: ` null ` |
| ` overwrite ` | ` boolean \| null ` | No | Multi-file plugin folder output only: allow replacement of existing files (default false). | default: ` null ` |
| ` physics ` | ` boolean \| null ` | No | OpenUSD only: also write the joints, the grounded placements and each component's mass as OpenUSD physics, for a simulator. Default: false. | default: ` null ` |
| ` physics_scene ` | ` boolean \| null ` | No | OpenUSD physics only: write a \`PhysicsScene\` (gravity) into the file. An asset loaded into a simulator's own scene leaves it out (false). Default: true. | default: ` null ` |
| ` place_meshes ` | ` boolean \| null ` | No | URDF only: write the meshes where \`mesh\_prefix\` points, making the folder. Default: false, next to the \`.urdf\` whatever the prefix says. | default: ` null ` |
| ` pose ` | [` RobotPose `](#input-json-schema-type-robotpose) \| ` null ` | No | URDF, MJCF and SDF only: the joint values the file is written at, \`current\` or \`reference\` (every joint at its zero, moved into its limits). Default: current. |  |
| ` purpose ` | [` UsdPurpose `](#input-json-schema-type-usdpurpose) \| ` null ` | No | OpenUSD only: what the file is for. \`interchange\` (for another CAD program: each body's exact shape beside its mesh, Z up) or \`distribution\` (for a viewer, such as AR Quick Look on an iPhone, or a game engine: meshes only, with the pictures shown on the model, a grey material on each body with no colour, Y up unless \`physics\` is written). \`exact\_brep\` and \`images\` override what it holds. Default: interchange. |  |
| ` quality ` | [` MeshQualityParam `](#input-json-schema-type-meshqualityparam) \| ` null ` | No | How closely the mesh follows curved faces (STL, OBJ, 3MF, GLB, OpenUSD, Rhino, URDF and SDF). Default: standard. |  |
| ` read_back ` | ` boolean \| null ` | No | OpenUSD physics only: read the written file again and say of each joint setting in \`joint\_settings\` whether the file holds it: the same, another number, or none. It reads the file with SolidCraft's own reader and runs no simulator. Default: false. | default: ` null ` |
| ` render_setup ` | ` string \| null ` | No | OpenUSD only: the saved render setup whose image textures a \`.usdz\` package holds. Default: none, each body written with its look. | default: ` null ` |
| ` self_collision ` | ` boolean \| null ` | No | OpenUSD physics only: whether an articulation's links collide with each other (\`physxArticulation:enabledSelfCollisions\`). Default: not written, the simulator decides. | default: ` null ` |
| ` simple_collisions ` | ` boolean \| null ` | No | SDF with \`kinematics\` only: each closed body whose collision shape is Automatic collides as the box, cylinder or sphere that fits it best. Default: false, as its mesh. | default: ` null ` |
| ` sketch_curves ` | [` SketchCurvesParam `](#input-json-schema-type-sketchcurvesparam) \| ` null ` | No | STEP and IGES (SolidCraft's own writers) only: the curves of sketches to write beside the bodies, as \`file.export\_step\` has it: true for every sketch the view shows, or the sketches by name or id. In IGES each sketch is one named group, where the design shows it. Default: false, no curves; refused for the other formats. |  |
| ` sketch_curves_only ` | ` boolean \| null ` | No | With \`sketch\_curves\`: true writes the curves alone, without a body. Refused with a non-empty \`bodies\` and with \`visible\_only\`. Default: false, the bodies too. | default: ` null ` |
| ` solids ` | [` SolidsParam `](#input-json-schema-type-solidsparam) \| ` null ` | No | ASCII STL (\`stla\`) only: \`face\` writes one named solid for each B-rep face, as \`file.export\_stl\` has it; refused for the other formats. Default: body. |  |
| ` stamp ` | ` boolean \| null ` | No | STEP (SolidCraft's own writer) only: add the design's provenance stamp to the header's FILE\_DESCRIPTION, for \`file.verify\_export\`. Default: false, the header as before; refused for the other formats. | default: ` null ` |
| ` static ` | ` boolean \| null ` | No | SDF only: true for scenery Gazebo never moves, false gives the link its mass. Default: true. | default: ` null ` |
| ` tendons ` | ` null ` \| ` boolean ` \| ` array ` of (` string `) | No | MJCF only: the cable routes written as spatial tendons through a site at each anchor: true for every route, or a list of route names. Default: none. | default: ` null ` |
| ` velocity ` | ` number \| null ` | No | URDF only: each joint's velocity limit, a positive number. Default: 10. | default: ` null `; format: ` "double" ` |
| ` visible_only ` | ` boolean \| null ` | No | True writes only the bodies the view shows, leaving hidden bodies out. When a body is hidden, STEP by SolidCraft's own writer keeps the components of the bodies shown, and the other formats write those bodies as they write a list of \`bodies\`. Refused with a non-empty \`bodies\`, when no body is visible, for an exporter plugin, and for design JSON, URDF, MJCF and SDF. Default: false, every body. | default: ` null ` |
| ` writer ` | [` ExportWriter `](#input-json-schema-type-exportwriter) \| ` null ` | No | STEP and IGES only: which program writes the file. Default: solidcraft, SolidCraft's own writers; cadmpeg writes it from the design through cadmpeg's neutral model (STEP AP242 with the components, IGES 5.3 with each body where the design shows it), with warnings for what it leaves out. Refused for the other formats. |  |


### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` couplings `

- ` anyOf 1 ` — [` UsdCouplings `](#input-json-schema-type-usdcouplings)
- ` anyOf 2 ` — ` null `

### Structure: ` curved_faces `

- ` anyOf 1 ` — [` CurvedFacesParam `](#input-json-schema-type-curvedfacesparam)
- ` anyOf 2 ` — ` null `

### Structure: ` flat_faces `

- ` anyOf 1 ` — [` FlatFacesParam `](#input-json-schema-type-flatfacesparam)
- ` anyOf 2 ` — ` null `

### Structure: ` link_names `

- ` anyOf 1 ` — [` UsdLinkNames `](#input-json-schema-type-usdlinknames)
- ` anyOf 2 ` — ` null `

### Structure: ` mesh_uris `

- ` anyOf 1 ` — [` MeshUrisParam `](#input-json-schema-type-meshurisparam)
- ` anyOf 2 ` — ` null `

### Structure: ` model_threads `

- ` anyOf 1 ` — ` null `
- ` anyOf 2 ` — ` enum `: enum: ` ["none", "all"] `
- ` anyOf 3 ` — ` array ` of (` string `)
    - ` Array item ` — ` string `: minLength: ` 1 `

### Structure: ` objects `

- ` anyOf 1 ` — [` ObjectsParam `](#input-json-schema-type-objectsparam)
- ` anyOf 2 ` — ` null `

### Structure: ` pose `

- ` anyOf 1 ` — [` RobotPose `](#input-json-schema-type-robotpose)
- ` anyOf 2 ` — ` null `

### Structure: ` purpose `

- ` anyOf 1 ` — [` UsdPurpose `](#input-json-schema-type-usdpurpose)
- ` anyOf 2 ` — ` null `

### Structure: ` quality `

- ` anyOf 1 ` — [` MeshQualityParam `](#input-json-schema-type-meshqualityparam)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch_curves `

- ` anyOf 1 ` — [` SketchCurvesParam `](#input-json-schema-type-sketchcurvesparam)
- ` anyOf 2 ` — ` null `

### Structure: ` solids `

- ` anyOf 1 ` — [` SolidsParam `](#input-json-schema-type-solidsparam)
- ` anyOf 2 ` — ` null `

### Structure: ` tendons `

- ` anyOf 1 ` — ` null `
- ` anyOf 2 ` — ` boolean `
- ` anyOf 3 ` — ` array ` of (` string `): minItems: ` 1 `
    - ` Array item ` — ` string `: minLength: ` 1 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

### Structure: ` writer `

- ` anyOf 1 ` — [` ExportWriter `](#input-json-schema-type-exportwriter)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type CurvedFacesParam

` "shaped" ` \| ` "chord" `

How a mesh export meshes the faces that do not lie on a plane (#25950).

- ` oneOf 1 ` — ` "shaped" `: Points a set side apart, refined to the chord, then shaped to a smallest angle of 25 degrees.
- ` oneOf 2 ` — ` "chord" `: Refined to the chord and the side alone, with no shaping to an angle: within the chord asked of the surface, in far fewer triangles on a narrow or long face (a 0.75 mm sheet 900 mm long, bent 60 degrees: 934 instead of 4,714). For 3D printing, where the count matters more than the triangles' shape.

#### Input JSON Schema type ExportWriter

` "solidcraft" ` \| ` "cadmpeg" `

Which program writes a STEP or IGES file.

- ` oneOf 1 ` — ` "solidcraft" `: SolidCraft's own STEP and IGES writers (the default).
- ` oneOf 2 ` — ` "cadmpeg" `: cadmpeg's, from the design written into its neutral model.

#### Input JSON Schema type FlatFacesParam

` "shaped" ` \| ` "compact" `

How a mesh export meshes the faces that lie on a plane (#24520).

- ` oneOf 1 ` — ` "shaped" `: As every curved face: points a set side apart, shaped to a smallest angle of 25 degrees.
- ` oneOf 2 ` — ` "compact" `: From the face's boundary alone, as few triangles as it allows: a box is 12. Curved faces are meshed as \`curved\_faces\` says, and the mesh stays closed.

#### Input JSON Schema type MeshQualityParam

` "standard" ` \| ` "fine" ` \| ` "finest" `

How closely an exported mesh follows curved faces.

- ` oneOf 1 ` — ` "standard" `: A chord tolerance of 2e-4 of each body's size.
- ` oneOf 2 ` — ` "fine" `: 5e-5 of each body's size.
- ` oneOf 3 ` — ` "finest" `: 1e-5 of each body's size.

#### Input JSON Schema type MeshUrisParam

` "relative" ` \| ` "model" ` \| ` "file" ` \| ` "both" `

How an SDF model names its meshes and images (\`mesh\_uris\`).

- ` oneOf 1 ` — ` "relative" `: Relative to \`model.sdf\`: \`meshes/part.stl\`.
- ` oneOf 2 ` — ` "model" `: \`model://\<folder\>/meshes/part.stl\`, which Gazebo finds through its resource path.
- ` oneOf 3 ` — ` "file" `: \`file://\` and the model folder's full path, which RViz reads.
- ` oneOf 4 ` — ` "both" `: \`model.sdf\` with \`model://\`, and \`model\_file\_uris.sdf\` beside it with \`file://\`.

#### Input JSON Schema type ObjectsParam

` "body" ` \| ` "component" `

What each 3MF object holds.

- ` oneOf 1 ` — ` "body" `: One object per body.
- ` oneOf 2 ` — ` "component" `: One object for each placed component with two or more bodies, with those bodies as its parts, so a slicer loads them as one object with parts; other bodies stay objects of their own.

#### Input JSON Schema type RobotPose

` "current" ` \| ` "reference" `

The joint values a robot file is written at (\`pose\`).

- ` oneOf 1 ` — ` "current" `: The design as it is now.
- ` oneOf 2 ` — ` "reference" `: Every joint at its zero, moved into its limits, motion links applied.

#### Input JSON Schema type SketchCurvesParam

` boolean ` \| ` string ` \| ` array ` of (` string ` \| ` integer `)

True for the sketches the view shows, the name of one sketch, or a list of names and ids. In the list a number is an id; a string is an exact name, then an id.

- ` anyOf 1 ` — ` boolean `
- ` anyOf 2 ` — ` string `
- ` anyOf 3 ` — ` array ` of (` string ` \| ` integer `): maxItems: ` 10000 `
    - ` Array item ` — ` string ` \| ` integer `
        - ` anyOf 1 ` — ` string `
        - ` anyOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type SolidsParam

` "body" ` \| ` "face" `

What \`solids\` splits an STL export into.

- ` oneOf 1 ` — ` "body" `: One solid for the file, as always.
- ` oneOf 2 ` — ` "face" `: One named solid for each B-rep face (ASCII STL only).

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type UsdCouplings

` string `

How an OpenUSD physics export writes motion links (\[\`ExportParams::couplings\`\]). enum: ` ["mimic", "joints"] `


#### Input JSON Schema type UsdLinkNames

` string `

How an OpenUSD export names placements (\[\`ExportParams::link\_names\`\]). enum: ` ["occurrence", "component"] `


#### Input JSON Schema type UsdPurpose

` "interchange" ` \| ` "distribution" `

What an OpenUSD file is for: the defaults of what it holds.

- ` oneOf 1 ` — ` "interchange" `: For another CAD program: each body's exact shape beside its mesh (the default).
- ` oneOf 2 ` — ` "distribution" `: For a viewer (an iPhone's AR Quick Look among them), a game engine or a store: meshes only, with the pictures shown on the model, and Y up (Z up when \`physics\` is written).

### Exact Input JSON Schema

```json
{
  "$defs": {
    "CurvedFacesParam": {
      "description": "How a mesh export meshes the faces that do not lie on a plane (#25950).",
      "oneOf": [
        {
          "const": "shaped",
          "description": "Points a set side apart, refined to the chord, then shaped to a smallest angle of 25\ndegrees.",
          "type": "string"
        },
        {
          "const": "chord",
          "description": "Refined to the chord and the side alone, with no shaping to an angle: within the chord\nasked of the surface, in far fewer triangles on a narrow or long face (a 0.75 mm sheet 900 mm long,\nbent 60 degrees: 934 instead of 4,714). For 3D printing, where the count matters more\nthan the triangles' shape.",
          "type": "string"
        }
      ]
    },
    "ExportWriter": {
      "description": "Which program writes a STEP or IGES file.",
      "oneOf": [
        {
          "const": "solidcraft",
          "description": "SolidCraft's own STEP and IGES writers (the default).",
          "type": "string"
        },
        {
          "const": "cadmpeg",
          "description": "cadmpeg's, from the design written into its neutral model.",
          "type": "string"
        }
      ]
    },
    "FlatFacesParam": {
      "description": "How a mesh export meshes the faces that lie on a plane (#24520).",
      "oneOf": [
        {
          "const": "shaped",
          "description": "As every curved face: points a set side apart, shaped to a smallest angle of 25 degrees.",
          "type": "string"
        },
        {
          "const": "compact",
          "description": "From the face's boundary alone, as few triangles as it allows: a box is 12. Curved faces\nare meshed as `curved_faces` says, and the mesh stays closed.",
          "type": "string"
        }
      ]
    },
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
    "MeshUrisParam": {
      "description": "How an SDF model names its meshes and images (`mesh_uris`).",
      "oneOf": [
        {
          "const": "relative",
          "description": "Relative to `model.sdf`: `meshes/part.stl`.",
          "type": "string"
        },
        {
          "const": "model",
          "description": "`model://<folder>/meshes/part.stl`, which Gazebo finds through its resource path.",
          "type": "string"
        },
        {
          "const": "file",
          "description": "`file://` and the model folder's full path, which RViz reads.",
          "type": "string"
        },
        {
          "const": "both",
          "description": "`model.sdf` with `model://`, and `model_file_uris.sdf` beside it with `file://`.",
          "type": "string"
        }
      ]
    },
    "ObjectsParam": {
      "description": "What each 3MF object holds.",
      "oneOf": [
        {
          "const": "body",
          "description": "One object per body.",
          "type": "string"
        },
        {
          "const": "component",
          "description": "One object for each placed component with two or more bodies, with those bodies as its\nparts, so a slicer loads them as one object with parts; other bodies stay objects of their own.",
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
    },
    "SketchCurvesParam": {
      "anyOf": [
        {
          "type": "boolean"
        },
        {
          "type": "string"
        },
        {
          "items": {
            "anyOf": [
              {
                "type": "string"
              },
              {
                "minimum": 0,
                "type": "integer"
              }
            ]
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "True for the sketches the view shows, the name of one sketch, or a list of names and ids. In the list a number is an id; a string is an exact name, then an id."
    },
    "SolidsParam": {
      "description": "What `solids` splits an STL export into.",
      "oneOf": [
        {
          "const": "body",
          "description": "One solid for the file, as always.",
          "type": "string"
        },
        {
          "const": "face",
          "description": "One named solid for each B-rep face (ASCII STL only).",
          "type": "string"
        }
      ]
    },
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    },
    "UsdCouplings": {
      "description": "How an OpenUSD physics export writes motion links ([`ExportParams::couplings`]).",
      "enum": [
        "mimic",
        "joints"
      ],
      "type": "string"
    },
    "UsdLinkNames": {
      "description": "How an OpenUSD export names placements ([`ExportParams::link_names`]).",
      "enum": [
        "occurrence",
        "component"
      ],
      "type": "string"
    },
    "UsdPurpose": {
      "description": "What an OpenUSD file is for: the defaults of what it holds.",
      "oneOf": [
        {
          "const": "interchange",
          "description": "For another CAD program: each body's exact shape beside its mesh (the default).",
          "type": "string"
        },
        {
          "const": "distribution",
          "description": "For a viewer (an iPhone's AR Quick Look among them), a game engine or a store: meshes only,\nwith the pictures shown on the model, and Y up (Z up when `physics` is written).",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Export bodies, or the whole design, to a file. `format` names the format; without it the\npath's extension does. STL, OBJ and 3MF take `quality` or `chord` (and 3MF `objects`); URDF takes\n`mesh_prefix`, `effort`, `velocity`, `mimic`, `place_meshes`, `images`, `quality` and `chord` and, as MJCF does, exports the whole\nassembly; SDF takes `name`, `static`, `gravity`, `mesh_uris`, `model_uris`, `simple_collisions`, `quality` and `chord` and writes a model folder;\nURDF, MJCF and SDF also take `expand_linked` (the linked designs' own links and joints) and\n`pose` (`current` or `reference`), and SDF `kinematics` (every link and joint instead of one\nlink); with any of them the reply carries `report`; design JSON the complete document.",
  "properties": {
    "base_frame": {
      "default": null,
      "description": "OpenUSD physics only: a named joint origin (`joint.origin`) on a part placed in the design\nitself: that part's link is written about the origin's point (an IMU's, so the base's\nvelocity is the one it measures), its axes kept; its meshes, mass and joint frames follow,\nso nothing moves in the world. Default: the part's own frame.",
      "type": [
        "string",
        "null"
      ]
    },
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies to export, by name. Default: every body. Design JSON, URDF and MJCF export the\ncomplete design, so they refuse a list."
    },
    "chord": {
      "default": null,
      "description": "Instead of `quality`, for the same formats: one chord tolerance for every body, in mm,\nfrom 0.001 to 1000. Refused with `quality`. Default: none, `quality` decides.",
      "maximum": 1000.0,
      "minimum": 0.001,
      "type": [
        "number",
        "null"
      ]
    },
    "couplings": {
      "anyOf": [
        {
          "$ref": "#/$defs/UsdCouplings"
        },
        {
          "type": "null"
        }
      ],
      "description": "OpenUSD physics only: how motion links are written. `joints`: PhysX gear and\nrack-and-pinion joints beside the articulation, which Newton does not read; `mimic`: a mimic\nconstraint on the follower joint (`PhysxMimicJointAPI`), inside the articulation, read by\nNewton and PhysX (a link whose driver has no limits, or whose joints are in different\narticulations, stays a joint, with a warning). Default: joints."
    },
    "curved_faces": {
      "anyOf": [
        {
          "$ref": "#/$defs/CurvedFacesParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "STL, 3MF and OBJ only: how the curved faces are meshed, shaped (refined to the chord,\nthen shaped to a smallest angle of 25 degrees) or chord (refined to the chord alone; far\nfewer triangles on narrow or long faces); refused for the other formats. Default: shaped."
    },
    "effort": {
      "default": null,
      "description": "URDF only: each joint's effort limit, a positive number. Default: 1000.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "exact_brep": {
      "default": null,
      "description": "OpenUSD only: write each body's exact shape (B-rep) beside its mesh. Default: from\n`purpose` (true for interchange, false for distribution).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "expand_linked": {
      "default": null,
      "description": "URDF, MJCF and SDF only: read the designs linked components name and put their links,\njoints, motion links, joint dynamics and physical overrides into the robot, in place of one\nwelded block each (SDF: implies `kinematics`). Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "face_ids": {
      "default": null,
      "description": "GLB only: true gives every vertex the number of the B-rep face it is on, as the vertex\nattribute `_FACE_ID` (0-based, in the body's own face order, as 3mf-tagged has it); refused\nfor the other formats. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "flat_faces": {
      "anyOf": [
        {
          "$ref": "#/$defs/FlatFacesParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "STL, 3MF and OBJ only: how the faces on a plane are meshed, shaped (as every curved\nface) or compact (from the face's boundary alone; a box is 12 triangles); refused for the\nother formats. Default: shaped."
    },
    "floating_base": {
      "default": null,
      "description": "OpenUSD physics only: leave each grounded placement free rather than fixed to the world, so\na robot floats; its articulation stays rooted there. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "follower_margin": {
      "default": null,
      "description": "OpenUSD physics only: how far past its leader's range a follower without limits of its own\nmay move (degrees for a revolute follower, mm for a slider), so that the leader's limit\nstops the pair first. Default: 0.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "format": {
      "default": null,
      "description": "The format: stl, stla, obj, osd, step, 3mf, 3mf-tagged, glb, usd, 3dm, urdf, mjcf, sdf, scad\n(the design's steps as OpenSCAD code, docs/openscad.md) or json, or a file name whose extension names it (a `.xml` path alone is not MJCF), or an installed\nexporter plugin as `plugin_id.entry` (`plugin.list`'s `exporters`). Default: from the path's\nextension; an extension SolidCraft does not write goes to the exporter plugin that claims it.",
      "type": [
        "string",
        "null"
      ]
    },
    "gravity": {
      "default": null,
      "description": "SDF only: false writes `<gravity>false</gravity>` on every link. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "hierarchy": {
      "default": null,
      "description": "GLB only: true writes each component occurrence as a node named after it, holding its\npart's bodies in the part's frame, so a viewer can move each part on its own; false writes\nevery body directly under the root in world coordinates, named as the model names it (as\nSolidCraft 0.40 did). Default: true. Not read for the other formats.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "images": {
      "default": null,
      "description": "URDF and OpenUSD only: also write each picture shown on the model as a textured visual\n(OpenUSD: in a `.usdz` package). Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "instance_suffix": {
      "default": null,
      "description": "STEP assembly only: true, the default, keeps the `:1`, `:2`, ... occurrence index suffix on\nexported occurrence names; false strips the trailing `:n` suffix to preserve clean base\nnames (#31153). Not read for the other formats.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "kinematics": {
      "default": null,
      "description": "SDF only: write every link and joint of the assembly, not the one link the bodies make.\nDefault: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "lay_on_print_faces": {
      "default": null,
      "description": "STL and 3MF only: true writes each body with a print face laid on it, as\n`file.export_stl` has it; refused for the other formats. Default: false. Not read for URDF.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "link_names": {
      "anyOf": [
        {
          "$ref": "#/$defs/UsdLinkNames"
        },
        {
          "type": "null"
        }
      ],
      "description": "OpenUSD only: `occurrence` names each placement as the design does (`Arm_1`); `component`\nnames a component placed once after the component (`Arm`). Default: occurrence."
    },
    "mesh_prefix": {
      "default": null,
      "description": "URDF only: put before each mesh file name, such as `package://robot/meshes/`. Default: none.",
      "type": [
        "string",
        "null"
      ]
    },
    "mesh_uris": {
      "anyOf": [
        {
          "$ref": "#/$defs/MeshUrisParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "SDF only: how `model.sdf` names its meshes and images, `relative`, `model` (`model://`),\n`file` (`file://` and the model folder's full path) or `both` (`model.sdf` with `model://`\nand `model_file_uris.sdf` with `file://`). Default: relative."
    },
    "mimic": {
      "default": null,
      "description": "URDF only: write motion links as `<mimic>`. Default: false, each joint free.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "model_threads": {
      "anyOf": [
        {
          "type": "null"
        },
        {
          "enum": [
            "none",
            "all"
          ]
        },
        {
          "items": {
            "minLength": 1,
            "type": "string"
          },
          "type": "array"
        }
      ],
      "description": "The cosmetic threads to write as modelled threads in the file only (#24613): `none`, `all`,\nor a list of thread and hole feature names. The design keeps them cosmetic; a thread that\ncannot be modelled stays cosmetic in the file, with a warning. Refused for design JSON,\nwhich writes the design as it is. Default: none."
    },
    "model_uris": {
      "default": null,
      "description": "SDF only, older: true is `mesh_uris: model`, false `relative`; refused when it says\notherwise than a given `mesh_uris`. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "SDF and OpenUSD only: the model's name (OpenUSD: the root prim's). Default: the folder's\nname (SDF); the design's name (OpenUSD).",
      "type": [
        "string",
        "null"
      ]
    },
    "objects": {
      "anyOf": [
        {
          "$ref": "#/$defs/ObjectsParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "What each object in a 3MF file holds. Default: body; `component` is refused for the other\nformats. Not read for URDF."
    },
    "options": {
      "additionalProperties": true,
      "default": null,
      "description": "An exporter plugin's options, as its slot declares them. Refused for SolidCraft's own\nformats. Default: the slot's defaults.",
      "type": [
        "object",
        "null"
      ]
    },
    "overwrite": {
      "default": null,
      "description": "Multi-file plugin folder output only: allow replacement of existing files (default false).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "path": {
      "default": null,
      "description": "The file to write. A multi-file plugin writes a zip for a .zip ending, otherwise a folder.",
      "type": [
        "string",
        "null"
      ]
    },
    "physics": {
      "default": null,
      "description": "OpenUSD only: also write the joints, the grounded placements and each component's mass as\nOpenUSD physics, for a simulator. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "physics_scene": {
      "default": null,
      "description": "OpenUSD physics only: write a `PhysicsScene` (gravity) into the file. An asset loaded into\na simulator's own scene leaves it out (false). Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "place_meshes": {
      "default": null,
      "description": "URDF only: write the meshes where `mesh_prefix` points, making the folder. Default: false,\nnext to the `.urdf` whatever the prefix says.",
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
      "description": "URDF, MJCF and SDF only: the joint values the file is written at, `current` or `reference`\n(every joint at its zero, moved into its limits). Default: current."
    },
    "purpose": {
      "anyOf": [
        {
          "$ref": "#/$defs/UsdPurpose"
        },
        {
          "type": "null"
        }
      ],
      "description": "OpenUSD only: what the file is for. `interchange` (for another CAD program: each body's\nexact shape beside its mesh, Z up) or `distribution` (for a viewer, such as AR Quick Look on\nan iPhone, or a game engine: meshes only, with the pictures shown on the model, a grey\nmaterial on each body with no colour, Y up unless `physics` is written). `exact_brep` and\n`images` override what it holds. Default: interchange."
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
      "description": "How closely the mesh follows curved faces (STL, OBJ, 3MF, GLB, OpenUSD, Rhino, URDF and\nSDF). Default: standard."
    },
    "read_back": {
      "default": null,
      "description": "OpenUSD physics only: read the written file again and say of each joint setting in\n`joint_settings` whether the file holds it: the same, another number, or none. It reads the\nfile with SolidCraft's own reader and runs no simulator. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "render_setup": {
      "default": null,
      "description": "OpenUSD only: the saved render setup whose image textures a `.usdz` package holds.\nDefault: none, each body written with its look.",
      "type": [
        "string",
        "null"
      ]
    },
    "self_collision": {
      "default": null,
      "description": "OpenUSD physics only: whether an articulation's links collide with each other\n(`physxArticulation:enabledSelfCollisions`). Default: not written, the simulator decides.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "simple_collisions": {
      "default": null,
      "description": "SDF with `kinematics` only: each closed body whose collision shape is Automatic collides as\nthe box, cylinder or sphere that fits it best. Default: false, as its mesh.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sketch_curves": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchCurvesParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "STEP and IGES (SolidCraft's own writers) only: the curves of sketches to write beside the\nbodies, as `file.export_step` has it: true for every sketch the view shows, or the sketches\nby name or id. In IGES each sketch is one named group, where the design shows it. Default:\nfalse, no curves; refused for the other formats."
    },
    "sketch_curves_only": {
      "default": null,
      "description": "With `sketch_curves`: true writes the curves alone, without a body. Refused with a non-empty\n`bodies` and with `visible_only`. Default: false, the bodies too.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "solids": {
      "anyOf": [
        {
          "$ref": "#/$defs/SolidsParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "ASCII STL (`stla`) only: `face` writes one named solid for each B-rep face, as\n`file.export_stl` has it; refused for the other formats. Default: body."
    },
    "stamp": {
      "default": null,
      "description": "STEP (SolidCraft's own writer) only: add the design's provenance stamp to the header's\nFILE_DESCRIPTION, for `file.verify_export`. Default: false, the header as before; refused\nfor the other formats.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "static": {
      "default": null,
      "description": "SDF only: true for scenery Gazebo never moves, false gives the link its mass. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "tendons": {
      "anyOf": [
        {
          "type": "null"
        },
        {
          "type": "boolean"
        },
        {
          "items": {
            "minLength": 1,
            "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
            "type": "string"
          },
          "minItems": 1,
          "type": "array"
        }
      ],
      "default": null,
      "description": "MJCF only: the cable routes written as spatial tendons through a site at each anchor: true\nfor every route, or a list of route names. Default: none."
    },
    "velocity": {
      "default": null,
      "description": "URDF only: each joint's velocity limit, a positive number. Default: 10.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "visible_only": {
      "default": null,
      "description": "True writes only the bodies the view shows, leaving hidden bodies out. When a body is\nhidden, STEP by SolidCraft's own writer keeps the components of the bodies shown, and the\nother formats write those bodies as they write a list of `bodies`. Refused with a\nnon-empty `bodies`, when no body is visible, for an exporter plugin, and for design JSON,\nURDF, MJCF and SDF. Default: false, every body.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "writer": {
      "anyOf": [
        {
          "$ref": "#/$defs/ExportWriter"
        },
        {
          "type": "null"
        }
      ],
      "description": "STEP and IGES only: which program writes the file. Default: solidcraft, SolidCraft's own\nwriters; cadmpeg writes it from the design through cadmpeg's neutral model (STEP AP242 with\nthe components, IGES 5.3 with each body where the design shows it), with warnings for what\nit leaves out. Refused for the other formats."
    }
  },
  "required": [
    "path"
  ],
  "title": "ExportParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.export\` returns: what the export command of the format returns.

- ` anyOf 1 ` — [` ExportResult `](#output-json-schema-type-exportresult): STL, OBJ, STEP, 3MF, GLB or design JSON.
- ` anyOf 2 ` — [` UrdfExportResult `](#output-json-schema-type-urdfexportresult): URDF.
- ` anyOf 3 ` — [` ExportedFile `](#output-json-schema-type-exportedfile): A format an exporter plugin writes.
- ` anyOf 4 ` — [` MjcfExportResult `](#output-json-schema-type-mjcfexportresult): MJCF.
- ` anyOf 5 ` — [` SdfExportResult `](#output-json-schema-type-sdfexportresult): A Gazebo model folder (SDF).

### Referenced types

#### Output JSON Schema type AttributeReport

` object `

An OpenUSD attribute that holds a setting.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` found ` | ` number \| null ` | No | With \`read\_back\`: the value found, in the setting's \`unit\`. | format: ` "double" ` |
| ` read_back ` | [` ReadState `](#output-json-schema-type-readstate) \| ` null ` | No | With \`read\_back\`: whether the file read again holds the value. |  |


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


#### Output JSON Schema type ExportResult

` object `

What \`file.export\_step\`, \`file.export\_stl\`, \`file.export\_3mf\` and \`file.export\_obj\` return.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | Its size in bytes. | minimum: ` 0 `; format: ` "uint" ` |
| ` format ` | ` string ` | Yes | The format written: Step, StlBinary, ThreeMf or Obj (and for \`file.export\` and \`file.save\_mesh\` also StlAscii or ThreeMfTagged, and for \`file.export\` also Design, Glb, Usd and Rhino). |  |
| ` path ` | ` string ` | Yes | The file written. |  |
| ` ap242_edition ` | [` StepEditionParam `](#output-json-schema-type-stepeditionparam) \| ` null ` | No | STEP with \`ap242\_edition\`: the edition the file declares. |  |
| ` files ` | ` array ` of (` string `) | No | OBJ only: every file written, the material library first and the mesh file last. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` joint_settings ` | [` JointSettingsReport `](#output-json-schema-type-jointsettingsreport) \| ` null ` | No | \`file.export\` of OpenUSD with \`physics: true\`, when it writes the physics: the saved settings of the joints and where the file holds each. |  |
| ` modelled_threads ` | ` integer \| null ` | No | \`file.export\` with \`model\_threads\`: how many thread features were modelled in the copy the file is written from, those on bodies \`bodies\` leaves out included (a thread does not always record its body). | minimum: ` 0 `; format: ` "uint" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` pmi ` | [` PmiWritten `](#output-json-schema-type-pmiwritten) \| ` null ` | No | STEP with \`pmi: true\`: the semantic PMI written and what was not. |  |
| ` print_faces ` | ` array ` of (` string `) | No | With \`lay\_on\_print\_faces\` only: the bodies that were written laid on their print face. |  |
| ` skipped ` | ` array ` of (` string `) | No | Bodies that could not be meshed and were skipped in the export (#18780). |  |
| ` stamp ` | [` StampReport `](#output-json-schema-type-stampreport) \| ` null ` | No | STEP with \`stamp: true\`: the provenance stamp its header carries. |  |
| ` warnings ` | ` array ` of (` string `) | No | STL, OBJ and 3MF: a warning for each face the mesh path left short of its smallest angle or chord tolerance (and each edge whose sampling stopped off it), led by its body's name. With \`lay\_on\_print\_faces\`, also one for each body that has a print face but was written as it lies. |  |


#### Output JSON Schema type ExportedFile

` object `

What an exporter plugin wrote: \`file.export\` with a format an exporter plugin writes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | The returned buffer size in bytes (the zip size for multiple files). | minimum: ` 0 `; format: ` "uint" ` |
| ` files ` | ` array ` of (` string `) | Yes | Every file written: the zip target itself, or the paths inside the destination folder. |  |
| ` format ` | ` string ` | Yes | The exporter that wrote it, as \`plugin\_id.entry\`. |  |
| ` path ` | ` string ` | Yes | The file or destination folder written. |  |
| ` plugin ` | ` string ` | Yes | That exporter plugin's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` modelled_threads ` | ` integer \| null ` | No | \`file.export\` with \`model\_threads\`: how many thread features were modelled in the copy the exporter wrote from (#24613). | minimum: ` 0 `; format: ` "uint" ` |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` warnings ` | ` array ` of (` string `) | No | The slot asks for the design's plugin data, which no export passes yet: a note saying so. |  |


#### Output JSON Schema type FileState

` "written" ` \| ` "read_back" `

How far an exported file was checked.

- ` oneOf 1 ` — ` "written" `: Written, not read again.
- ` oneOf 2 ` — ` "read_back" `: Written and read again (\`read\_back: true\`): each attribute says what was found.

#### Output JSON Schema type JointReadBack

` object `

A joint found in a file read again.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sides ` | [` SidesRead `](#output-json-schema-type-sidesread) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` parts ` | ` array ` of (` string `) | No | The parts it joins (\`physics:body0\`, then \`physics:body1\`; empty for the world). |  |
| ` positive ` | [` PositiveMotion `](#output-json-schema-type-positivemotion) \| ` null ` | No | What a growing value moves in the file, where the design says the same of its one value. |  |
| ` prim ` | ` string \| null ` | No | Its prim; none when the file does not hold the joint. |  |


#### Output JSON Schema type JointReport

` object `

A read-only breakdown of one joint.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` child ` | [` SideReport `](#output-json-schema-type-sidereport) | Yes | Side B: a positive value moves it against the parent. |  |
| ` joint ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` parent ` | [` SideReport `](#output-json-schema-type-sidereport) | Yes | Side A. |  |
| ` state ` | [` JointState `](#output-json-schema-type-jointstate) | Yes |  |  |
| ` type ` | ` string ` | Yes | revolute, slider, cylindrical, … |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` read_back ` | [` JointReadBack `](#output-json-schema-type-jointreadback) \| ` null ` | No | With \`read\_back\`: the joint as the file holds it. |  |
| ` reason ` | ` string \| null ` | No | Why it is left out. |  |
| ` values ` | ` array ` of ([` ValueReport `](#output-json-schema-type-valuereport)) | No | Its values, one for each degree of freedom; none for a rigid joint. |  |


#### Output JSON Schema type JointSettingsReport

` object `

Every joint of the assembly with its saved settings, value by value. Read-only: it changes neither the run nor the file.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` collision ` | [` SettingRole `](#output-json-schema-type-settingrole) | Yes | What the bodies' collision shapes (\`body.collision\`) do. |  |
| ` joints ` | ` array ` of ([` JointReport `](#output-json-schema-type-jointreport)) | Yes |  |  |
| ` of ` | [` SettingsOf `](#output-json-schema-type-settingsof) | Yes |  |  |
| ` file ` | [` FileState `](#output-json-schema-type-filestate) \| ` null ` | No | An export: whether the file was read again. \`written\` says only that the file holds the values, not what a simulator does with them. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointState

` string `

Whether a joint is part of the run or the file. enum: ` ["simulated", "written", "left_out"] `


#### Output JSON Schema type MjcfExportResult

` object `

What \`file.export\_mjcf\` returns.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes | How many bodies (not counting the world), joints and equality constraints the model has. | minimum: ` 0 `; format: ` "uint" ` |
| ` equalities ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` files ` | ` array ` of (` string `) | Yes | Every file written, the meshes first and the \`.xml\` last. |  |
| ` format ` | ` string ` | Yes | Always Mjcf. |  |
| ` joints ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` path ` | ` string ` | Yes | The \`.xml\` file written. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What the export could not carry over as it is in the design. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` modelled_threads ` | ` integer \| null ` | No | \`file.export\` with \`model\_threads\`: how many thread features were modelled in the copy the files are written from (the same count as the other formats' replies). | minimum: ` 0 `; format: ` "uint" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` report ` | [` RobotExportReport `](#output-json-schema-type-robotexportreport) \| ` null ` | No | The joints that came out of expanded linked designs, the joints left out with their reasons (a loop MJCF holds as a constraint is not one), and the components held as one welded block. Only when the call gave \`expand\_linked\` or \`pose\`. |  |


#### Output JSON Schema type MotionSense

` "turns_right_handed" ` \| ` "slides_along" `

How a joint value moves.

- ` oneOf 1 ` — ` "turns_right_handed" `: Turns right-handed about the axis.
- ` oneOf 2 ` — ` "slides_along" `: Slides along the axis.

#### Output JSON Schema type MovingSide

` "child" ` \| ` "parent" ` \| ` "child_against_parent" `

The side of a joint that moves as its value grows.

- ` oneOf 1 ` — ` "child" `: The child: the parent is fixed.
- ` oneOf 2 ` — ` "parent" `: The parent: the child is fixed.
- ` oneOf 3 ` — ` "child_against_parent" `: The child against the parent: neither is fixed.

#### Output JSON Schema type PmiWritten

` object `

What \`file.export\_step\` with \`pmi: true\` wrote as semantic PMI.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` datums ` | ` integer ` | Yes | Datums written, each with its datum feature. | minimum: ` 0 `; format: ` "uint" ` |
| ` dimensions ` | ` integer ` | Yes | Dimensions written, with their ± tolerances. | minimum: ` 0 `; format: ` "uint" ` |
| ` tolerances ` | ` integer ` | Yes | Geometric tolerances written. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` not_written ` | ` array ` of (` string `) | No | Each datum, frame or dimension not written, with why, and one line with how many notes were left out (notes are not written to STEP). |  |


#### Output JSON Schema type PositiveMotion

` object `

What moves in the world as a joint value grows. Two joints that differ only in which side is the parent have opposite axes and opposite values for one motion.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` array ` of (` number `) | Yes | The axis, a world unit vector. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` moves ` | [` MovingSide `](#output-json-schema-type-movingside) | Yes |  |  |
| ` origin ` | ` array ` of (` number `) | Yes | The joint's origin on its parent, world mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` sense ` | [` MotionSense `](#output-json-schema-type-motionsense) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ReadState

` "same" ` \| ` "different" ` \| ` "missing" `

What reading a file again found of a value.

- ` oneOf 1 ` — ` "same" `: The same number, to the file's single precision.
- ` oneOf 2 ` — ` "different" `: Another number.
- ` oneOf 3 ` — ` "missing" `: None.

#### Output JSON Schema type RobotExportReport

` object `

What a robot export (URDF, MJCF, SDF with its kinematics) did with the design's joints and linked designs.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` expanded ` | ` array ` of ([` ExpandedJointReport `](#output-json-schema-type-expandedjointreport)) | Yes | The joints that came out of expanded linked designs (\`expand\_linked\`). |  |
| ` skipped ` | ` array ` of ([` SkippedJointReport `](#output-json-schema-type-skippedjointreport)) | Yes | The joints the file does not hold as joints, and why: one that closes a loop (MJCF holds those it can as equality constraints), a relation with no joint of its own, a suppressed one, one whose origins do not resolve. |  |
| ` welded ` | ` array ` of ([` WeldedComponentReport `](#output-json-schema-type-weldedcomponentreport)) | Yes | The components held as one welded block: a linked design that was not expanded (with the reason), and a placement fixed where it is because no joint reaches it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SdfExportResult

` object `

What \`file.export\_sdf\` returns.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes | How many bodies and decals the model draws. | minimum: ` 0 `; format: ` "uint" ` |
| ` decals ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` files ` | ` array ` of (` string `) | Yes | Every file written, the meshes and images first, \`model.config\` and \`model.sdf\` last. |  |
| ` format ` | ` string ` | Yes | Always Sdf. |  |
| ` name ` | ` string ` | Yes | The model's name. |  |
| ` path ` | ` string ` | Yes | The model folder written. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What the export could not carry over as it is in the design. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` joints ` | ` integer \| null ` | No | With \`kinematics\` or \`expand\_linked\`: how many joints the model has. | minimum: ` 0 `; format: ` "uint" ` |
| ` links ` | ` integer \| null ` | No | With \`kinematics\` or \`expand\_linked\`: how many links the model has (\`bodies\` counts those with a mesh). | minimum: ` 0 `; format: ` "uint" ` |
| ` modelled_threads ` | ` integer \| null ` | No | \`file.export\` with \`model\_threads\`: how many thread features were modelled in the copy the files are written from (the same count as the other formats' replies). | minimum: ` 0 `; format: ` "uint" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` report ` | [` RobotExportReport `](#output-json-schema-type-robotexportreport) \| ` null ` | No | With \`kinematics\` or \`expand\_linked\`: the joints that came out of expanded linked designs, the joints left out with their reasons, and the components held as one welded block. |  |


#### Output JSON Schema type SettingName

` string `

A saved number of a joint value. enum: ` ["damping", "friction", "armature", "effort_limit", "speed_limit", "drive_stiffness", "drive_damping", "drive_target", "lower_limit", "upper_limit"] `


#### Output JSON Schema type SettingReport

` object `

One setting of a joint value.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` role ` | [` SettingRole `](#output-json-schema-type-settingrole) | Yes |  |  |
| ` setting ` | [` SettingName `](#output-json-schema-type-settingname) | Yes |  |  |
| ` source ` | [` SettingSource `](#output-json-schema-type-settingsource) | Yes |  |  |
| ` unit ` | ` string ` | Yes | Of \`saved\`, \`effective\` and the values read back. |  |
| ` attributes ` | ` array ` of ([` AttributeReport `](#output-json-schema-type-attributereport)) | No | The OpenUSD attributes that hold it. OpenUSD states angles in degrees, so the numbers in the file differ from \`effective\`. |  |
| ` effective ` | ` number \| null ` | No | The number that acted in the run or that the file holds; none when the setting did nothing there. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No |  |  |
| ` saved ` | ` number \| null ` | No | The number the design saves; none when it was worked out. | format: ` "double" ` |


#### Output JSON Schema type SettingRole

` "applied" ` \| ` "warning_only" ` \| ` "export_only" ` \| ` "written" ` \| ` "not_used" ` \| ` "left_out" ` \| ` "unsupported" `

What became of a setting.

- ` oneOf 1 ` — ` "applied" `: The run used it: \`effective\` acted on the motion.
- ` oneOf 2 ` — ` "warning_only" `: The run did not use it, and only warns about it.
- ` oneOf 3 ` — ` "export_only" `: The run did not use it; an OpenUSD physics export of the joint writes it.
- ` oneOf 4 ` — ` "written" `: The file holds it. This does not say that a simulator uses it.
- ` oneOf 5 ` — ` "not_used" `: Neither the run nor an OpenUSD physics export takes it.
- ` oneOf 6 ` — ` "left_out" `: The file does not hold it.
- ` oneOf 7 ` — ` "unsupported" `: The saved number is out of the range a joint can hold, so it is ignored.

#### Output JSON Schema type SettingSource

` "joint_dynamics" ` \| ` "joint_limits" ` \| ` "motion_link" `

Where the effective value comes from.

- ` oneOf 1 ` — ` "joint_dynamics" `: Saved with \`joint.dynamics\`.
- ` oneOf 2 ` — ` "joint_limits" `: Saved with \`joint.limits\`.
- ` oneOf 3 ` — ` "motion_link" `: The range of the joint that drives it, through a motion link: the joint saves none.

#### Output JSON Schema type SettingsOf

` "run" ` \| ` "openusd_export" `

What the settings were worked out for.

- ` oneOf 1 ` — ` "run" `: A \`motion.simulate\` run.
- ` oneOf 2 ` — ` "openusd_export" `: An OpenUSD file with physics.

#### Output JSON Schema type SideReport

` object `

One side of a joint.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` collision_shapes ` | ` object ` | Yes | How many bodies of its component have each collision shape (auto, mesh, box, …). |  |
| ` fixed ` | ` boolean ` | Yes | Whether it stays put: grounded, or tied to something that is. |  |
| ` merged_count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` occurrence ` | ` integer ` | Yes | 0 for the design itself. | minimum: ` 0 `; format: ` "uint64" ` |
| ` path ` | ` string ` | Yes | The occurrence names from the top of the assembly down (\`/\` between); empty for the design itself. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` merged_with ` | ` array ` of (` string `) | No | Other occurrences that are one body with it (at most 16; \`merged\_count\` counts them all). An export writes each placement as a body of its own. |  |


#### Output JSON Schema type SidesRead

` string ` \| ` "same" ` \| ` "swapped" ` \| ` "different" `

How the two sides of a joint read from a file compare with the design's.

- ` oneOf 1 ` — ` string `: enum: ` ["missing"] `
- ` oneOf 2 ` — ` "same" `: The same parent and child, their frames in the same places.
- ` oneOf 3 ` — ` "swapped" `: Parent and child changed places: the values count the other way.
- ` oneOf 4 ` — ` "different" `: Other parts, or frames in other places.

#### Output JSON Schema type SkippedJointReport

` object `

A joint a robot file leaves out or holds fixed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` string ` | Yes | The joint's name in its design. |  |
| ` occurrence_path ` | ` string ` | Yes | The placement path of the linked design it is in; empty for the design itself. |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StampReport

` object `

What a provenance stamp says, as an export carries it. Digests are SHA-256 in lowercase hex.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` design ` | ` string ` | Yes | The design's name. |  |
| ` design_hash ` | ` string ` | Yes | The design's content fingerprint: SHA-256 of its document and every authoritative part, the content a signature binds (caches, previews and signatures left out). |  |
| ` version ` | ` string ` | Yes | The SolidCraft version that wrote the export. |  |
| ` drawing ` | ` string \| null ` | No | The drawing the export shows (drawing exports only). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` line ` | ` string \| null ` | No | The line drawn on the sheet (drawing exports only). It names the signer by name and the last 8 hex digits of its key's fingerprint, never the user id's email address. |  |
| ` provenance_head ` | ` string \| null ` | No | The SHA-256 of the newest record of the design's provenance chain, when it had one. |  |
| ` revision ` | ` string \| null ` | No | The drawing's newest revision when it was exported. |  |
| ` signer ` | ` string \| null ` | No | Who signed exactly the content exported: an OpenPGP user id, or a key's short id. |  |
| ` signer_fingerprint ` | ` string \| null ` | No | That signer's key fingerprint. |  |


#### Output JSON Schema type StepEditionParam

` integer `

1 (ISO 10303-242:2014, the default), 2 (2020), 3 (2022) or 4 (2025); enum: ` [1, 2, 3, 4] `


#### Output JSON Schema type UrdfExportResult

` object `

What \`file.export\_urdf\` returns.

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


#### Output JSON Schema type ValueInput

` "imposed_motion" ` \| ` "motor" ` \| ` "joint_spring" ` \| ` "motion_link" ` \| ` "position_drive" `

What acts on a joint value beside gravity and contact with its limits.

- ` oneOf 1 ` — ` "imposed_motion" `: A drive of the run: the value follows a profile whatever effort that takes.
- ` oneOf 2 ` — ` "motor" `: A motor of the run: a given effort, and the motion that follows from it.
- ` oneOf 3 ` — ` "joint_spring" `: A joint spring of the run.
- ` oneOf 4 ` — ` "motion_link" `: A motion link that this value follows.
- ` oneOf 5 ` — ` "position_drive" `: The saved position drive, written in the file.

#### Output JSON Schema type ValueReport

` object `

One value (degree of freedom) of a joint.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes | angle, distance, … |  |
| ` unit ` | ` string ` | Yes | deg or mm. |  |
| ` value ` | ` number ` | Yes | Where it stands (deg or mm). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` inputs ` | ` array ` of ([` ValueInput `](#output-json-schema-type-valueinput)) | No | What drives it. |  |
| ` not_saved ` | ` array ` of ([` SettingName `](#output-json-schema-type-settingname)) | No | The settings it saves nothing for. |  |
| ` positive ` | [` PositiveMotion `](#output-json-schema-type-positivemotion) \| ` null ` | No | What a growing value moves; none where neither side can move or the value has no axis of its own (a ball joint's). |  |
| ` settings ` | ` array ` of ([` SettingReport `](#output-json-schema-type-settingreport)) | No | The settings it saves, and those worked out for it. |  |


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
    "AttributeReport": {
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
    },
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
    "ExportResult": {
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
    },
    "ExportedFile": {
      "description": "What an exporter plugin wrote: `file.export` with a format an exporter plugin writes.",
      "properties": {
        "bytes": {
          "description": "The returned buffer size in bytes (the zip size for multiple files).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "files": {
          "description": "Every file written: the zip target itself, or the paths inside the destination folder.",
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
          "description": "The exporter that wrote it, as `plugin_id.entry`.",
          "type": "string"
        },
        "modelled_threads": {
          "description": "`file.export` with `model_threads`: how many thread features were modelled in the copy the\nexporter wrote from (#24613).",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "param_warnings": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "path": {
          "description": "The file or destination folder written.",
          "type": "string"
        },
        "plugin": {
          "description": "That exporter plugin's name.",
          "type": "string"
        },
        "warnings": {
          "description": "The slot asks for the design's plugin data, which no export passes yet: a note saying so.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "files",
        "path",
        "bytes",
        "format",
        "plugin"
      ],
      "type": "object"
    },
    "FileState": {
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
    },
    "JointReadBack": {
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
    },
    "JointReport": {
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
    },
    "JointSettingsReport": {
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
    },
    "JointState": {
      "description": "Whether a joint is part of the run or the file.",
      "enum": [
        "simulated",
        "written",
        "left_out"
      ],
      "type": "string"
    },
    "MjcfExportResult": {
      "description": "What `file.export_mjcf` returns.",
      "properties": {
        "bodies": {
          "description": "How many bodies (not counting the world), joints and equality constraints the model has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "equalities": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "files": {
          "description": "Every file written, the meshes first and the `.xml` last.",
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
          "description": "Always Mjcf.",
          "type": "string"
        },
        "joints": {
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
          "description": "The `.xml` file written.",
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
          "description": "The joints that came out of expanded linked designs, the joints left out with their\nreasons (a loop MJCF holds as a constraint is not one), and the components held as one\nwelded block. Only when the call gave `expand_linked` or `pose`."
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
        "bodies",
        "joints",
        "equalities",
        "warnings"
      ],
      "type": "object"
    },
    "MotionSense": {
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
    },
    "MovingSide": {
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
    },
    "PmiWritten": {
      "description": "What `file.export_step` with `pmi: true` wrote as semantic PMI.",
      "properties": {
        "datums": {
          "description": "Datums written, each with its datum feature.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "dimensions": {
          "description": "Dimensions written, with their ± tolerances.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "not_written": {
          "description": "Each datum, frame or dimension not written, with why, and one line with how many notes\nwere left out (notes are not written to STEP).",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "tolerances": {
          "description": "Geometric tolerances written.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "datums",
        "tolerances",
        "dimensions"
      ],
      "type": "object"
    },
    "PositiveMotion": {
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
    },
    "ReadState": {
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
    "SdfExportResult": {
      "description": "What `file.export_sdf` returns.",
      "properties": {
        "bodies": {
          "description": "How many bodies and decals the model draws.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "decals": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "files": {
          "description": "Every file written, the meshes and images first, `model.config` and `model.sdf` last.",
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
          "description": "Always Sdf.",
          "type": "string"
        },
        "joints": {
          "description": "With `kinematics` or `expand_linked`: how many joints the model has.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "links": {
          "description": "With `kinematics` or `expand_linked`: how many links the model has (`bodies` counts those\nwith a mesh).",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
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
        "name": {
          "description": "The model's name.",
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
          "description": "The model folder written.",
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
          "description": "With `kinematics` or `expand_linked`: the joints that came out of expanded linked designs,\nthe joints left out with their reasons, and the components held as one welded block."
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
        "name",
        "files",
        "bodies",
        "decals",
        "warnings"
      ],
      "type": "object"
    },
    "SettingName": {
      "description": "A saved number of a joint value.",
      "enum": [
        "damping",
        "friction",
        "armature",
        "effort_limit",
        "speed_limit",
        "drive_stiffness",
        "drive_damping",
        "drive_target",
        "lower_limit",
        "upper_limit"
      ],
      "type": "string"
    },
    "SettingReport": {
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
    },
    "SettingRole": {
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
    },
    "SettingSource": {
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
    },
    "SettingsOf": {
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
    },
    "SideReport": {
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
    },
    "SidesRead": {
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
    "StampReport": {
      "description": "What a provenance stamp says, as an export carries it. Digests are SHA-256 in lowercase hex.",
      "properties": {
        "design": {
          "description": "The design's name.",
          "type": "string"
        },
        "design_hash": {
          "description": "The design's content fingerprint: SHA-256 of its document and every authoritative part,\nthe content a signature binds (caches, previews and signatures left out).",
          "type": "string"
        },
        "drawing": {
          "description": "The drawing the export shows (drawing exports only).",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "line": {
          "description": "The line drawn on the sheet (drawing exports only). It names the signer by name and the\nlast 8 hex digits of its key's fingerprint, never the user id's email address.",
          "type": [
            "string",
            "null"
          ]
        },
        "provenance_head": {
          "description": "The SHA-256 of the newest record of the design's provenance chain, when it had one.",
          "type": [
            "string",
            "null"
          ]
        },
        "revision": {
          "description": "The drawing's newest revision when it was exported.",
          "type": [
            "string",
            "null"
          ]
        },
        "signer": {
          "description": "Who signed exactly the content exported: an OpenPGP user id, or a key's short id.",
          "type": [
            "string",
            "null"
          ]
        },
        "signer_fingerprint": {
          "description": "That signer's key fingerprint.",
          "type": [
            "string",
            "null"
          ]
        },
        "version": {
          "description": "The SolidCraft version that wrote the export.",
          "type": "string"
        }
      },
      "required": [
        "design",
        "design_hash",
        "version"
      ],
      "type": "object"
    },
    "StepEditionParam": {
      "description": "1 (ISO 10303-242:2014, the default), 2 (2020), 3 (2022) or 4 (2025)",
      "enum": [
        1,
        2,
        3,
        4
      ],
      "type": "integer"
    },
    "UrdfExportResult": {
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
      "type": "object"
    },
    "ValueInput": {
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
    },
    "ValueReport": {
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
  "anyOf": [
    {
      "$ref": "#/$defs/ExportResult",
      "description": "STL, OBJ, STEP, 3MF, GLB or design JSON."
    },
    {
      "$ref": "#/$defs/UrdfExportResult",
      "description": "URDF."
    },
    {
      "$ref": "#/$defs/ExportedFile",
      "description": "A format an exporter plugin writes."
    },
    {
      "$ref": "#/$defs/MjcfExportResult",
      "description": "MJCF."
    },
    {
      "$ref": "#/$defs/SdfExportResult",
      "description": "A Gazebo model folder (SDF)."
    }
  ],
  "description": "What `file.export` returns: what the export command of the format returns.",
  "title": "FileExportResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path; format?: stl|stla|obj|osd|step|3mf|3mf-tagged|glb|usd|3dm|urdf|mjcf|sdf|scad|json, or plugin_id.entry for an installed exporter plugin (plugin.list exporters), which writes the whole design with options?: the slot's declared options (output files: a .zip path keeps the archive, otherwise path is a folder; overwrite?: bool, default false, permits replacing files in that folder; reply files lists written paths; default from extension; an extension SolidCraft doesn't write goes to the exporter plugin that claims it; mjcf: the whole assembly as a MuJoCo model, as file.export_mjcf, named by format (a `.xml` path alone is not MJCF); sdf: a Gazebo model folder (model.config, model.sdf, meshes/, textures/), as file.export_sdf (the path is the folder, a `.sdf` ending dropped; name?, static?, gravity?, mesh_uris?, model_uris?, simple_collisions?, quality?); docs/sdf.md; 3mf-tagged: 3MF whose triangles carry their B-rep face, at full precision, for meshing and analysis tools; docs/formats/3mf-face-tags.md; obj: the colours of the bodies go in a material library (`.mtl`) written next to the mesh file; osd: SprutCAM's drawing, a mesh of each body with its normals and the colours of its faces; glb: binary glTF in metres with Y up, each body placed and named, its colours, metallic, roughness and opacity as materials (a look that is not opaque is alpha blended), and the Glass a render setup gives a body as glTF transmission; Glass with subsurface scattering, Glass two setups give a body differently, or a body a render setup gives an image texture, is refused; face_ids?: bool, default false: true gives every vertex the number of its B-rep face as the attribute _FACE_ID, refused for the other formats; urdf: the whole assembly as a robot, with STL meshes written next to it, or where mesh_prefix points with place_meshes; docs/urdf.md; 3dm: Rhino 8, written by cadmpeg: each body where the design shows it (no components), named and in its colour, as its exact shape when every face is planar and every edge straight, else as its mesh, with warnings for what the file leaves out; fcstd is refused, as cadmpeg cannot write a new FreeCAD file yet); bodies?: [names] (JSON, URDF and MJCF export the complete design); visible_only?: bool (default false: true writes only the bodies the view shows, leaving hidden bodies out; when a body is hidden, STEP by SolidCraft's own writer keeps the components of a design, with the bodies shown, and the other formats write those bodies as they write chosen bodies; refused with bodies, when no body is visible, for exporter plugins, and for JSON, URDF, MJCF and SDF); writer?: solidcraft|cadmpeg (STEP and IGES only, refused for the other formats; default solidcraft: SolidCraft's own writers; cadmpeg: written from the design by cadmpeg, STEP AP242 with the components and colours but no solid names, IGES 5.3 with each body where the design shows it, named and coloured; warnings say what the file leaves out); urdf only: mesh_prefix? (before each mesh file name, e.g. package://robot/meshes/), place_meshes? (default false: the meshes next to the .urdf whatever mesh_prefix says; true: written where mesh_prefix points, its folder made), effort? (default 1000), velocity? (default 10), mimic? (default false; true: motion links as <mimic>), images?: bool (URDF and OpenUSD, default false, true for OpenUSD with purpose: distribution; true: each shown canvas and decal is written as a textured quad, its image next to the URDF or, for OpenUSD, in the .usdz package, a .usda or .usdc file leaving them out with a warning; an OpenUSD export of chosen bodies writes none, with a warning); quality?: standard|fine|finest (STL, OBJ, 3MF, GLB, OpenUSD, Rhino, URDF and SDF: how closely the mesh follows curved faces, a chord tolerance of 2e-4, 5e-5 or 1e-5 of each body's size; default standard); chord?: mm, 0.001 to 1000 (instead of quality, for the same formats: one chord tolerance for every body; coarser gives fewer triangles); objects?: body|component (3MF only: one object per body, the default, or one object for each placed component with two or more bodies, with those bodies as its parts, so a slicer loads them as one object with parts); lay_on_print_faces?: bool (STL and 3MF only, default false: each body with a print face (body.print_face) is written laid on it, as a slicer export lays it → print_faces: the bodies laid, warnings: each body that has a print face but was written as it lies); solids?: body|face (ASCII STL, format stla only, default body: face writes one `solid <name>` block per B-rep face, named by the face's persistent name, for CFD meshers; docs/formats/stl-face-solids.md); physics?: bool (OpenUSD only, default false: true also writes the joints, gears and racks as PhysX couplings of their joints, the grounded placements, each placement as a rigid body and each component's mass as OpenUSD physics, for a simulator, for the whole design with its components only, else none with a warning; a jointed placement moved without capturing the move is written where its joints place it, with a warning; couplings?: joints|mimic, default joints: mimic writes each motion link as a mimic constraint on the driven joint, inside the articulation; follower_margin?: degrees (mm for a slider) a driven joint without limits may move past its driver's range; floating_base?: bool, default false: grounded placements are left free; physics_scene?: bool, default true; link_names?: occurrence|component; name?: the root prim's name; read_back?: bool, default false: read the written file again and compare) → joint_settings: what motion.simulate replies of the joints' saved settings, each with role written|left_out|unsupported and the attributes that hold it, and with read_back whether the file holds each: same|different|missing; render_setup?: name (OpenUSD only, default none: the saved render setup whose image textures (base colour, roughness, metallic, and a normal map the file can show as the renderer does) a .usdz package holds on each body's mesh; a .usda or .usdc file is written without them, with a warning; and the optics it gives bodies, written as glass in every encoding: the index of refraction, and full transmission on the MaterialX OpenPBR shader); purpose?: interchange|distribution (OpenUSD only, default interchange: each body's exact shape beside its mesh, for another CAD program; distribution: meshes only, with the pictures shown on the model and a grey material on each body with no colour, for a viewer or a game engine); exact_brep?: bool (OpenUSD only, default true for interchange, false for distribution: each body's exact shape beside its mesh); a given images or exact_brep overrides the purpose's default; urdf, mjcf and sdf: expand_linked?: bool (default false: each linked component stays one welded block; true: the links, joints, motion links, joint dynamics and mass overrides of the designs linked components name are read through the folders you may use and put in the robot, every element named behind its placement path, a design that cannot be read, links back to one being expanded or is nested more than 8 levels deep staying welded with its reason in report; SDF: implies kinematics), pose?: current|reference (default current: the file's joints as the design has them now; reference: every joint at its zero moved into its limits; a URDF always has its joints at their zero, so it is the same file), stamp?: bool (STEP with SolidCraft's own writer only, default false: true adds the design's provenance stamp to the header's FILE_DESCRIPTION, for file.verify_export; the reply then holds stamp: {design, design_hash, provenance_head?, signer?, signer_fingerprint?, version}); sketch_curves?: bool or [sketches by name or id] (STEP and IGES with SolidCraft's own writers only, default false: true also writes the curves of every sketch the view shows, as file.export_step has it); sketch_curves_only?: bool (default false; true, with sketch_curves: the curves alone, without a body, so no bodies or visible_only); model_threads?: none|all|[thread or tapped hole feature names] (default none: the cosmetic threads named, or all of them, are written modelled into the file only, from a scratch copy of the design, which keeps them cosmetic; a thread that cannot be modelled stays cosmetic in the file with a warning; refused for json → modelled_threads: how many thread features were modelled in the copy, those on bodies `bodies` leaves out included: a thread does not always record its body); kinematics?: bool (sdf only, default false: true writes every link and joint of the assembly, limits and dynamics, in model.sdf instead of one link, each copy of a sub-assembly with joints of its own, each mesh once, the decals on their links, as File > Export SDF Model does; static then defaults to false; not with bodies) → report: {expanded, skipped, welded}: the joints that came out of expanded linked designs, the joints left out with their reasons, and the components held as one welded block
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.export",
  "label": "Export",
  "panel": "",
  "params": "path; format?: stl|stla|obj|osd|step|3mf|3mf-tagged|glb|usd|3dm|urdf|mjcf|sdf|scad|json, or plugin_id.entry for an installed exporter plugin (plugin.list exporters), which writes the whole design with options?: the slot's declared options (output files: a .zip path keeps the archive, otherwise path is a folder; overwrite?: bool, default false, permits replacing files in that folder; reply files lists written paths; default from extension; an extension SolidCraft doesn't write goes to the exporter plugin that claims it; mjcf: the whole assembly as a MuJoCo model, as file.export_mjcf, named by format (a `.xml` path alone is not MJCF); sdf: a Gazebo model folder (model.config, model.sdf, meshes/, textures/), as file.export_sdf (the path is the folder, a `.sdf` ending dropped; name?, static?, gravity?, mesh_uris?, model_uris?, simple_collisions?, quality?); docs/sdf.md; 3mf-tagged: 3MF whose triangles carry their B-rep face, at full precision, for meshing and analysis tools; docs/formats/3mf-face-tags.md; obj: the colours of the bodies go in a material library (`.mtl`) written next to the mesh file; osd: SprutCAM's drawing, a mesh of each body with its normals and the colours of its faces; glb: binary glTF in metres with Y up, each body placed and named, its colours, metallic, roughness and opacity as materials (a look that is not opaque is alpha blended), and the Glass a render setup gives a body as glTF transmission; Glass with subsurface scattering, Glass two setups give a body differently, or a body a render setup gives an image texture, is refused; face_ids?: bool, default false: true gives every vertex the number of its B-rep face as the attribute _FACE_ID, refused for the other formats; urdf: the whole assembly as a robot, with STL meshes written next to it, or where mesh_prefix points with place_meshes; docs/urdf.md; 3dm: Rhino 8, written by cadmpeg: each body where the design shows it (no components), named and in its colour, as its exact shape when every face is planar and every edge straight, else as its mesh, with warnings for what the file leaves out; fcstd is refused, as cadmpeg cannot write a new FreeCAD file yet); bodies?: [names] (JSON, URDF and MJCF export the complete design); visible_only?: bool (default false: true writes only the bodies the view shows, leaving hidden bodies out; when a body is hidden, STEP by SolidCraft's own writer keeps the components of a design, with the bodies shown, and the other formats write those bodies as they write chosen bodies; refused with bodies, when no body is visible, for exporter plugins, and for JSON, URDF, MJCF and SDF); writer?: solidcraft|cadmpeg (STEP and IGES only, refused for the other formats; default solidcraft: SolidCraft's own writers; cadmpeg: written from the design by cadmpeg, STEP AP242 with the components and colours but no solid names, IGES 5.3 with each body where the design shows it, named and coloured; warnings say what the file leaves out); urdf only: mesh_prefix? (before each mesh file name, e.g. package://robot/meshes/), place_meshes? (default false: the meshes next to the .urdf whatever mesh_prefix says; true: written where mesh_prefix points, its folder made), effort? (default 1000), velocity? (default 10), mimic? (default false; true: motion links as <mimic>), images?: bool (URDF and OpenUSD, default false, true for OpenUSD with purpose: distribution; true: each shown canvas and decal is written as a textured quad, its image next to the URDF or, for OpenUSD, in the .usdz package, a .usda or .usdc file leaving them out with a warning; an OpenUSD export of chosen bodies writes none, with a warning); quality?: standard|fine|finest (STL, OBJ, 3MF, GLB, OpenUSD, Rhino, URDF and SDF: how closely the mesh follows curved faces, a chord tolerance of 2e-4, 5e-5 or 1e-5 of each body's size; default standard); chord?: mm, 0.001 to 1000 (instead of quality, for the same formats: one chord tolerance for every body; coarser gives fewer triangles); objects?: body|component (3MF only: one object per body, the default, or one object for each placed component with two or more bodies, with those bodies as its parts, so a slicer loads them as one object with parts); lay_on_print_faces?: bool (STL and 3MF only, default false: each body with a print face (body.print_face) is written laid on it, as a slicer export lays it → print_faces: the bodies laid, warnings: each body that has a print face but was written as it lies); solids?: body|face (ASCII STL, format stla only, default body: face writes one `solid <name>` block per B-rep face, named by the face's persistent name, for CFD meshers; docs/formats/stl-face-solids.md); physics?: bool (OpenUSD only, default false: true also writes the joints, gears and racks as PhysX couplings of their joints, the grounded placements, each placement as a rigid body and each component's mass as OpenUSD physics, for a simulator, for the whole design with its components only, else none with a warning; a jointed placement moved without capturing the move is written where its joints place it, with a warning; couplings?: joints|mimic, default joints: mimic writes each motion link as a mimic constraint on the driven joint, inside the articulation; follower_margin?: degrees (mm for a slider) a driven joint without limits may move past its driver's range; floating_base?: bool, default false: grounded placements are left free; physics_scene?: bool, default true; link_names?: occurrence|component; name?: the root prim's name; read_back?: bool, default false: read the written file again and compare) → joint_settings: what motion.simulate replies of the joints' saved settings, each with role written|left_out|unsupported and the attributes that hold it, and with read_back whether the file holds each: same|different|missing; render_setup?: name (OpenUSD only, default none: the saved render setup whose image textures (base colour, roughness, metallic, and a normal map the file can show as the renderer does) a .usdz package holds on each body's mesh; a .usda or .usdc file is written without them, with a warning; and the optics it gives bodies, written as glass in every encoding: the index of refraction, and full transmission on the MaterialX OpenPBR shader); purpose?: interchange|distribution (OpenUSD only, default interchange: each body's exact shape beside its mesh, for another CAD program; distribution: meshes only, with the pictures shown on the model and a grey material on each body with no colour, for a viewer or a game engine); exact_brep?: bool (OpenUSD only, default true for interchange, false for distribution: each body's exact shape beside its mesh); a given images or exact_brep overrides the purpose's default; urdf, mjcf and sdf: expand_linked?: bool (default false: each linked component stays one welded block; true: the links, joints, motion links, joint dynamics and mass overrides of the designs linked components name are read through the folders you may use and put in the robot, every element named behind its placement path, a design that cannot be read, links back to one being expanded or is nested more than 8 levels deep staying welded with its reason in report; SDF: implies kinematics), pose?: current|reference (default current: the file's joints as the design has them now; reference: every joint at its zero moved into its limits; a URDF always has its joints at their zero, so it is the same file), stamp?: bool (STEP with SolidCraft's own writer only, default false: true adds the design's provenance stamp to the header's FILE_DESCRIPTION, for file.verify_export; the reply then holds stamp: {design, design_hash, provenance_head?, signer?, signer_fingerprint?, version}); sketch_curves?: bool or [sketches by name or id] (STEP and IGES with SolidCraft's own writers only, default false: true also writes the curves of every sketch the view shows, as file.export_step has it); sketch_curves_only?: bool (default false; true, with sketch_curves: the curves alone, without a body, so no bodies or visible_only); model_threads?: none|all|[thread or tapped hole feature names] (default none: the cosmetic threads named, or all of them, are written modelled into the file only, from a scratch copy of the design, which keeps them cosmetic; a thread that cannot be modelled stays cosmetic in the file with a warning; refused for json → modelled_threads: how many thread features were modelled in the copy, those on bodies `bodies` leaves out included: a thread does not always record its body); kinematics?: bool (sdf only, default false: true writes every link and joint of the assembly, limits and dynamics, in model.sdf instead of one link, each copy of a sub-assembly with joints of its own, each mesh once, the decals on their links, as File > Export SDF Model does; static then defaults to false; not with bodies) → report: {expanded, skipped, welded}: the joints that came out of expanded linked designs, the joints left out with their reasons, and the components held as one welded block",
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
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | metadata changed | input: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | input: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified, output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | metadata changed | input: modified, output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified, output: modified |
| 0.50.0 | metadata changed | input: modified, output: modified |
| 0.49.0 | metadata changed | input: modified |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | metadata changed | input: modified, output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
