{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "component.update_links — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-component.update_links.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.update_links.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"component?: id or name (default: every linked component); components?: a list of ids or names, which goes on past a design it cannot read (that one keeps its bodies, is named in failed and gets a warning); linked_bodies?: all|folder (a linked design that was itself saved without the bodies of its linked designs: which of those files are read for them; default all; folder: only files in this design's folder or the linked design's own, and a linked design reaching further is not read); allow_failing_features?: bool (default false: refuses a linked design with a failing feature; true: updates from surviving solid bodies and records failing features in warnings) — reads the linked design or STEP files again and replaces their bodies where they changed, and their part properties (part number, revision…) where the design changed them and this design did not, as one undo step; → updated, unchanged, failed ([{component, name, error}]), warnings (also features that newly fail and joints whose faces are gone or that no longer solve); a file an importer plugin read is read again by that plugin when its bytes changed, not when they did not, and not at all, with no plugin run, while it is outside the design's folder and its folder is not allowed (Preferences, General); a plugin that is gone, turned off or not the one named keeps the bodies and is named in failed; a KiCad board opened from a .kicad_pcb is read again by SolidCraft with the options it was opened with, replacing the component's bodies, under the same folder rule"
```

**0.79.0**

```json
"component?: id or name (default: every linked component); components?: a list of ids or names, which goes on past a design it cannot read (that one keeps its bodies, is named in failed and gets a warning); linked_bodies?: all|folder (a linked design that was itself saved without the bodies of its linked designs: which of those files are read for them; default all; folder: only files in this design's folder or the linked design's own, and a linked design reaching further is not read); keep_units?: bool (default false: a STEP part saved by a version that read an inch as 1 mm gets its real size; true: it keeps the size it was saved with, also where its file changed); allow_failing_features?: bool (default false: refuses a linked design with a failing feature; true: updates from surviving solid bodies and records failing features in warnings) — reads the linked design or STEP files again and replaces their bodies where they changed, and their part properties (part number, revision…) where the design changed them and this design did not, as one undo step; → updated, unchanged, failed ([{component, name, error}]), warnings (also features that newly fail and joints whose faces are gone or that no longer solve); a file an importer plugin read is read again by that plugin when its bytes changed, not when they did not, and not at all, with no plugin run, while it is outside the design's folder and its folder is not allowed (Preferences, General); a plugin that is gone, turned off or not the one named keeps the bodies and is named in failed; a KiCad board opened from a .kicad_pcb is read again by SolidCraft with the options it was opened with, replacing the component's bodies, under the same folder rule"
```

Native metadata comparison only; runtime compatibility is not verified.
