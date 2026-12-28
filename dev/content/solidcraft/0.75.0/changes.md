{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.75.0",
  "title": "SolidCraft 0.75.0 changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

[Exact registry JSON diff](../../../solidcraft/0.75.0/changes-from-0.74.0.json)

## Registry changes from 0.74.0

11 added · 0 removed · 58 changed · 1195 unchanged.

### Registry: added (11)

| Command | Change summary |
| --- | --- |
| [design\_notes.add](changes/registry-design_notes.add.md) | New native record |
| [design\_notes.delete](changes/registry-design_notes.delete.md) | New native record |
| [design\_notes.update](changes/registry-design_notes.update.md) | New native record |
| [drawing.auto\_center\_mark.defaults](changes/registry-drawing.auto_center_mark.defaults.md) | New native record |
| [drawing.auto\_center\_mark.hide](changes/registry-drawing.auto_center_mark.hide.md) | New native record |
| [drawing.center\_line.between](changes/registry-drawing.center_line.between.md) | New native record |
| [drawing.center\_mark.align](changes/registry-drawing.center_mark.align.md) | New native record |
| [drawing.center\_style.set](changes/registry-drawing.center_style.set.md) | New native record |
| [inspect.check\_body](changes/registry-inspect.check_body.md) | New native record |
| [material.contact](changes/registry-material.contact.md) | New native record |
| [surface.convert\_to\_nurbs](changes/registry-surface.convert_to_nurbs.md) | New native record |

### Registry: removed (0)

None.

### Registry: changed (58)

| Command | Change summary |
| --- | --- |
| [annotation.check](changes/registry-annotation.check.md) | params |
| [annotation.list](changes/registry-annotation.list.md) | params |
| [body.mass](changes/registry-body.mass.md) | params |
| [component.delete](changes/registry-component.delete.md) | params |
| [component.properties](changes/registry-component.properties.md) | params |
| [design\_notes.list](changes/registry-design_notes.list.md) | params |
| [doc.open](changes/registry-doc.open.md) | params |
| [document.inspect](changes/registry-document.inspect.md) | params |
| [drawing.auto\_center\_mark.exclude](changes/registry-drawing.auto_center_mark.exclude.md) | params |
| [drawing.auto\_center\_mark.inspect](changes/registry-drawing.auto_center_mark.inspect.md) | params |
| [drawing.auto\_center\_mark.set](changes/registry-drawing.auto_center_mark.set.md) | params |
| [drawing.center\_mark.edit](changes/registry-drawing.center_mark.edit.md) | params |
| [drawing.check](changes/registry-drawing.check.md) | params |
| [drawing.datum](changes/registry-drawing.datum.md) | disabled\_reason, planned |
| [drawing.dimension.add](changes/registry-drawing.dimension.add.md) | params |
| [drawing.dimension.edit](changes/registry-drawing.dimension.edit.md) | params |
| [drawing.dimension.repair](changes/registry-drawing.dimension.repair.md) | params |
| [drawing.gdt](changes/registry-drawing.gdt.md) | disabled\_reason, planned |
| [drawing.gdt.datum.add](changes/registry-drawing.gdt.datum.add.md) | params |
| [drawing.gdt.datum.edit](changes/registry-drawing.gdt.datum.edit.md) | params |
| [drawing.gdt.datum.inspect](changes/registry-drawing.gdt.datum.inspect.md) | params |
| [drawing.gdt.frame.add](changes/registry-drawing.gdt.frame.add.md) | params |
| [drawing.gdt.frame.edit](changes/registry-drawing.gdt.frame.edit.md) | params |
| [drawing.gdt.frame.inspect](changes/registry-drawing.gdt.frame.inspect.md) | params |
| [drawing.hole\_callout](changes/registry-drawing.hole_callout.md) | params |
| [drawing.inspect](changes/registry-drawing.inspect.md) | params |
| [drawing.note.add](changes/registry-drawing.note.add.md) | params |
| [drawing.note.edit](changes/registry-drawing.note.edit.md) | params |
| [drawing.revision.add](changes/registry-drawing.revision.add.md) | params |
| [drawing.revision.edit](changes/registry-drawing.revision.edit.md) | params |
| [drawing.set](changes/registry-drawing.set.md) | params |
| [edit.checkpoint](changes/registry-edit.checkpoint.md) | params |
| [file.export\_step](changes/registry-file.export_step.md) | params |
| [file.insert\_step](changes/registry-file.insert_step.md) | params |
| [form.prototype.topology](changes/registry-form.prototype.topology.md) | params |
| [form.prototype.weld](changes/registry-form.prototype.weld.md) | params |
| [joint.as\_built](changes/registry-joint.as_built.md) | params |
| [joint.create](changes/registry-joint.create.md) | params |
| [joint.origin](changes/registry-joint.origin.md) | params |
| [joint.reach](changes/registry-joint.reach.md) | params |
| [material.inspect](changes/registry-material.inspect.md) | params |
| [mesh.convert](changes/registry-mesh.convert.md) | params |
| [mesh.reduce](changes/registry-mesh.reduce.md) | params |
| [occurrence.properties](changes/registry-occurrence.properties.md) | params |
| [sheet.recognize](changes/registry-sheet.recognize.md) | params |
| [sheet.refold](changes/registry-sheet.refold.md) | params |
| [sheet.unfold](changes/registry-sheet.unfold.md) | params |
| [sketch.constraint.symmetry](changes/registry-sketch.constraint.symmetry.md) | params |
| [solid.loft](changes/registry-solid.loft.md) | params |
| [solid.rib](changes/registry-solid.rib.md) | params |
| [solid.web](changes/registry-solid.web.md) | params |
| [surface.loft](changes/registry-surface.loft.md) | params |
| [surface.match](changes/registry-surface.match.md) | params |
| [surface.stitch](changes/registry-surface.stitch.md) | params |
| [timeline.export\_script](changes/registry-timeline.export_script.md) | params |
| [timeline.group](changes/registry-timeline.group.md) | label |
| [timeline.move\_to\_group](changes/registry-timeline.move_to_group.md) | label, params |
| [view.normal\_to](changes/registry-view.normal_to.md) | params |

[Exact typed schema JSON diff](../../../solidcraft/0.75.0/schema-changes-from-0.74.0.json)

## Typed schema changes from 0.74.0

11 added · 0 removed · 149 changed · 1104 unchanged.

### Typed schema: added (11)

| Command | Change summary |
| --- | --- |
| [design\_notes.add](changes/schema-design_notes.add.md) | New native record |
| [design\_notes.delete](changes/schema-design_notes.delete.md) | New native record |
| [design\_notes.update](changes/schema-design_notes.update.md) | New native record |
| [drawing.auto\_center\_mark.defaults](changes/schema-drawing.auto_center_mark.defaults.md) | New native record |
| [drawing.auto\_center\_mark.hide](changes/schema-drawing.auto_center_mark.hide.md) | New native record |
| [drawing.center\_line.between](changes/schema-drawing.center_line.between.md) | New native record |
| [drawing.center\_mark.align](changes/schema-drawing.center_mark.align.md) | New native record |
| [drawing.center\_style.set](changes/schema-drawing.center_style.set.md) | New native record |
| [inspect.check\_body](changes/schema-inspect.check_body.md) | New native record |
| [material.contact](changes/schema-material.contact.md) | New native record |
| [surface.convert\_to\_nurbs](changes/schema-surface.convert_to_nurbs.md) | New native record |

### Typed schema: removed (0)

None.

### Typed schema: changed (149)

| Command | Change summary |
| --- | --- |
| [annotation.check](changes/schema-annotation.check.md) | output: modified (2 paths) |
| [annotation.datum.add](changes/schema-annotation.datum.add.md) | output: modified (4 paths) |
| [annotation.datum.inspect](changes/schema-annotation.datum.inspect.md) | output: modified (4 paths) |
| [annotation.frame.add](changes/schema-annotation.frame.add.md) | output: modified (4 paths) |
| [annotation.frame.inspect](changes/schema-annotation.frame.inspect.md) | output: modified (4 paths) |
| [annotation.list](changes/schema-annotation.list.md) | output: modified (4 paths) |
| [assembly.constraint.create](changes/schema-assembly.constraint.create.md) | input: modified (1 paths) |
| [body.mass](changes/schema-body.mass.md) | input: modified (5 paths), output: modified (1 paths) |
| [component.delete](changes/schema-component.delete.md) | input: modified (7 paths), output: modified (1 paths) |
| [component.properties](changes/schema-component.properties.md) | input: modified (9 paths), output: modified (7 paths) |
| [design\_notes.list](changes/schema-design_notes.list.md) | output: modified (4 paths) |
| [document.inspect](changes/schema-document.inspect.md) | output: modified (1 paths) |
| [drawing.auto\_center\_mark.exclude](changes/schema-drawing.auto_center_mark.exclude.md) | output: modified (5 paths) |
| [drawing.auto\_center\_mark.include](changes/schema-drawing.auto_center_mark.include.md) | output: modified (5 paths) |
| [drawing.auto\_center\_mark.inspect](changes/schema-drawing.auto_center_mark.inspect.md) | output: modified (5 paths) |
| [drawing.auto\_center\_mark.set](changes/schema-drawing.auto_center_mark.set.md) | input: modified (3 paths), output: modified (5 paths) |
| [drawing.balloon.repair](changes/schema-drawing.balloon.repair.md) | input: modified (1 paths) |
| [drawing.center\_mark.edit](changes/schema-drawing.center_mark.edit.md) | input: modified (1 paths) |
| [drawing.check](changes/schema-drawing.check.md) | output: modified (1 paths) |
| [drawing.dimension.add](changes/schema-drawing.dimension.add.md) | input: modified (9 paths) |
| [drawing.dimension.attach](changes/schema-drawing.dimension.attach.md) | input: modified (2 paths) |
| [drawing.dimension.edit](changes/schema-drawing.dimension.edit.md) | input: modified (6 paths) |
| [drawing.dimension.repair](changes/schema-drawing.dimension.repair.md) | input: modified (3 paths) |
| [drawing.export](changes/schema-drawing.export.md) | output: modified (1 paths) |
| [drawing.gdt.datum.add](changes/schema-drawing.gdt.datum.add.md) | output: modified (3 paths) |
| [drawing.gdt.datum.edit](changes/schema-drawing.gdt.datum.edit.md) | output: modified (3 paths) |
| [drawing.gdt.datum.inspect](changes/schema-drawing.gdt.datum.inspect.md) | output: modified (3 paths) |
| [drawing.gdt.datum.remove](changes/schema-drawing.gdt.datum.remove.md) | output: modified (3 paths) |
| [drawing.gdt.frame.add](changes/schema-drawing.gdt.frame.add.md) | output: modified (3 paths) |
| [drawing.gdt.frame.edit](changes/schema-drawing.gdt.frame.edit.md) | output: modified (3 paths) |
| [drawing.gdt.frame.inspect](changes/schema-drawing.gdt.frame.inspect.md) | output: modified (3 paths) |
| [drawing.gdt.frame.remove](changes/schema-drawing.gdt.frame.remove.md) | output: modified (3 paths) |
| [drawing.note.add](changes/schema-drawing.note.add.md) | input: modified (7 paths) |
| [drawing.note.edit](changes/schema-drawing.note.edit.md) | input: modified (6 paths) |
| [drawing.print](changes/schema-drawing.print.md) | output: modified (1 paths) |
| [drawing.set](changes/schema-drawing.set.md) | input: modified (3 paths) |
| [drawing.sheet.add](changes/schema-drawing.sheet.add.md) | input: modified (2 paths) |
| [drawing.sheet.set](changes/schema-drawing.sheet.set.md) | input: modified (2 paths) |
| [drawing.symbol.place](changes/schema-drawing.symbol.place.md) | input: modified (5 paths) |
| [drawing.view.inspect](changes/schema-drawing.view.inspect.md) | output: modified (2 paths) |
| [edit.checkpoint](changes/schema-edit.checkpoint.md) | input: modified (2 paths), output: modified (1 paths) |
| [edit.restore\_checkpoint](changes/schema-edit.restore_checkpoint.md) | output: modified (1 paths) |
| [file.export\_step](changes/schema-file.export_step.md) | input: modified (2 paths) |
| [file.insert\_step](changes/schema-file.insert_step.md) | input: modified (1 paths) |
| [form.edit](changes/schema-form.edit.md) | output: modified (2 paths) |
| [form.edit\_face](changes/schema-form.edit_face.md) | output: modified (2 paths) |
| [form.edit\_face.move](changes/schema-form.edit_face.move.md) | output: modified (2 paths) |
| [form.extrude](changes/schema-form.extrude.md) | output: modified (2 paths) |
| [form.pipe](changes/schema-form.pipe.md) | output: modified (2 paths) |
| [form.prototype.close](changes/schema-form.prototype.close.md) | output: modified (2 paths) |
| [form.prototype.create](changes/schema-form.prototype.create.md) | output: modified (2 paths) |
| [form.prototype.detach\_surface](changes/schema-form.prototype.detach_surface.md) | output: modified (2 paths) |
| [form.prototype.extrude\_drag](changes/schema-form.prototype.extrude_drag.md) | output: modified (2 paths) |
| [form.prototype.freeze](changes/schema-form.prototype.freeze.md) | output: modified (2 paths) |
| [form.prototype.insert\_edge](changes/schema-form.prototype.insert_edge.md) | output: modified (2 paths) |
| [form.prototype.insert\_loop](changes/schema-form.prototype.insert_loop.md) | output: modified (2 paths) |
| [form.prototype.insert\_points](changes/schema-form.prototype.insert_points.md) | output: modified (2 paths) |
| [form.prototype.inspect](changes/schema-form.prototype.inspect.md) | output: modified (2 paths) |
| [form.prototype.interpolate](changes/schema-form.prototype.interpolate.md) | output: modified (2 paths) |
| [form.prototype.isolate](changes/schema-form.prototype.isolate.md) | output: modified (2 paths) |
| [form.prototype.make\_circular](changes/schema-form.prototype.make_circular.md) | output: modified (2 paths) |
| [form.prototype.make\_symmetric](changes/schema-form.prototype.make_symmetric.md) | output: modified (2 paths) |
| [form.prototype.match](changes/schema-form.prototype.match.md) | output: modified (2 paths) |
| [form.prototype.parameters](changes/schema-form.prototype.parameters.md) | output: modified (2 paths) |
| [form.prototype.project](changes/schema-form.prototype.project.md) | output: modified (2 paths) |
| [form.prototype.pull](changes/schema-form.prototype.pull.md) | output: modified (2 paths) |
| [form.prototype.quality](changes/schema-form.prototype.quality.md) | output: modified (2 paths) |
| [form.prototype.redo](changes/schema-form.prototype.redo.md) | output: modified (2 paths) |
| [form.prototype.refine](changes/schema-form.prototype.refine.md) | output: modified (2 paths) |
| [form.prototype.set\_surface\_vertices](changes/schema-form.prototype.set_surface_vertices.md) | output: modified (2 paths) |
| [form.prototype.set\_vertices](changes/schema-form.prototype.set_vertices.md) | output: modified (2 paths) |
| [form.prototype.smooth](changes/schema-form.prototype.smooth.md) | output: modified (2 paths) |
| [form.prototype.symmetry](changes/schema-form.prototype.symmetry.md) | output: modified (2 paths) |
| [form.prototype.tool.apply](changes/schema-form.prototype.tool.apply.md) | output: modified (2 paths) |
| [form.prototype.tool.begin](changes/schema-form.prototype.tool.begin.md) | output: modified (2 paths) |
| [form.prototype.tool.cancel](changes/schema-form.prototype.tool.cancel.md) | output: modified (2 paths) |
| [form.prototype.tool.preview](changes/schema-form.prototype.tool.preview.md) | input: modified (6 paths), output: modified (2 paths) |
| [form.prototype.topology](changes/schema-form.prototype.topology.md) | input: modified (1 paths), output: modified (2 paths) |
| [form.prototype.transform](changes/schema-form.prototype.transform.md) | output: modified (2 paths) |
| [form.prototype.undo](changes/schema-form.prototype.undo.md) | output: modified (2 paths) |
| [form.prototype.unweld](changes/schema-form.prototype.unweld.md) | output: modified (2 paths) |
| [form.prototype.weld](changes/schema-form.prototype.weld.md) | input: modified (5 paths), output: modified (2 paths) |
| [form.surface](changes/schema-form.surface.md) | output: modified (2 paths) |
| [joint.as\_built](changes/schema-joint.as_built.md) | input: modified (2 paths) |
| [joint.cam](changes/schema-joint.cam.md) | input: modified (1 paths) |
| [joint.create](changes/schema-joint.create.md) | input: modified (1 paths) |
| [joint.origin](changes/schema-joint.origin.md) | input: modified (3 paths) |
| [joint.reach](changes/schema-joint.reach.md) | output: modified (2 paths) |
| [layout.apply](changes/schema-layout.apply.md) | output: modified (1 paths) |
| [layout.delete](changes/schema-layout.delete.md) | output: modified (1 paths) |
| [layout.get](changes/schema-layout.get.md) | output: modified (1 paths) |
| [layout.reset](changes/schema-layout.reset.md) | output: modified (1 paths) |
| [layout.save](changes/schema-layout.save.md) | output: modified (1 paths) |
| [layout.workspace.select](changes/schema-layout.workspace.select.md) | output: modified (1 paths) |
| [material.inspect](changes/schema-material.inspect.md) | input: modified (1 paths), output: modified (3 paths) |
| [mesh.convert](changes/schema-mesh.convert.md) | input: modified (1 paths) |
| [mesh.reduce](changes/schema-mesh.reduce.md) | input: modified (1 paths) |
| [occurrence.align](changes/schema-occurrence.align.md) | input: modified (1 paths) |
| [occurrence.properties](changes/schema-occurrence.properties.md) | input: modified (9 paths), output: modified (7 paths) |
| [panel.action](changes/schema-panel.action.md) | output: modified (1 paths) |
| [panel.activate](changes/schema-panel.activate.md) | output: modified (1 paths) |
| [panel.close](changes/schema-panel.close.md) | output: modified (1 paths) |
| [panel.collapse](changes/schema-panel.collapse.md) | output: modified (1 paths) |
| [panel.dismiss](changes/schema-panel.dismiss.md) | output: modified (1 paths) |
| [panel.float](changes/schema-panel.float.md) | output: modified (1 paths) |
| [panel.focus](changes/schema-panel.focus.md) | output: modified (1 paths) |
| [panel.focus.next](changes/schema-panel.focus.next.md) | output: modified (1 paths) |
| [panel.focus.previous](changes/schema-panel.focus.previous.md) | output: modified (1 paths) |
| [panel.list](changes/schema-panel.list.md) | output: modified (1 paths) |
| [panel.move](changes/schema-panel.move.md) | output: modified (1 paths) |
| [panel.move.next\_zone](changes/schema-panel.move.next_zone.md) | output: modified (1 paths) |
| [panel.native\_close](changes/schema-panel.native_close.md) | output: modified (1 paths) |
| [panel.open](changes/schema-panel.open.md) | output: modified (1 paths) |
| [panel.peek](changes/schema-panel.peek.md) | output: modified (1 paths) |
| [panel.popout](changes/schema-panel.popout.md) | output: modified (1 paths) |
| [panel.reset\_pair](changes/schema-panel.reset_pair.md) | output: modified (1 paths) |
| [panel.resize](changes/schema-panel.resize.md) | output: modified (1 paths) |
| [panel.resize\_pair](changes/schema-panel.resize_pair.md) | output: modified (1 paths) |
| [panel.sash.down](changes/schema-panel.sash.down.md) | output: modified (1 paths) |
| [panel.sash.left](changes/schema-panel.sash.left.md) | output: modified (1 paths) |
| [panel.sash.reset](changes/schema-panel.sash.reset.md) | output: modified (1 paths) |
| [panel.sash.right](changes/schema-panel.sash.right.md) | output: modified (1 paths) |
| [panel.sash.up](changes/schema-panel.sash.up.md) | output: modified (1 paths) |
| [panel.toggle](changes/schema-panel.toggle.md) | output: modified (1 paths) |
| [sheet.flange](changes/schema-sheet.flange.md) | input: modified (1 paths) |
| [sheet.fold](changes/schema-sheet.fold.md) | input: modified (1 paths) |
| [sheet.hem](changes/schema-sheet.hem.md) | input: modified (1 paths) |
| [sheet.jog](changes/schema-sheet.jog.md) | input: modified (1 paths) |
| [sheet.perforate](changes/schema-sheet.perforate.md) | input: modified (1 paths) |
| [sheet.recognize](changes/schema-sheet.recognize.md) | input: modified (1 paths) |
| [sheet.refold](changes/schema-sheet.refold.md) | input: modified (1 paths) |
| [sheet.unfold](changes/schema-sheet.unfold.md) | input: modified (1 paths) |
| [sketch.constraint.symmetry](changes/schema-sketch.constraint.symmetry.md) | input: modified (4 paths) |
| [solid.align](changes/schema-solid.align.md) | input: modified (1 paths) |
| [solid.combine](changes/schema-solid.combine.md) | input: modified (1 paths) |
| [solid.rib](changes/schema-solid.rib.md) | input: modified (1 paths) |
| [solid.web](changes/schema-solid.web.md) | input: modified (1 paths) |
| [surface.loft](changes/schema-surface.loft.md) | input: modified (1 paths) |
| [timeline.move\_to\_group](changes/schema-timeline.move_to_group.md) | input: modified (1 paths) |
| [view.apply](changes/schema-view.apply.md) | output: modified (1 paths) |
| [view.back](changes/schema-view.back.md) | output: modified (1 paths) |
| [view.bottom](changes/schema-view.bottom.md) | output: modified (1 paths) |
| [view.front](changes/schema-view.front.md) | output: modified (1 paths) |
| [view.isometric](changes/schema-view.isometric.md) | output: modified (1 paths) |
| [view.left](changes/schema-view.left.md) | output: modified (1 paths) |
| [view.navigator](changes/schema-view.navigator.md) | input: modified (1 paths), output: modified (1 paths) |
| [view.normal\_to](changes/schema-view.normal_to.md) | input: modified (3 paths), output: modified (3 paths) |
| [view.right](changes/schema-view.right.md) | output: modified (1 paths) |
| [view.top](changes/schema-view.top.md) | output: modified (1 paths) |
