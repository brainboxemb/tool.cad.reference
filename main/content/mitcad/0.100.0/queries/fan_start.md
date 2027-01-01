{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "fan_start",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/fan_start.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/fan_start.json)

Fan: axial, ducted and blower \> A definition to begin with

## Upstream example (not replay-verified)

```json
{
  "keep": {
    "count": 9
  },
  "kind": "axial",
  "query": "fan_start",
  "size": "120 mm"
}
```

## Native reference text

### A definition to begin with

```json
{"query": "fan_start", "kind": "axial", "size": "120 mm"}
{"query": "fan_start", "kind": "blower", "size": 60, "blades": "forward",
 "with": ["shroud"], "without": ["ears"], "keep": {"count": 30, "scroll.wall": "2 mm"}}
```

| Field | Meaning |
|---|---|
| `kind` | `axial`, `ducted` or `blower` |
| `size` | the side of an axial fan's frame (without `housing` its rotor's diameter), or the diameter of a ducted fan's rotor or of a wheel, 25 to 2000 mm; left out: 120, 70 and 80 mm |
| `hub` | `plain`, `cup` or `spinner`; left out: a cup, a spinner and a plain hub by the kind |
| `blades` | a wheel's: `backward` (left out), `straight` or `forward` |
| `with`, `without` | parts put in and left out: `bore`, `flat`, `screws`, `uneven_spacing`, `least_thickness`, `blend`, `ring`, `housing`; of an axial fan `holes`, `corners`, `inlet`, `mount`, `mount_bore`; of a ducted one `lip`, `nozzle`, `stator`, `tail`, `motor`, `wires`; of a blower `shroud`, `splitters`, `motor_hole`, `ears` |
| `keep` | values that stay, by their slots (`count`, `frame.depth`, `stations[s1].chord`), numbers in mm, radians and fractions or expressions |

The answer: `definition`, ready for `add_feature` with a `plane`, `full`, the
same with every part the kind may have, `values`, the values of that by their
slots, `options`, the parts in the definition, `size`, `hub`, and `dropped`: the
kept values that no fan of this size has together with the others, by their
slots, each with what is wrong with it. They have the size's values instead.
Nothing in the design changes.


## Fan: axial, ducted and blower

The shortest way to a definition is to ask for one, by [`fan_start`](#a-definition-to-begin-with),
and to add it with a plane.

### Fan: axial, ducted and blower > A fan's housing

The square frames' usual hole spacings, which `fan_start` gives: 32 mm for a
40 mm frame, 50 for 60, 71.5 for 80, 82.5 for 92, 105 for 120 and 124.5 for
140.
