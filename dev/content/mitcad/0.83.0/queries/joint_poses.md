{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "joint_poses",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/joint_poses.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/joint_poses.json)

Joints \> Animate Joint's frames

## Native reference text

Joints > Animate Joint's frames

| Query | Fields | Result |
|---|---|---|
| `joint_poses` | `joint` (uid or name), `motion` (one of its free motions), `values` (numbers: mm for a slide, radians for a turn), `occurrence` (optional: a flexible occurrence the joint moves inside, [Flexible subassemblies](#flexible-subassemblies-mitcad1793)) | `frames`, one per value: `placements` (the occurrences placed elsewhere in the design than the document places them: `path` of uids from the root, `transform` 4 x 4 in the design, as a preview's `placements`), `values` (per joint uid of the joint's component, its motions' values; with `occurrence`, the occurrence's joints' values there); changes nothing |

Joints > Flexible subassemblies

| Query | Fields | Result |
|---|---|---|
| `joint_poses` | also `occurrence` (mitcad#1805): a flexible occurrence the joint moves inside | Animate Joint's frames of the joint inside that occurrence, for it alone ([Animate Joint's frames](#animate-joints-frames-mitcad1701)) |

### Joints > Animate Joint's frames

```json
{"query": "joint_poses", "joint": "Joint1", "motion": "rz", "values": [0.1745, 0.3491, 0.5236]}
```

### Joints > Flexible subassemblies

- **Animate Joint inside it** (mitcad#1805). `joint_poses` with
  `occurrence` animates a joint of the occurrence's component (or one
  moving inside it through nested flexible occurrences) as the
  occurrence moves it: the joint solver's frames in the occurrence's
  parent, the occurrence held, its own values the start; each frame's
  `values` are the occurrence's joints'. Refused for an occurrence that is
  not flexible (`Frame:2 is not flexible: make it Flexible to animate
  Joint1 in it alone`) and a joint that does not move inside it, and
  like the joint's own frames while contact sets apply.

## Motion studies and contact sets

Previews (`preview`, changing nothing but the preview; the report has the
preview's `placements` and `values`, `fraction`, `contact`):

- `{"cmd": "drive_joint", "joint", "values": {"tx": 12}, "from": {"tx":
  8}}`: the joint driven to the values from `from` (Animate Joint's
  frames while a contact set applies; without one they come from the
  `joint_poses` query, [Animate Joint's frames](commands.md#animate-joints-frames-mitcad1701)),
  else from where it is.
