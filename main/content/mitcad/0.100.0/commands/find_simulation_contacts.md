{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "find_simulation_contacts",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/find_simulation_contacts.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/find_simulation_contacts.json)

Simulation: contacts between bodies

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/find_simulation_contacts.json)

## Native command JSON Schema

Finds a simulation study's bonded contacts again (mitcad#3283): the faces of different bodies within the contact tolerance of each other, one row per pair of bodies that touch; rows added by hand are kept. One undo step (none when nothing changes). Result: contacts. Its reference: model\_reference \{"command": "find\_simulation\_contacts"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "find_simulation_contacts" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The study |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "find_simulation_contacts",
    "name": "Bracket"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Finds a simulation study's bonded contacts again (mitcad#3283): the faces of different bodies within the contact tolerance of each other, one row per pair of bodies that touch; rows added by hand are kept. One undo step (none when nothing changes). Result: contacts. Its reference: model_reference {\"command\": \"find_simulation_contacts\"}.",
  "examples": [
    {
      "cmd": "find_simulation_contacts",
      "name": "Bracket"
    }
  ],
  "properties": {
    "cmd": {
      "const": "find_simulation_contacts"
    },
    "name": {
      "description": "The study",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "find_simulation_contacts",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Simulation: contacts between bodies

| Command | Fields | Result |
|---|---|---|
| `find_simulation_contacts` | `name` (the study) | `contacts`: the rows after the detection; undo step `Edit Bracket` (none when nothing changes) |

## Simulation: contacts between bodies

- **Found automatically** (`auto_contacts`, true when left out): when a
  study of two or more bodies is added, and when an edit changes its
  bodies or its `contact_tolerance`, the bodies' faces are triangulated
  (within a quarter of the tolerance, between 0.001 and 0.05 mm) and the
  faces of different bodies that lie within the tolerance of each other,
  straight across and facing each other, are found: one row per pair of
  bodies that touch, its sides the faces of each. Bodies that meet only
  along an edge or at a point are not in contact. A fresh detection keeps
  the rows added by hand; a pair that shares faces with an automatic row
  keeps that row's name, suppression and tolerance with the faces found
  now; a new pair gets a new row (`Contact<n>`); an automatic row found no
  more is dropped. `find_simulation_contacts` finds them again after the
  design changed.

## Simulation: sliding contacts, bolt preload

- **Contact types** (`type` of a contact row): `bonded` (the sides move
  together, as before), `separating` (the sides may open; while touching
  they do not slide), `frictionless` (they may open and slide freely),
  `friction` (they may open; while touching they stick until the
  tangential traction reaches `friction` times the pressure, Coulomb,
  then slide). A friction contact needs `friction` (not negative); the
  other types keep it unused. The detection (`find_simulation_contacts`,
  `auto_contacts`) finds the touching faces as before; new rows are
  bonded and a row found again keeps its type and coefficient. The
  contact's `tolerance` (the study's `contact_tolerance` when left out) is
  how far apart its faces may lie at the start and still come into
  contact. A contact that opens and slides belongs to a static, thermal
  stress or nonlinear study (`simulation_check` of another kind: `contact
  Seat: a contact that opens and slides belongs to a static, thermal stress
  or nonlinear study; make it bonded or suppress it`); a nonlinear study's
  are described in [Rubber in nonlinear
  studies](#rubber-in-nonlinear-studies).

- **A body touching itself**: a nonlinear study's contact takes
  `itself`, the uid of one of the study's bodies, in place of `sides`:
  `{"name": "Contact1", "type": "frictionless", "itself": "F1.b0"}`. Every
  outer face of the body is on both sides, as the body is when the study is
  solved, so faces that the design gets later count too; the body's every
  placement in the study. `sides` with the same faces twice is the same for a
  part of the body. Refused by the command: `itself` with faces in `sides`
  (`Press: contact Contact1 takes faces or a body that touches itself, not
  both`), a body the study does not have, and the type `bonded`.
  `find_simulation_contacts` neither finds nor changes such a contact.
  `simulation_check`: in a study of another kind `contact Contact1: a body
  touches itself only in a nonlinear study; suppress or delete the contact`,
  and without `large_displacements` `contact Contact1: a body that touches
  itself needs large displacements: turn on Large Displacements in Nonlinear
  Settings, or suppress the contact` (also for the same faces on both sides).
  `max_pressure`, `normal_force` and the areas are the whole contact's, not
  one side's half. Limit: faces that share a node with each other's element are
  never paired, so in a crease that folds shut the surface can pass into itself
  by a part of an element, without a pressure and without a part in
  `max_penetration`; smaller elements there narrow that strip.

## Simulation: bolts found on the design

Bolts found on the design (the finding in
`core/model/src/document/simulation_bolt_finder.rs`, the sizes, the
proposed preload, the section's place and the merging in
`core/model/src/simulation/bolt_finder.rs`). `find_simulation_bolts`
proposes a bolt body for each study body that is a bolt and passes through
two of the study's other bodies; the user keeps, edits or suppresses each
as a contact found by `find_simulation_contacts`.

## Simulation: bodies in their occurrences

A study takes each body
where the design places it, not in its component's own coordinates: the
body's shape is moved by its occurrence's placement (nested placements and
a flexible occurrence's joints included, `Document::path_transform`)
before it is meshed, searched for contacts (`find_simulation_contacts`,
automatic contacts) and for bolts (`find_simulation_bolts`, a body bolt's
section found on its shank), so every study input and result is in the
design's coordinates: loads' and supports' axes, remote load points,
bolt sections, probes (`simulation_results` `at`, `simulation_report`
`probes`) and the results views (`simulation_field`, `simulation_mesh`).

- **Refusal.** A body the kernel cannot move is refused in words (`body
  Bolt cannot be meshed: it cannot be placed where its component is: …`;
  `find_simulation_contacts` and `find_simulation_bolts`: `… body Bolt
  cannot be placed where its component is: …`).

## Simulation: a component placed repeatedly

- **Names.** A body the study has in more than one placement is named
  with its placement wherever the study names it in words: the
  `simulation_studies` query's `body_names` (`Body1 in Screw:2`), the
  check's problems, the results' bodies (the probe's `body`, the mesh's
  bodies), the report, and the refusals of a solve, `find_simulation_contacts`
  and `find_simulation_bolts`.

- **Faces, edges and vertices.** They have the same names in every
  placement of a body, so a support, a load or a thermal condition naming
  them applies in each placement (a total force, moment or remote load is
  shared among them; a pressure acts on each). A bolt connector on such a
  body is refused (`bolt Bolt1 names faces of body Bracket, which the study
  has in more than one placement: a connector is one bolt, so model the
  bolts as bodies there`).
  The `simulation_check` query says so in its new `notes`, which do not
  keep the study from being solved: `support Head names faces of body
  Body1, which the study has in 2 placements: it applies in each of
  them` (a load other than a pressure adds `, its total shared among
  them`). It says the same of a name that two of the study's bodies have, as
  the two pieces of a split body both have the cut face's: `load Force1
  names faces that the bodies Body1 and Body2 both have, as pieces of one
  body do: it applies on both of them, its total shared among them`.
  Contacts need no note: a contact ties only the faces that come
  within its tolerance of each other, so each placement's faces are tied
  where they touch (`find_simulation_contacts` finds a row per pair of
  study bodies, each placement on its own). A local mesh size applies in
  each placement too.
