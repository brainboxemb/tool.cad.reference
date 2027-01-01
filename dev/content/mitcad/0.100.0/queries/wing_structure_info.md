{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "wing_structure_info",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/wing_structure_info.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/wing_structure_info.json)

Wing Structure: ribs and spars \> What does not fit

## Native reference text

Wing Structure: ribs and spars > What does not fit

| Query | Fields | Answer |
|---|---|---|
| `wing_structure_info` | `uid`, a Wing Structure, or `def`, a definition not made yet; with both, `uid` is the feature that `def` edits | `counts`, `sides`, `ribs`, `spars`, `findings`, `unresolved` and `note`, below; for values that make no structure only `error`, a sentence, with `error_detail` and `places` where there are some, and `spars` (ids), `ribs` (the ids of rib groups) and `rib` (a rib's key) where it is about one of those. Nothing changes in the design |

### Wing Structure: ribs and spars > Bodies, components and materials

- **Bodies** have numbers made of what they are, so that names, materials and
  later features stay with their rib when others come and go. `ribs[].body`
  and `spars[].members[].body` of `wing_structure_info` give them:
  `F2.b1000000` is the root rib of `r1`, `F2.b1001003` its rib `p1.3`,
  `F2.b1000` the spar `s1`. A joined structure is `F2.b0`.

### Wing Structure: ribs and spars > What does not fit

```json
{"query": "wing_structure_info", "uid": "F2"}
```

#### Wing edges, skins, joints > Joints

At a joint the station has two ribs, one on each side, and the spars, the edge
stock and the skins end there, so that the two sides are bodies of their own;
with both halves a joint at the root gives each half its own root rib. The
joiner's sockets are openings of the ribs with `joint` in place of `spar`. A
joiner does not cut a spar: one in its way is told. `comes_off` of
`wing_structure_info` is the direction in which the outer side leaves.

#### Wing edges, skins, joints > Control surfaces

The surface is a body of its own with the wing's shape behind the hinge line;
ribs, skins and edge stock end in front of it. It keeps to one straight hinge
line: one that would go over a bend of the wing is refused. Its two sides, the
leaves and the pins stay separate bodies also in a `joined` structure, so that
a joint of the assembly can turn them. `motion` of `wing_structure_info` has
the angles and `ratio`, 1 or -1: how the side moves for one input.

#### Wing edges, skins, joints > More findings

`wing_structure_info` then also has `edges`, `skins`, `joints` and `controls`,
each entry with its `members`: `key`, `name`, `body`, `uid`, `mirrored`,
`material`, `stock`, and `outline`, `axis` or `hinge_line`. A rib has `stock`,
and `lightening` (`id`, `width`, `height`, `outline`) when it has such
openings; a finding has `parts`, the ids of the edge stock, skins, openings,
joints and control surfaces it is about, when there are some. `stock` is what a
part is made from: `form` (`sheet`, `bar`, `rod`, `tube`, `rectangular_tube`,
`block`, `shell`, `hardware`), its sizes, `length`, `end_angles` (radians, from
square), `grain` and `flat`. A refusal names what it is about in `parts`.
