{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "timeline.use_rebuilt — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-timeline.use_rebuilt.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/timeline.use_rebuilt.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "compute",
  "id": "timeline.use_rebuilt",
  "label": "Use Rebuilt Body",
  "panel": "",
  "params": "bodies?: [names of bodies kept as they were saved] (default: every one) → bodies: the bodies shown as rebuilt now; no_longer_built?: saved bodies this version no longer builds, taken away with them (all of them when `bodies` is not given, else those lying wholly in a rebuilt body); still_saved?: bodies still kept as they were saved; deleted: the features that kept them as saved, by id; failing?: [{feature, error}] (later features that worked and now fail). When a design opens and a body comes out differently from the saved one, the saved one is kept by two features (Remove <body>, <body> Saved Model), and edits of earlier features do not show in it. This deletes the two, in one undo step. A body a join keeps as one because it was saved so, though its pieces only touch, is one of these bodies too: its pieces become separate bodies and no feature is deleted",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
