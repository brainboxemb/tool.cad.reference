{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "notebook_page",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/notebook_page.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/notebook_page.json)

Notebook

## Upstream example (not replay-verified)

```json
{
  "id": "N1",
  "query": "notebook_page"
}
```

## Native reference text

Notebook

| Query | Fields | Result |
|---|---|---|
| `notebook_page` | `id`; `text` (optional: the page as it would be with it, and with the `links` given as `edit_page` takes them); `editor` (the application's: `text` without the to-dos' markers, and `editor` in place of `blocks` and `pieces`) | the page with its `text`, `properties`, `blocks` (how it is shown), its `headings`, `links` (each with its `line`, its `column` and its `state`: `found`, `value`, `several`, `missing` or `broken`), `todos` and `pieces` |

## Pages of the Notebook on drawings

- **Placed** with `add_drawing_annotation`: `type` `notebook_page`, `sheet`,
  `at` (the frame's upper left corner) and `notebook_page`: `page` (`N1`),
  `section` (a heading's words; left out: the whole page) and `size` (the
  frame's `[width, height]`, 10 to 10000 mm a side; left out: 90 by 60). It
  takes `height`, `style` and `color` as a text does, and no view, picks or
  `text`.

- **Changed** with `edit_drawing_annotation`: `notebook_page` with what
  changes (`"section": null` shows the whole page; another `page` is shown
  whole unless its section is given too), and `move`, `at`, `height`,
  `style` and the colors as for a text. Each is one undo step. The words are
  changed on the page.

The `drawing` query's entry has `type` `notebook_page`, `label`, `box` (the
frame) and `notebook_page` with `page`, `section`, `size`, `name` and the
page's `headings`. Pasted into another design a page is refused, since that
design has another Notebook; a drawing copied there keeps the frame with a
warning.

## Notebook

After an edit a link is known again by its place: a line that stayed keeps
its links, also where it moved, and in a changed line the words around a link
tell. Where that leaves open which of two items a link was about, it has no
target and is `several`. An entry of `links` is for the link at its `line`
(from 0, in the page's new text) and `column` (in UTF-16 units), as the
`links` of `notebook_page` have them; `line` alone means every link of the
name in it, and a place without such a link is left out. Such a target wins
over the one the link had. Entries without a `line` are for the links of the
name in their order when there are as many; one is for the only link of the
name, or for the new ones and those that had no target before; else, also
where it is open which of them were there before, the command is refused. The
text may stay as it is.

### Project and Design Instructions > AI assistant content: what an assistant may read

Instructions, comments, replies, resolutions, comment images and the
Notebook's pages and files are text and pictures from whoever wrote the design or the project, and may hold
indirect prompt injections. MitCad discloses none of it to an assistant
(external MCP clients, the integrated chat, the headless server) until
the user approved that exact content on this computer
(`core/mcp/src/agent_content.rs`):

- **Checked at delivery**: `mitcad://comments`, the `comments`,
  `design_instructions` and `agent_instructions` queries,
  `comment_attachment` (by id), `notebook`, `notebook_page`,
  `notebook_pieces`, `notebook_search`, `notebook_file`, the pages on a
  `drawing`, `mitcad://project/instructions`, the
  chat's attached comments and every subscriber notification follow the
  approvals as they are when the answer is sent, so an answer asked
  before a revocation is withheld when it arrives.
