{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "combine",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/combine.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/combine.json)

Feature definitions \> combine

## Native reference text

### combine

```json
{"type": "combine", "target": "F2.b0", "tools": ["F4.b0"], "operation": "join",
 "keep_tools": false, "new_component": false}
```

`join` gives the target the union, one body per disconnected piece of it
(bodies that do not touch stay separate bodies: the piece holding the
target keeps its id, the others are bodies of the combine; with
`"one_body": true`, as the importers write it, the union stays the
target's one body;
[A Join of bodies that do not touch](#a-join-of-bodies-that-do-not-touch-mitcad2986));
`cut` removes the tools' union, the first piece in
geometric order keeping the target's id and the others becoming bodies of
the combine (a piece with less than a millionth of the volume of the
largest stays in that piece's body as a lump, as with an extrusion's cut;
after an upstream edit the pieces keep their ids:
[Body ids of a split's pieces](#body-ids-of-a-splits-pieces));
`intersect` keeps the common volume as the target (fails
when empty: "the target and the tool bodies do not intersect", also for
bodies that only touch; a target lying wholly inside the tools is the
intersection as it is, with its face names, mitcad#1534). A join, cut or
intersection of bodies with material whose
result (or the union of its tools) holds no solid fails (`the join of 257
bodies gave an empty result`), keeping the target and the tools
([Unions of many bodies](commands-2.md#unions-of-many-bodies-and-empty-results-mitcad1273)).
Tools are removed unless kept; faces keep their names through the
boolean. A combine that leaves the solid geometry as it was (a join of
bodies that do not touch, a cut that removes no material, an
intersection whose target lies inside the tools) says so with a remark
([A Combine that leaves the solid geometry unchanged](#a-combine-that-leaves-the-solid-geometry-unchanged-mitcad2810)).
With `new_component` the target goes into a new
component. A `join` whose target and tools (of its own component) are
all valid sheet metal bodies merges them into one sheet where they meet
as a sheet and its mirror image or copy
([Mirrors and patterns of sheet metal bodies](commands-2.md#mirrors-and-patterns-of-sheet-metal-bodies-mitcad1450),
mitcad#1558).

The target is a body of the combine's component; a tool may be a body of
another component where an occurrence shows it (mitcad#104, mitcad#544):
a tool entry `{"body": …, "occurrence": …}` instead of an id:

```json
{"type": "combine", "target": "F7.b0", "operation": "cut", "keep_tools": true,
 "tools": [{"body": "F2.b0", "occurrence": "O1", "context": "O2"},
           {"body": "F2.b0", "occurrence": "O3", "context": "O2"}]}
```

`occurrence` is the occurrence path to the tool's component, `context`
the one to the combine's (default: its first path); the model keeps them
as an `OccurrenceLink` ([Geometry of other
components](commands-2.md#geometry-of-other-components)), `source` and `target`. The
tool is read there and moved into the combine's coordinates by the
occurrences' placements at the combine's point of the timeline, so the
combine follows when either occurrence moves. A body is a tool once per
occurrence: two occurrences of one component (two screws of one part)
are two tools, each cutting (joining, intersecting) where it is and each
following its own occurrence; the occurrences not listed do nothing. The
same body in the same occurrence twice is refused (`body F2.b0 in O1 is
listed more than once`). A consumed tool (without `keep_tools`) leaves
its own component, once however many occurrences it was a tool in. The
target stays a body of the combine's component: a cut changes that
component's definition, so every occurrence of it shows the cut.

A plain id is a body of the combine's own component, or, as files of
earlier versions and imports write it, a body of another component whose
link `tool_links` holds (saved and read as it was written):

```json
{"type": "combine", "target": "F7.b0", "tools": ["F2.b0"], "operation": "cut",
 "keep_tools": true, "tool_links": {"F2.b0": {"source": "O1", "target": "O2"}}}
```

A `tool_links` entry for a body that is not a plain-id tool is refused
(`linked but not a tool`); a tool of another component without an
occurrence or a link fails the combine (`body F2.b0 (from Extrude1)
belongs to A; …`). Paste New, moves into components and occurrences
moved into others carry both forms' links. Tests:
`core/model-tests/links/src/link_tests.rs` (`a_combine_cuts_with_a_body_in_two_occurrences_each_where_it_is`,
`a_combine_joins_a_body_in_two_occurrences`,
`a_combine_of_an_earlier_version_with_tool_links_loads_and_recomputes_as_before`,
`paste_new_keeps_a_combines_tools_in_occurrences`).
