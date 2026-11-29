{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "build_end_meets",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/build_end_meets.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/build_end_meets.json)

BUILD: profile assemblies \> Queries

## Native reference text

BUILD: profile assemblies > Queries

| Query | Fields | Result |
|---|---|---|
| `build_end_meets` | `component` (optional: the ends it meets of this part only), `meets` (false: where the ends are only, none met; default true) | `ends`: each end of a profile cut to length: `component`, `occurrence`, `end` (`a`, `b`), `point` (where its axis ends), `out` (its axis out of the part), `leans` (`x`, `-x`, `y`, `-y`: where each tilt leans the cut's outward normal), `meets` (null, or the end it meets in a corner: `component`, `occurrence`, `end`, `angle` (each end's cut, half the corner), `lengthen` and `other_lengthen` (how far each end moves out for the outer corners to meet, negative in), `tilt` and `other_tilt` (the shared miter's, each leaning towards the other part), `away`, `across` (this end's other tilts: away from the other part, across the corner one way and the other), `problem` (why `shared_mitre` would be refused, in words, else null)), `why` (why it meets none, in words), `joint` (null, or the joint it is in, mitcad#2200: `kind` (`L` or `T`), `component` (the other profile), `end` (an L's other end, a T's null), `condition` (`mitre`, `butt`, `square`, `near_side`, `far_side`), `through` (a butt's profile that runs through, else null), `problem` (why the condition cannot be kept and changed, in words, else null); *Joint conditions*); `near` (the gap still taken, mm). *Ends that meet* (mitcad#1940) |

### BUILD: profile assemblies > Commands

**Ends that meet** (mitcad#1940). Two profiles placed apart (one on the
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
  *Along sketch lines*, mitcad#1965) moves its end by its edge frame's
  `start` (end A) or `end` (end B) offset, so that it still follows the
  edge or the line (`changed` lists `along`); two members along sketch
  lines of one component get the condition `mitre` kept with their joint
  instead (*Joint conditions*, mitcad#2200), their ends following the
  lines.

### BUILD: profile assemblies > Joint conditions

How profiles along sketch lines meet (mitcad#2200; code
`core/model-build/src/conditions.rs`), kept with each joint and changed
afterwards in one undo step for both members:

- `build_end_meets` reports each end's `joint`: its kind, the other
  member, the condition (`mitre` for an end cut before the conditions
  were kept, `square` for none) and the member that runs through.
