{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "cam_operations",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/cam_operations.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/cam_operations.json)

CAM: setups, operations and machines \> CAM setup and operation queries

## Upstream example (not replay-verified)

```json
{
  "query": "cam_operations",
  "setup": 1
}
```

## Native reference text

CAM: setups, operations and machines > CAM setup and operation queries

| Query | Fields | Result |
|---|---|---|
| `cam_operations` | `setup` | `{setup, operations}` as `cam_setups` gives them |

### CAM: setups, operations and machines > Values, ids and messages

- **Program units:** the program is written in millimetres or inches by
  the setup's `post.units` (`millimetres`, `inches`). The choice is
  recorded: `post.units` is stored in the file and reported by
  `cam_setups` (and `cam_operations`' setup) only when it was given to
  `cam_setup_add` or `cam_setup_edit`; a design file that has it reads it
  as chosen. A setup without it posts in millimetres. `cam_setup_edit`
  without `post` keeps the choice; a `post` given again replaces all the
  post settings, so one without `units` leaves none chosen. The
  application's New Setup copies the last setup's units only when they
  were chosen, else it starts from the design's length unit
  (app/COMMANDS.md, "New Setup like the last setup's chosen Program
  Units").

### CAM: setups, operations and machines > Out of date, failed operations and a setup's error

- **Failed operations:** an operation that fails at `cam_generate` for
  its own reason (its tool not in the machine's tool library, nothing to
  cut, a value it cannot use) is given by `cam_setups` and
  `cam_operations` with `state` `failed` and its `error` in words, as
  long as its inputs are what they were at that Generate (its
  fingerprint). An edit or an undo that changes its inputs leaves the
  failure behind (`out_of_date` or `not_generated` again); one that brings
  them back brings it back, as Generate would fail the same way. A later
  successful Generate clears it; Generate of one setup changes only that
  setup's operations. Up to date and suppressed operations keep their
  states. The failures are runtime state of the open document (a side
  cache): not saved, not undone, not in the file. The application's
  Browser shows a failed operation's row in the error's color with
  "Generate could not compute it: …" in its tooltip, and Generate's
  message band says how many operations failed and, apart, how many
  setups could not be computed, each with the first one's reason.

- **A drill larger than its holes:** a drilling whose drill is over its
  holes' diameter, or over a tapped hole's tap drill by more than 0.1 mm,
  has a `warning` in words in `cam_setups` and `cam_operations` ("Drill 1:
  the Ø19.5 drill is over the tap drill Ø17.473 of its 1/2-14 NPT holes:
  the thread would be shallow."), whatever its state, so also in a design
  just opened; `cam_generate` gives them as the setup's `warnings`, as
  `cam_post` does. The operation is computed as it is and never changed;
  `oversize_ok` in its `kind` ends the warning. None on a lathe. The
  Browser shows the row in the warning's color with the words in its
  tooltip.

### CAM: Contour > A Contour's outlines and their sides

- **`flipped_outlines`** (`cam_operations` lists it): the numbers of the
  flipped outlines, ascending, each once (given unsorted or twice, they
  are sorted and kept once); empty or left out: none. Refused: on another
  operation than a Contour or a 2D Chamfer ("Only a Contour's or a 2D
  Chamfer's outlines are flipped to their other side."), 0 ("Flipped
  outlines are numbered from 1."), in a lathe's live tool Contour
  ("Outlines are flipped to their other side only in a Contour or a 2D
  Chamfer on a mill."), and a number past the outlines ("A flipped outline
  is not one of the contour's outlines: take it out of Flipped
  Outlines.") when the operation is added, edited or moved and its
  outlines can be read, and by Generate (the outlines follow the design).
  With `side` `on` the flips are kept and not used: every outline is cut
  on its line.

### CAM: the sub-spindle > Operations on the main spindle after the sub-spindle's

An operation on the main spindle after the sub-spindle's operations (its
first not suppressed one) is refused at Generate: `cam_generate` gives it
`state` `failed` with the `error` "It is on the main spindle after the
sub-spindle's operations: move it before them." and computes the others;
`cam_setups` and `cam_operations` give it a `problem` with the same words;
`cam_post` and `cam_simulate` refuse the setup with it ("Turn Facing 3:
It is on the main spindle after …"). Such a roughing does not count for a
plunging finish ([Turn Roughing into
undercuts](#turn-roughing-into-undercuts)).

## CAM: V-Carve's whole sketches, typed text and letters

Two inputs of an operation, the V-Carve's letters and a command:

- The typed text's font is `font`, an installed family (left out: the
  bundled default font; one that is not installed is kept and drawn in the
  default font), or `font_file`, a font file. A command gives
  the file's path (`.ttf`, `.otf`, `.ttc`, `.woff`, `.woff2`); the design
  keeps `font` (the file's family), `font_file` as `{"path", "licence"}`
  and the outlines of the letters, which `cam_operations` leaves out. An
  edit that gives the same file, by its path or as `cam_operations` answers
  it, with the same words and style keeps the letters without reading the
  file; new words or another style need the file's path and read it. A path
  that came with a design file is never read. Refused in words: "The font
  file of the typed text cannot be read: choose another font or font file."
  and "The letters of the typed text are not stored with the design in its
  font file: choose the font file again." Through MCP a path is refused, as
  for a sketch text.

## CAM: Copies of operations and setups

| Command | Fields | Result |
|---|---|---|
| `cam_operations_paste` | `setup` (the setup the copies go into), `operations` (ids of this design's operations) or `copied` (another design's operations, each whole as that design's `cam_operations` gives it), `index` (the first copy's place; last when left out), `machine` (put into the design first, as `cam_machine_put` puts it) | `{setup, operations, follows_none, needs_picks, needs_tabs, left_out, patterns_left_out}`; undo `Paste CAM Operations` |
| `cam_setup_paste` | `setup` (a setup of this design) or `copied` (another design's, whole as that design's `cam_setups` gives it), `name` (the copy's; the next free one when left out), `machine` | The same, `setup` the copy's id; the copy is the last setup; undo `Paste CAM Setup` |

## The threads CAM reads from the design

- `thread_notice` of an operation of `cam_setups` and `cam_operations`, and
  among the `values` of `cam_operation_auto`: a `turn_thread` or a
  `thread_mill` whose thread is not the one the model has on its picks.
  `{message, changes}`; `changes` go to `cam_operation_edit` as they are and
  take the model's thread. They are left out where the operation cannot cut
  it (Threading and a thread of several starts). A fit is no difference: a
  typed diameter within 0.35 of the pitch. `cam_post` lists the message among
  its `warnings`.
