{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "file.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-file.export.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.export.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/UsdCouplings ` | **Not present** | `` {"description": "How an OpenUSD physics export writes motion links ([`ExportParams::couplings`]).", "enum": ["mimic", "joints"], "type": "string"} `` |
| ` /$defs/UsdLinkNames ` | **Not present** | `` {"description": "How an OpenUSD export names placements ([`ExportParams::link_names`]).", "enum": ["occurrence", "component"], "type": "string"} `` |
| ` /properties/couplings ` | See value pair 3 | See value pair 3 |
| ` /properties/floating_base ` | **Not present** | ` {"default": null, "description": "OpenUSD physics only: leave each grounded placement free rather than fixed to the world, so\na robot floats; its articulation stays rooted there. Default: false.", "type": ["boolean", "null"]} ` |
| ` /properties/follower_margin ` | See value pair 5 | See value pair 5 |
| ` /properties/link_names ` | See value pair 6 | See value pair 6 |
| ` /properties/name/description ` | ` "SDF only: the model's name. Default: the folder's name." ` | ` "SDF and OpenUSD only: the model's name (OpenUSD: the root prim's). Default: the folder's\nname (SDF); the design's name (OpenUSD)." ` |
| ` /properties/physics_scene ` | **Not present** | `` {"default": null, "description": "OpenUSD physics only: write a `PhysicsScene` (gravity) into the file. An asset loaded into\na simulator's own scene leaves it out (false). Default: true.", "type": ["boolean", "null"]} `` |
| ` /properties/self_collision ` | **Not present** | `` {"default": null, "description": "OpenUSD physics only: whether an articulation's links collide with each other\n(`physxArticulation:enabledSelfCollisions`). Default: not written, the simulator decides.", "type": ["boolean", "null"]} `` |
| ` /properties/visible_only/description ` | See value pair 10 | See value pair 10 |

#### Value pair 3: ` /properties/couplings `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/UsdCouplings"
    },
    {
      "type": "null"
    }
  ],
  "description": "OpenUSD physics only: how motion links are written. `joints`: PhysX gear and\nrack-and-pinion joints beside the articulation, which Newton does not read; `mimic`: a mimic\nconstraint on the follower joint (`PhysxMimicJointAPI`), inside the articulation, read by\nNewton and PhysX (a link whose driver has no limits, or whose joints are in different\narticulations, stays a joint, with a warning). Default: joints."
}
```

#### Value pair 5: ` /properties/follower_margin `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "default": null,
  "description": "OpenUSD physics only: how far past its leader's range a follower without limits of its own\nmay move (degrees for a revolute follower, mm for a slider), so that the leader's limit\nstops the pair first. Default: 0.",
  "format": "double",
  "type": [
    "number",
    "null"
  ]
}
```

#### Value pair 6: ` /properties/link_names `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/UsdLinkNames"
    },
    {
      "type": "null"
    }
  ],
  "description": "OpenUSD only: `occurrence` names each placement as the design does (`Arm_1`); `component`\nnames a component placed once after the component (`Arm`). Default: occurrence."
}
```

#### Value pair 10: ` /properties/visible_only/description `

**0.73.0**

```json
"True writes only the bodies the view shows, leaving hidden bodies out; when a body is\nhidden, a design with components is written flat, as with `bodies`. Refused with a\nnon-empty `bodies`, when no body is visible, for an exporter plugin, and for design JSON,\nURDF, MJCF and SDF. Default: false, every body."
```

**0.74.0**

```json
"True writes only the bodies the view shows, leaving hidden bodies out. When a body is\nhidden, STEP by SolidCraft's own writer keeps the components of the bodies shown, and the\nother formats write those bodies as they write a list of `bodies`. Refused with a\nnon-empty `bodies`, when no body is visible, for an exporter plugin, and for design JSON,\nURDF, MJCF and SDF. Default: false, every body."
```

Native metadata comparison only; runtime compatibility is not verified.
