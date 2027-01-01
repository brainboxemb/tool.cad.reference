{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "spatial_profiles",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/spatial_profiles.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/spatial_profiles.json)

Profiles out of the sketch plane

## Upstream example (not replay-verified)

```json
{
  "query": "spatial_profiles",
  "sketch": "F2"
}
```

## Native reference text

Profiles out of the sketch plane

| Query | Fields | Result |
|---|---|---|
| `spatial_profiles` | `sketch` (optional: a 3D sketch's uid; another feature is refused, `Sketch1 is not a 3D sketch`); or `profile_curves` (optional: a feature's, whose loops are listed) | `[{"sketch", "sketch_name", "component", "region", "profile_curves", "frame", "area", "hash"}]`, a sketch's together, in timeline order |

#### Feature definitions > spatial_sketch > Profile regions of a 3D sketch

A solved 3D sketch's closed loops in its sketch plane (`|z|` at most 1e-6
mm: its On Sketch Plane geometry and any loop drawn there) bound profile
regions as a planar sketch's curves do, with the supporting face's edges,
its texts and derived offsets, and under the keys a planar sketch's same
curves have (`r{c1[c4,c2],...}`). Extrude, Revolve, Sweep and Loft profiles
and every other profile user take them as `{"sketch": "F3", "region":
"r{...}"}`; the `profiles` query lists them, and the `sketch3d` query's
`regions` names them. Loops out of the plane bound none of these regions;
a loop in one other plane is taken as a profile of curves (next), and the
`spatial_profiles` query lists those ([Profiles out of the sketch
plane](#profiles-out-of-the-sketch-plane)).

## Profiles out of the sketch plane

```json
{"query": "spatial_profiles", "sketch": "F3"}
{"query": "spatial_profiles", "profile_curves": [{"sketch": "F3", "curves": ["c13", "c14", "c15"]}]}
```
