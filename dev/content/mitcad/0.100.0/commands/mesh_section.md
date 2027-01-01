{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "mesh_section",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/mesh_section.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/mesh_section.json)

Mesh tools for reverse engineering \> Mesh sections into sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/mesh_section.json)

## Native command JSON Schema

A mesh body's section by a sketch's plane as the sketch's lines, arcs and circles; with count, a series of parallel sections, a new sketch each (mitcad#1871). Result: sketches, names, curves, lines, arcs, circles, missed. Its reference: model\_reference \{"command": "mesh\_section"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The mesh body (F2.b0) |  |
| ` cmd ` | ` "mesh_section" ` | Yes |  |  |
| ` count ` | ` integer ` | No | Sections in all (default 1; 10 with extent mesh) | minimum: ` 1 `; maximum: ` 200 ` |
| ` extent ` | ` string ` | No | plane (default): the first section on the plane, the rest spacing apart; mesh: count sections spread over the mesh's extent along the plane's normal, the plane need not cut the mesh | enum: ` ["plane", "mesh"] ` |
| ` plane ` | ` string \| object ` | No | Instead of sketch: a new sketch on this plane: xy, xz, yz, a construction plane "F4" or a planar face \{"face", "body"\} |  |
| ` sketch ` | ` string ` | No | Into this sketch; or plane | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` spacing ` | ` number ` | No | mm between neighboring sections along the first sketch's normal (not 0 with count above 1; not with extent mesh) |  |
| ` tolerance ` | ` number ` | No | How far a curve may lie from the section's points, mm (more than 0, at most 10; default 0.05) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "body": "F2.b0",
    "cmd": "mesh_section",
    "count": 3,
    "plane": "F4",
    "spacing": 2
  },
  {
    "body": "F2.b0",
    "cmd": "mesh_section",
    "sketch": "F5"
  },
  {
    "body": "F2.b0",
    "cmd": "mesh_section",
    "count": 10,
    "extent": "mesh",
    "plane": "xy"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A mesh body's section by a sketch's plane as the sketch's lines, arcs and circles; with count, a series of parallel sections, a new sketch each (mitcad#1871). Result: sketches, names, curves, lines, arcs, circles, missed. Its reference: model_reference {\"command\": \"mesh_section\"}.",
  "examples": [
    {
      "body": "F2.b0",
      "cmd": "mesh_section",
      "count": 3,
      "plane": "F4",
      "spacing": 2
    },
    {
      "body": "F2.b0",
      "cmd": "mesh_section",
      "sketch": "F5"
    },
    {
      "body": "F2.b0",
      "cmd": "mesh_section",
      "count": 10,
      "extent": "mesh",
      "plane": "xy"
    }
  ],
  "properties": {
    "body": {
      "description": "The mesh body (F2.b0)",
      "type": "string"
    },
    "cmd": {
      "const": "mesh_section"
    },
    "count": {
      "description": "Sections in all (default 1; 10 with extent mesh)",
      "maximum": 200,
      "minimum": 1,
      "type": "integer"
    },
    "extent": {
      "description": "plane (default): the first section on the plane, the rest spacing apart; mesh: count sections spread over the mesh's extent along the plane's normal, the plane need not cut the mesh",
      "enum": [
        "plane",
        "mesh"
      ],
      "type": "string"
    },
    "plane": {
      "description": "Instead of sketch: a new sketch on this plane: xy, xz, yz, a construction plane \"F4\" or a planar face {\"face\", \"body\"}",
      "type": [
        "string",
        "object"
      ]
    },
    "sketch": {
      "description": "Into this sketch; or plane",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "spacing": {
      "description": "mm between neighboring sections along the first sketch's normal (not 0 with count above 1; not with extent mesh)",
      "type": "number"
    },
    "tolerance": {
      "description": "How far a curve may lie from the section's points, mm (more than 0, at most 10; default 0.05)",
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "body"
  ],
  "title": "mesh_section",
  "type": "object",
  "x-mitcad-restrictions": [
    "sketch or plane, one of the two.",
    "extent mesh: plane only, no spacing.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Mesh tools for reverse engineering > Mesh sections into sketches

| Command | Fields | Result |
|---|---|---|
| `mesh_section` | `body` (a mesh body); `sketch` (into this sketch) or `plane` (a new sketch on it), one of the two; `tolerance` (mm, more than 0, at most 10; 0.05); `count` (1 to 200; 1, with `extent` `mesh` 10); `spacing` (mm, not 0 with `count` above 1; not with `extent` `mesh`); `extent` (`plane`, the default: From Plane; `mesh`: Whole Mesh, with `plane` only) | `sketches` (uids, the first first), `names`, `curves`, `lines`, `arcs`, `circles`, `missed` |

### Feature definitions > Mesh bodies in surface operations

The geometry facade refuses faces without surfaces too
(`detail::require_surfaces`: booleans, unions, fillets, chamfers, face
operations, splits, removed material and joins of near copies, for every
other caller such as the importers): `join: a mesh body (faces without
surfaces) cannot be used; the operation works on solid and surface
bodies`. A tool's contacts take a mesh body as apart, a mesh face's
`face_geometry` is `mesh` (not planar), and a sketch's section of a mesh
face is an error (`mesh_section` cuts a mesh body into sketches instead:
[Mesh sections into sketches](#mesh-sections-into-sketches)).

### Mesh tools for reverse engineering > Mesh sections into sketches

`mesh_section` (`core/model/src/document/mesh_sections.rs`) cuts a mesh
body by a sketch's plane and puts the section into the sketch as its own
lines, arcs and circles; with `count` it makes a series of parallel
sections, a sketch each:

```json
{"cmd": "mesh_section", "body": "F2.b0", "plane": "F4", "tolerance": 0.05, "count": 3, "spacing": 2}
{"cmd": "mesh_section", "body": "F2.b0", "sketch": "F5"}
```

- `sketch`: the first section goes into it (its plane, in its frame); or
  `plane` (as `sketch.create` names one: `xy`, a construction plane
  `"F4"`, `{"face": …, "body": …}`): a new sketch on it in the active
  component.

- `tolerance`: how far a curve may lie from the section's points.
  `count` sections in all; `spacing` between neighbours along the first
  sketch's normal. The further sketches lie on XY of the first one's
  component in a frame of their own moved along the normal (they do not
  follow the first one's plane); a plane of the series that misses the
  mesh makes no sketch (`missed`).

- The cut: each triangle the plane crosses gives a segment between the two
  edges it crosses; segments that share an edge join into polylines,
  closed ones counter-clockwise. A vertex lying in the plane counts as
  just above it.

- The fit: a closed polyline of 8 or more points within the tolerance of
  one circle is that circle. Otherwise it is cut into runs from its
  sharpest corner on, each as long as a straight line between its ends or
  an arc through its ends (its centre on their bisector, fitted to the
  points between) stays within the tolerance of every point; an arc is
  taken where it runs half as far again as the line and bulges at least
  half the tolerance from its chord. A closed polyline's last and first
  curves are one where they are the same line or arc.

- The curves are the sketch's own (not linked to the mesh; they stay when
  it changes, as an inserted drawing's do), neighbouring curves sharing
  their end points. One undo step for all (`Mesh Section`, `Mesh
  Sections`); a failure takes back what was made. Refused: a body that is
  no mesh body (`Mesh Section cuts mesh bodies …`; a sketch's Intersect
  cuts solids and surfaces), a mesh body after the sketch or in another
  component, a first plane that does not cut the mesh.

- Whole Mesh, `"extent": "mesh"` (the Mesh Section panel's default
  Extent): the plane gives only the direction (its normal) and
  need not cut the mesh. The mesh's extent along the normal is the lowest
  and highest distance of its triangles' corners from the plane; it is
  split into `count` equal steps and a section goes through the middle of
  each (at lowest + (k + 0.5) × height / `count`), so the ends lie half a
  step inside the mesh (a plane through an extreme would only touch a
  corner or a flat face). Every section, the first too, is a new sketch
  on XY of the active component in a frame of its own: the plane's frame
  moved along its normal. No sketch is made on the plane itself. A plane
  of the series that gives no curves counts as `missed`. Refused: a
  `sketch` (`… takes a plane, not a sketch`), a `spacing` (it follows
  from `count` and the height), a mesh flat across the plane's normal, a
  curved face's plane.

```json
{"cmd": "mesh_section", "body": "F2.b0", "plane": "xy", "extent": "mesh", "count": 10}
```

Tests: `core/model-leaves/src/mesh_tools/tests.rs` (sections of the noisy
cylinder and box: a circle, four lines and a slot's two lines and two
arcs), `core/model/src/features/mesh_tools_tests.rs` (a series of
sections; Whole Mesh from a plane below the mesh),
`core/model-api/src/mesh_tools.rs` (the command, `extent`),
`tools/cli/tests/mesh_tools.json` (Whole Mesh through the OCCT kernel).
