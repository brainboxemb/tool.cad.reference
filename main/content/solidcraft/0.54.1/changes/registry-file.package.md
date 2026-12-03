{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "file.package — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/registry-file.package.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/file.package.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "save",
  "id": "file.package",
  "label": "Package",
  "panel": "",
  "params": "path (a new design file, .sc as a rule; not the design's own file or one it links) — saves a copy of the design and everything it links as one plain design file to send: every linked design, and every design those link, comes in as a component with its own history, as component.break_link brings it, the links are cut, and the rebuild cache is left out (opening the file rebuilds it); imported bodies stay. The open design, its file and its linked files are not changed. A link whose history can't come in (its file is missing, unreadable or not allowed) keeps the bodies it last read and is named in not_included; format?: container|json (default: json for .json, otherwise container); compression?: fast|compact (default: compact); keep_history?: bool (default true; false: the bodies only, with no timeline, each exact B-rep or, named in as_mesh?: [body names], a mesh; quality?/chord? as the mesh exports take them) → path, bytes, brought_in, not_included, notices, breps?, meshes?, left_out?, warnings",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
