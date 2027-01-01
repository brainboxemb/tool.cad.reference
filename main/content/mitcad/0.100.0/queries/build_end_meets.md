{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_end_meets",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/build_end_meets.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/build_end_meets.json)

BUILD: profile assemblies \> Queries

## Upstream example (not replay-verified)

```json
{
  "component": "C3",
  "query": "build_end_meets"
}
```

## Native reference text

BUILD: profile assemblies > Queries

| Query | Fields | Result |
|---|---|---|
| `build_end_meets` | `component` (optional: the ends it meets of this part only), `meets` (false: where the ends are only, none met; default true) | `ends`: each end of a profile cut to length: `component`, `occurrence`, `end` (`a`, `b`), `point` (where its axis ends), `out` (its axis out of the part), `leans` (`x`, `-x`, `y`, `-y`: where each tilt leans the cut's outward normal), `meets` (null, or the end it meets in a corner: `component`, `occurrence`, `end`, `angle` (each end's cut, half the corner), `lengthen` and `other_lengthen` (how far each end moves out for the outer corners to meet, negative in), `tilt` and `other_tilt` (the shared miter's, each leaning towards the other part), `away`, `across` (this end's other tilts: away from the other part, across the corner one way and the other), `problem` (why `shared_mitre` would be refused, in words, else null)), `why` (why it meets none, in words), `joint` (null, or the joint it is in: `kind` (`L` or `T`), `component` (the other profile), `end` (an L's other end, a T's null), `condition` (`mitre`, `butt`, `square`, `near_side`, `far_side`), `through` (a butt's profile that runs through, else null), `problem` (why the condition cannot be kept and changed, in words, else null), `warning` (stored member sections that are out of date, in words, else null); *Joint conditions*); `near` (the gap still taken, mm). *Ends that meet* |

### BUILD: profile assemblies > Commands

**Ends that meet**. Two profiles placed apart (one on the
other's side near its end, a square corner on an end face, two parts
placed on planes) meet in a corner when an end of each touches,
overlaps or comes within 5 mm (`near`) of the other's section, their
axes at an angle and less than 0.5 mm apart across the corner's plane
(`build_end_meets`). `build_edit`'s `shared_mitre` (`a` or `b`) makes
there the shared miter a corner placement makes: both ends cut on the
bisector, each by half the angle between the axes and leaning towards the
other part, and each end moved to the outer corner, its length the long
point:

- a part's free end moves by its length;

- the end it is placed by moves by its joint's frame on the other side
  (`frame_override.shift`, along that frame's axes) and its length, so
  that its other end stays: a part on a side runs through to the other
  part's outer side;

- a grounded part's end A moves its occurrence and its length;

- a member along an edge or a sketch line (*Members along an edge*,
  *Along sketch lines*) moves its end by its edge frame's
  `start` (end A) or `end` (end B) offset, so that it still follows the
  edge or the line (`changed` lists `along`); two members along sketch
  lines of one component get the condition `mitre` kept with their joint
  instead (*Joint conditions*), their ends following the
  lines.

### BUILD: profile assemblies > Joint conditions

How profiles along sketch lines meet (code
`core/model-build/src/conditions.rs`), kept with each joint and changed
afterwards in one undo step for both members:

- **Kept**: each end's condition is its edge frame's `start_meets` or
  `end_meets` (*edge_frame*, below): the other member's sketch line and
  both sections across their lines. The edge frame works the end out
  from the lines at every recompute, so an end follows when the member
  it meets moves with its line, and each member keeps following its own
  line (its edge frame's offset, not a detached length). A member edited
  with `build_edit` (any edit but `joint` and `shared_mitre`: `along`,
  `rotate`, `flip`, and a size swap by `config` or `parameters` among
  them) gets its sections kept anew in the joints it is in, the others'
  included, in the edit's undo step: a T's stem at the
  near side of a member swapped to a wider size stops at its new near
  side, and one undo takes both back. Editing the derived part with
  `edit_feature` also refreshes the stored sections in the same undo
  step, and so does an edit of the sketch a member's section is a region
  of (*A sketch's region as a profile's section*). If an edit elsewhere
  leaves a stored section out of date, `build_end_meets` describes it in
  `joint.warning`.

- **A member removed** (`build_remove`): the ends of the
  members left whose joints met its line, where no member is left along
  that line, become square (their joint and their cut go: as drawn), in
  the removal's undo step, with one information each in `notices`
  (`<name>'s End B is left square: <removed>, which it met, is removed.`).
  A joint that cannot be left square is said as a warning and kept; the
  member goes all the same. Following an ordinary deletion
  (`delete_feature`, `delete_occurrence`), the stored joint still puts its
  end at the line. `build_end_meets` reports the joint as stale in `why`
  when no member remains on that line. Undo restores the member and the
  joint's regular report.

- `build_end_meets` reports each end's `joint`: its kind, the other
  member, the condition (`mitre` for an end that has a cut but no kept
  condition, `square` for none), the member that runs through and a
  `warning` (above; else null). A deleted partner is reported in `why`.
  An end that keeps a joint with a remaining member reports that
  joint: the member along the line it meets, an L when that
  member keeps a joint with this end's line too, else a T; so a joint
  stays reported after its lines moved, also a sharp miter whose ends do
  not meet as *Ends that meet* finds them. An end that keeps none is
  found as *Ends that meet* finds it, and setting `mitre` works the cut
  out from both members' axes.

## Copes

`build_end_meets` gives each end its `cope`, null when it comes to no
member: `components` (what it is or would be cut to), `coped`, `gap`,
`angle` (between the two, radians) and `problem` (why it cannot be coped,
in words, else null); its joint's `condition` is then `cope`.
`build_parts` gives a member its `copes` (`{"a", "b"}`: `feature`, `to`,
`gap`, `angle`). `build_cut_list` gives a coped member's row `coped`
(`{"a", "b"}`: the angles, radians) and as its `length` the one to saw:
the longest side.
