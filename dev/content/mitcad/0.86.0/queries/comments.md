{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "comments",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/comments.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/comments.json)

Comments

## Native reference text

Comments

| Query | Fields | Result |
|---|---|---|
| `comments` | `status` (optional: `"open"`, or a list `["open", "addressed"]`), `target` (optional: only comments on that target, compared as stored) | `comments`: each as above with `label` and `place` as its target is found now (for an orphan its last known place, `label` from what is left of the target, and `error`, why it is gone), `orphaned`, `resolution` (null until addressed) and `addressed_by` once addressed, and the images' fields (`attachments`, no bytes); `open`: the number of open comments in the design, whatever the filters; `revision`: a number that grows whenever the comments as listed change (a command, an image attached or removed, undo, redo, a target found elsewhere or gone) and stays while they do not, for a client to tell whether to read them again |

## Editing comments and replies

A comment or one of its replies is edited after it was written, whoever
wrote it (the user or an agent): its text changed, single images removed
and new ones attached, in one command and one undo step.
`edit_comment` (the comments' table in `commands-2.md`, "Comments") takes:

| Field | Meaning |
|---|---|
| `id` | The comment (`C1`). |
| `reply` | Optional: the reply to edit, from 1 as the `comments` query lists them; left out: the comment itself. `C1 has no reply 3 (replies are numbered from 1)`. |
| `text` | Optional: the new text, trimmed, not empty (`a comment needs a text`, `a reply needs a text`); left out, the text stays. |
| `remove_attachments` | Optional: images of that comment or reply to remove (`["A2"]`), each one it has, once (`C1 has no image A2`, `reply 1 of C1 has no image A1`, `image A2 is removed more than once`). |
| `attachments` | Optional: images to attach after the ones it keeps, as `add_comment` takes them (a PNG or JPEG file of at most 4 MB each). |

At least one of `text`, `attachments` and `remove_attachments` is given
(`an edit gives a new text, images to attach or images to remove`).
Everything is checked before anything changes: a refusal leaves the
comment as it was, makes no undo step and uses no image id. Replacing an
image is removing it and attaching another in the same edit. The result
is `changed` (false when nothing changes: the same text, nothing removed
or attached; then there is no undo step and the `comments` revision
stays) and, when it attached images, `attachments`, their ids, the next
ones of the design's sequence. The undo step is `Edit Comment C1` for the
comment and `Edit Reply to C1` for a reply.

What stays: the author and the time of the comment or reply, its target
and place, its other replies, the status and the resolution (an addressed
comment stays addressed after its text changes; opening it again is
`reopen_comment`'s), and the images kept, with their ids and bytes. A
command with only `id` and `text` (`{"cmd": "edit_comment", "id": "C1",
"text": "…"}`) changes the comment's text and answers `changed` alone.
MCP passes the command as given (an edit names no author), and an
effective edit grows the `comments` revision, so a subscriber of
`mitcad://comments` hears of it. `remove_comment_attachment` removes one
image alone (the image viewer's Remove Image).

## Design properties

| Command | Fields | Result |
|---|---|---|
| `set_design_summary` | `title`, `subject`, `author`, `keywords`, `comments` (each optional: a field left out keeps its value; an empty or blank text removes the property) | `changed` (how many changed), `summary` as below. One undo step, `Design Properties`; none when nothing changes. A user's text over an imported one keeps the import's value beside it (`edited` in `property_sets`) |

| Query | Fields | Result |
|---|---|---|
| `design_properties` | | `set` (`Summary`), `summary`: `title`, `subject`, `author`, `keywords`, `comments` (empty where not set), `statistics`: `created`, `last_saved`, `last_saved_by`, `last_saved_with` (null where not known) |

## Comments

**The file.** `comments` (each with its stored fields and `place`, the
last known one; `"orphaned": true` only for an orphan) and `next_comment`
where it is not one past the largest id listed; a design without comments
leaves both out, so older versions read it. Builds without comment
support handle these as [fields of a newer MitCad](#fields-of-a-newer-mitcads-design);
builds before mitcad#1132 refuse unknown top-level fields. An id twice,
an empty text, author, resolution or reply, or fields that are no target
are refused on load, in words as the application shows it (`a comment is
damaged: its text is empty`), with the field and the ids as the error's
detail for agents and the log (`comments[1] (C2): the text is empty`;
mitcad#2011); a target that is not found loads as an orphan. A build
before mitcad#2010 refuses a design with a comment on the whole design
(`design` is an unknown field of a target), as it refuses a feature type
it does not know; there is no compatibility layer.
