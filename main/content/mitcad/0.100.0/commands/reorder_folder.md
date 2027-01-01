{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "reorder_folder",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/reorder_folder.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/reorder_folder.json)

Folders and order of occurrences \> Folders of a component's occurrences

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/reorder_folder.json)

## Native command JSON Schema

Moves a folder of a component in the browser (with \`with\`, several of the same list, in that order) to a place among the folders of its list; the design keeps the order. The folders stay before the rows in no folder, and nothing in a folder changes its place. One undo step that recomputes nothing. Refused: a folder the list does not have, an index past the end, the folders of components in a component linked from another file. Result: index, folders (the list's folders in their order). Its reference: model\_reference \{"command": "reorder\_folder"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "reorder_folder" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The component: its uid (C2; C0 the root) or name |  |
| ` folder ` | ` string ` | Yes | The folder's name |  |
| ` index ` | ` integer ` | Yes | Its new place among the list's folders, counted without those moved (0: first) | minimum: ` 0 ` |
| ` kind ` | ` string ` | Yes | The list: the components placed in it, or its Bodies, Sketches or Construction folder | enum: ` ["components", "bodies", "sketches", "construction"] ` |
| ` with ` | ` array ` of (` string `) | No | Other folders of the list that go after it, in this order | default: ` [] ` |


### Structure: ` with `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "reorder_folder",
    "component": "C0",
    "folder": "Glass",
    "index": 0,
    "kind": "bodies"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves a folder of a component in the browser (with `with`, several of the same list, in that order) to a place among the folders of its list; the design keeps the order. The folders stay before the rows in no folder, and nothing in a folder changes its place. One undo step that recomputes nothing. Refused: a folder the list does not have, an index past the end, the folders of components in a component linked from another file. Result: index, folders (the list's folders in their order). Its reference: model_reference {\"command\": \"reorder_folder\"}.",
  "examples": [
    {
      "cmd": "reorder_folder",
      "component": "C0",
      "folder": "Glass",
      "index": 0,
      "kind": "bodies"
    }
  ],
  "properties": {
    "cmd": {
      "const": "reorder_folder"
    },
    "component": {
      "description": "The component: its uid (C2; C0 the root) or name",
      "type": "string"
    },
    "folder": {
      "description": "The folder's name",
      "type": "string"
    },
    "index": {
      "description": "Its new place among the list's folders, counted without those moved (0: first)",
      "minimum": 0,
      "type": "integer"
    },
    "kind": {
      "description": "The list: the components placed in it, or its Bodies, Sketches or Construction folder",
      "enum": [
        "components",
        "bodies",
        "sketches",
        "construction"
      ],
      "type": "string"
    },
    "with": {
      "default": [],
      "description": "Other folders of the list that go after it, in this order",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "component",
    "kind",
    "folder",
    "index"
  ],
  "title": "reorder_folder",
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

Folders and order of occurrences > Folders of a component's occurrences

| Command | Fields | Result |
|---|---|---|
| `reorder_folder` | `component` (uid or name), `kind` (the list: `components`, the occurrences placed in it; `bodies`, `sketches` or `construction`, its Bodies, Sketches or Construction folder), `folder`, `index` (its new place among the folders of the list, counted without those moved; 0: first), `with` (other folders of the list that follow it, in this order; default none) | `index` (its place after the move), `folders` (the list's folders in their order); undo step `Reorder Frame` (several: `Reorder 2 Folders`), none when the design keeps that order already; nothing recomputed |

### Folders and order of occurrences > Folders of a component's occurrences

```json
{"cmd": "reorder_folder", "component": "C0", "kind": "bodies", "folder": "Glass", "index": 0}
```

- **The order of the folders** of a list is that of their first items until
  `reorder_folder` gives them one. The design then keeps it by component and
  list (`"folder_order": {"C0": {"bodies": ["Glass", "Frame"]}}` in the
  design file, left out when no list was reordered; a build before it
  refuses a design that has one), and the `components` query lists it on
  the component (`"folder_order": {"bodies": ["Glass", "Frame"]}`). Folders
  it does not name, such as new ones, come after those it names, in the
  order of their first items. A renamed folder keeps its place; one that
  loses its last item leaves the order. A copy of the component brings the
  order. An exported script brings that of the folders it makes (sketches
  and construction). Refused: a folder the list does not have, an index
  past the end, and `components` of a component linked from another file.

### Folders and order of occurrences > The order of sibling occurrences

- The browser's folders keep their places: the application moves a row
  within its folder by placing the folder's occurrences together where its
  first one is (`with`), so that folders that were never reordered
  (`reorder_folder` above) stay in the order of their first occurrences.

### Visibility and display > Folders of the Bodies folder

- The application's browser lists a component's folders under its Bodies
  folder, before the bodies in no folder, in the order of their first
  bodies or the one `reorder_folder` gave them ([Folders of a component's
  occurrences](assemblies.md#folders-of-a-components-occurrences)), each with the bodies in it; a
  folder's eye shows whether a body in it is shown and shows or hides
  them all (their light bulbs, one undo step: `Hide Glass`; bodies that
  follow Show When stay as they are).

## Folders of sketches and construction

- `reorder_folder` changes the order of the folders ([Folders of a
  component's occurrences](assemblies.md#folders-of-a-components-occurrences)).
