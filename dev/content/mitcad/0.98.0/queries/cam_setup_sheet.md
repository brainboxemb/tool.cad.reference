{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "cam_setup_sheet",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/cam_setup_sheet.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/cam_setup_sheet.json)

CAM: setups, operations and machines \> CAM setup and operation queries

## Upstream example (not replay-verified)

```json
{
  "design": "Bracket",
  "query": "cam_setup_sheet",
  "setup": 1
}
```

## Native reference text

CAM: setups, operations and machines > CAM setup and operation queries

| Query | Fields | Result |
|---|---|---|
| `cam_setup_sheet` | `setup`, `design` (the design's name, to head the page), `version` (`{number, date}`: the design's version, named on every page) | `{title, html}`: the setup's sheet for the operator as one HTML page to print ([setup sheet](#cam-the-setup-sheet)). Refused for a setup without a machine ("Choose a machine for the setup: the tools are in its tool library.") |

## CAM: the setup sheet

`cam_setup_sheet` gives a setup's sheet for the operator as one HTML page
to print, `{title, html}` (docs/cam.md "Setup sheet"): the machine, the
work zero and offset, the stock (a mill's size and top), the stock
material, the cycle time, the tool changes, the tools in the order they
are loaded (diameter, stick-out, flute length, holder, the operations
they cut and their time), the operations with their speeds, times and
notes, and the totals. `title` heads the page: the setup's name, with
`design`'s name before it when given. It is built from the setup's
timeline (`cam_timeline`), so it says what the posted program does; on a
lathe a stock or model work zero is named as the part's front. The design
is unchanged. Refused: an unknown setup, a setup without a machine
("Choose a machine for the setup: the tools are in its tool library."), a
setup whose timeline cannot be made (the timeline's words).

## The threads CAM reads from the design

- `cam_setup_sheet` writes under an operation's name the threads it cuts: a
  tap's holes', a Thread Milling's and a Threading's.
