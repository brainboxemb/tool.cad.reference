{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "boundary_surface",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/boundary_surface.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/boundary_surface.json)

Surface modelling \> boundary\_surface

## Native reference text

### boundary_surface

```json
{"type": "boundary_surface", "boundary": [
   {"sketch": "F1", "curves": ["c1", "c2"], "continuity": "g1"},
   {"body": "F3.b0", "openings": [{"opening": {"faces": ["F3:side(c1)"]}}], "continuity": "g1"}]}
{"type": "boundary_surface", "u": [{"sketch": "F1", "curves": ["c1"]}, {"point": [5, 5, 10]}]}
{"type": "boundary_surface", "u": [{"sketch": "F1", "curves": ["c1"]}, {"sketch": "F1", "curves": ["c3"]}],
 "v": [{"sketch": "F1", "curves": ["c2"]}, {"sketch": "F1", "curves": ["c4"]}]}
```

A new surface body of one face `<feature>:boundary`. Each curve is a
chain of sketch curves (`sketch`, `curves`, `chain`), a chain of edges
([Chains of edges](#chains-of-edges)) or a `point`, one of them.

- `boundary`: a closed loop of curves in order (one closed chain, or
  chains end to end), filled (`BRepOffsetAPI_MakeFilling`). Each meets
  the face beside its edges, or along sketch curves the sketch's plane,
  with its `continuity` (`g0`, the default, `g1`, `g2`). No points.
  See [A loop through several sketches](commands.md#a-loop-through-several-sketches-mitcad2198).
- `guides` (with `boundary` only): sketch curves inside the loop that
  the face runs through without being bounded or split by them; see
  [Guide curves of a loop](commands.md#guide-curves-of-a-loop-mitcad2526).
- `u` (two or more) and `v` (none, or two or more): a network. Without
  `v` the surface is lofted through `u` in order, the first or the last
  of which may be a point (a cone-like patch); with `v` it runs through
  every curve each way (`GeomFill_Gordon`: a Coons patch of two each
  way), every `u` crossing every `v`; curves that run on past the outer
  crossing curves are cut back to their crossings first, and a pair that
  does not meet is named in the failure's detail (see [A network whose
  curves run on past their crossings](commands.md#a-network-whose-curves-run-on-past-their-crossings-mitcad2333)).
  No continuity, no points.
- Refused: both forms, a curve of none or several kinds, a point in a
  loop or among crossing curves, one crossing curve.
