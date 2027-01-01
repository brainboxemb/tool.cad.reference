{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "constraint_set",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/constraint_set.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/constraint_set.json)

Assembly constraints \> The constraint\_set feature: constraint\_set

## Native reference text

### The constraint_set feature: constraint_set

```json
{"type": "constraint_set", "rows": [
  {"type": "insert", "offset": -10,
   "a": {"occurrence": "O2", "geometry": {"body": "F4.b0", "edge": "E{F4:bottom|F4:side0}"}},
   "b": {"occurrence": "O1", "geometry": {"body": "F2.b0", "edge": "E{F2:end(r{…})|F3:side0}"}}},
  {"type": "align", "limits": {"min": 0, "max": "10 mm", "rest": 2},
   "a": {"occurrence": "O3", "geometry": {"body": "F6.b0", "face": "F6:start(r{…})"}},
   "b": {"occurrence": "O1", "geometry": {"body": "F2.b0", "face": "F2:end(r{…})"}}}]}
```

- `constraint_set` (named `Constraint<n>`): `rows`, one or more (`a
  constraint set has at least one row`). A row has `type` (`align`,
  `angle`, `center`, `tangent`, `insert`, `insert_axis`), `a` and `b`
  (references as [joint origins](#kinds-and-frames): an occurrence path
  from the feature's component and geometry of the component it ends in,
  a `frame_override` allowed), and per type:
  - `offset` (a length): align and insert rows;
  - `angle`: angle rows, and inserts (either) with `lock_rotation`;
  - `flip`: every type but `center` and `insert_axis`;
  - `limits` (`min`, `max`, `rest`): align and angle rows;
    `return_on_release` is a joint's and refused here;
  - `lock_rotation`: `insert` and `insert_axis` rows;
  - `a2` and `b2` (on a's and b's occurrence) and `parallel` (default
    false): center rows ([Center rows](#center-rows)).
- **Field checks.** Fields a type does not take are refused, the row
  named: `row 1 (align): lock_rotation is for insert rows`; likewise
  `offset is for align and insert rows`, `angle is for angle rows and
  inserts with lock_rotation`, `limits are for align and angle rows`,
  `return_on_release is for the limits of joints`, `a2 and b2 are for
  center rows`, `parallel is for center rows`, `a center row has no flip`
  (`an insert_axis row has no flip`). `a` and `b` must be on different
  occurrences (`a and b are on the same occurrence (…)`), at most one the
  component's own geometry (`a constraint relates occurrences: a and b
  are both the component's own geometry`); `a2` is on `a`'s occurrence
  and `b2` on `b`'s (`a2 is on another occurrence than a`). Values are
  checked as in **Values** below. Fields left at their defaults
  (`parallel` false, `flip` false, no `lock_rotation`) are not saved.
