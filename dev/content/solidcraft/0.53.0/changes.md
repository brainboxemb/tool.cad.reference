{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.53.0",
  "title": "SolidCraft 0.53.0 changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

[Exact registry JSON diff](../../../solidcraft/0.53.0/changes-from-0.52.0.json)

## Registry changes from 0.52.0

18 added · 0 removed · 62 changed · 932 unchanged.

### Registry: added (18)

| Command | Change summary |
| --- | --- |
| [assembly.propagate](changes/registry-assembly.propagate.md) | New native record |
| [browser.opacity](changes/registry-browser.opacity.md) | New native record |
| [browser.show\_hidden\_at](changes/registry-browser.show_hidden_at.md) | New native record |
| [component.link\_mode](changes/registry-component.link_mode.md) | New native record |
| [file.locks](changes/registry-file.locks.md) | New native record |
| [inspect.fastener\_rationalize](changes/registry-inspect.fastener_rationalize.md) | New native record |
| [inspect.where\_used](changes/registry-inspect.where_used.md) | New native record |
| [occurrence.enable](changes/registry-occurrence.enable.md) | New native record |
| [plugin.precompile](changes/registry-plugin.precompile.md) | New native record |
| [sketch.brush\_3d](changes/registry-sketch.brush_3d.md) | New native record |
| [sketch.constraint.pierce](changes/registry-sketch.constraint.pierce.md) | New native record |
| [sketch.edit\_ink](changes/registry-sketch.edit_ink.md) | New native record |
| [sketch.erase\_ink](changes/registry-sketch.erase_ink.md) | New native record |
| [sketch.move\_ink](changes/registry-sketch.move_ink.md) | New native record |
| [sketch.paste\_ink](changes/registry-sketch.paste_ink.md) | New native record |
| [sketch.scale\_ink](changes/registry-sketch.scale_ink.md) | New native record |
| [solid.tab\_slot](changes/registry-solid.tab_slot.md) | New native record |
| [surface.offset\_curve](changes/registry-surface.offset_curve.md) | New native record |

### Registry: removed (0)

None.

### Registry: changed (62)

| Command | Change summary |
| --- | --- |
| [assembly.mass\_properties](changes/registry-assembly.mass_properties.md) | params |
| [component.break\_link](changes/registry-component.break_link.md) | params |
| [component.insert\_design](changes/registry-component.insert_design.md) | params |
| [component.links](changes/registry-component.links.md) | params |
| [component.relink](changes/registry-component.relink.md) | params |
| [component.replace\_with\_link](changes/registry-component.replace_with_link.md) | params |
| [diagnostics.crash\_reports](changes/registry-diagnostics.crash_reports.md) | params |
| [doc.open](changes/registry-doc.open.md) | params |
| [document.activate](changes/registry-document.activate.md) | params |
| [document.list](changes/registry-document.list.md) | params |
| [drawing.delete](changes/registry-drawing.delete.md) | params |
| [drawing.hole\_callout](changes/registry-drawing.hole_callout.md) | params |
| [drawing.open](changes/registry-drawing.open.md) | params |
| [drawing.view.edit](changes/registry-drawing.view.edit.md) | params |
| [drawing.view.inspect](changes/registry-drawing.view.inspect.md) | params |
| [drawing.view.projected](changes/registry-drawing.view.projected.md) | params |
| [drawing.view.projection\_for](changes/registry-drawing.view.projection_for.md) | params |
| [explode.create](changes/registry-explode.create.md) | params |
| [file.insert\_step](changes/registry-file.insert_step.md) | params |
| [frame.trim](changes/registry-frame.trim.md) | params |
| [inspect.interference](changes/registry-inspect.interference.md) | params |
| [joint.edit](changes/registry-joint.edit.md) | params |
| [joint.inspect](changes/registry-joint.inspect.md) | params |
| [joint.list](changes/registry-joint.list.md) | params |
| [joint.reach](changes/registry-joint.reach.md) | params |
| [mesh.convert](changes/registry-mesh.convert.md) | params |
| [model.faces](changes/registry-model.faces.md) | params |
| [motion.simulate](changes/registry-motion.simulate.md) | params |
| [motion.study](changes/registry-motion.study.md) | params |
| [occurrence.move](changes/registry-occurrence.move.md) | params |
| [parts.fastener](changes/registry-parts.fastener.md) | params |
| [parts.insert](changes/registry-parts.insert.md) | params |
| [selection.delete](changes/registry-selection.delete.md) | params |
| [sheet.flange](changes/registry-sheet.flange.md) | params |
| [sketch.constraint.equal](changes/registry-sketch.constraint.equal.md) | params |
| [sketch.constraint.symmetry](changes/registry-sketch.constraint.symmetry.md) | params |
| [sketch.finish](changes/registry-sketch.finish.md) | params |
| [sketch.fit\_curves\_to\_section](changes/registry-sketch.fit_curves_to_section.md) | panel |
| [sketch.include\_3d](changes/registry-sketch.include_3d.md) | panel |
| [sketch.intersect](changes/registry-sketch.intersect.md) | panel |
| [sketch.intersection\_curve](changes/registry-sketch.intersection_curve.md) | panel |
| [sketch.isoparametric\_curve](changes/registry-sketch.isoparametric_curve.md) | panel |
| [sketch.project](changes/registry-sketch.project.md) | panel |
| [sketch.project\_to\_surface](changes/registry-sketch.project_to_surface.md) | panel |
| [sketch.references](changes/registry-sketch.references.md) | params |
| [sketch.spline.control\_point](changes/registry-sketch.spline.control_point.md) | params |
| [sketch.spun\_profile](changes/registry-sketch.spun_profile.md) | panel |
| [sketch.update\_references](changes/registry-sketch.update_references.md) | params |
| [solid.extrude](changes/registry-solid.extrude.md) | params |
| [solid.loft](changes/registry-solid.loft.md) | params |
| [surface.boundary](changes/registry-surface.boundary.md) | params |
| [surface.chamfer](changes/registry-surface.chamfer.md) | params |
| [surface.extend](changes/registry-surface.extend.md) | panel, params |
| [surface.fillet](changes/registry-surface.fillet.md) | params |
| [surface.midsurface](changes/registry-surface.midsurface.md) | params |
| [surface.midsurface\_analyze](changes/registry-surface.midsurface_analyze.md) | params |
| [surface.stitch](changes/registry-surface.stitch.md) | panel |
| [surface.trim](changes/registry-surface.trim.md) | panel |
| [surface.untrim](changes/registry-surface.untrim.md) | panel |
| [timeline.edit](changes/registry-timeline.edit.md) | params |
| [timeline.suppress](changes/registry-timeline.suppress.md) | params |
| [view.pick](changes/registry-view.pick.md) | params |

[Exact typed schema JSON diff](../../../solidcraft/0.53.0/schema-changes-from-0.52.0.json)

## Typed schema changes from 0.52.0

18 added · 0 removed · 134 changed · 860 unchanged.

### Typed schema: added (18)

| Command | Change summary |
| --- | --- |
| [assembly.propagate](changes/schema-assembly.propagate.md) | New native record |
| [browser.opacity](changes/schema-browser.opacity.md) | New native record |
| [browser.show\_hidden\_at](changes/schema-browser.show_hidden_at.md) | New native record |
| [component.link\_mode](changes/schema-component.link_mode.md) | New native record |
| [file.locks](changes/schema-file.locks.md) | New native record |
| [inspect.fastener\_rationalize](changes/schema-inspect.fastener_rationalize.md) | New native record |
| [inspect.where\_used](changes/schema-inspect.where_used.md) | New native record |
| [occurrence.enable](changes/schema-occurrence.enable.md) | New native record |
| [plugin.precompile](changes/schema-plugin.precompile.md) | New native record |
| [sketch.brush\_3d](changes/schema-sketch.brush_3d.md) | New native record |
| [sketch.constraint.pierce](changes/schema-sketch.constraint.pierce.md) | New native record |
| [sketch.edit\_ink](changes/schema-sketch.edit_ink.md) | New native record |
| [sketch.erase\_ink](changes/schema-sketch.erase_ink.md) | New native record |
| [sketch.move\_ink](changes/schema-sketch.move_ink.md) | New native record |
| [sketch.paste\_ink](changes/schema-sketch.paste_ink.md) | New native record |
| [sketch.scale\_ink](changes/schema-sketch.scale_ink.md) | New native record |
| [solid.tab\_slot](changes/schema-solid.tab_slot.md) | New native record |
| [surface.offset\_curve](changes/schema-surface.offset_curve.md) | New native record |

### Typed schema: removed (0)

None.

### Typed schema: changed (134)

| Command | Change summary |
| --- | --- |
| [assembly.constraint.create](changes/schema-assembly.constraint.create.md) | output: modified (9 paths) |
| [assembly.constraint.edit](changes/schema-assembly.constraint.edit.md) | output: modified (9 paths) |
| [assembly.mass\_properties](changes/schema-assembly.mass_properties.md) | input: modified (1 paths), output: modified (1 paths) |
| [body.repair](changes/schema-body.repair.md) | output: modified (2 paths) |
| [browser.isolate](changes/schema-browser.isolate.md) | output: modified (4 paths) |
| [browser.toggle\_planes](changes/schema-browser.toggle_planes.md) | output: modified (4 paths) |
| [browser.toggle\_reference](changes/schema-browser.toggle_reference.md) | output: modified (4 paths) |
| [browser.unisolate](changes/schema-browser.unisolate.md) | output: modified (4 paths) |
| [browser.visibility](changes/schema-browser.visibility.md) | output: modified (4 paths) |
| [canvas.insert](changes/schema-canvas.insert.md) | input: modified (2 paths) |
| [component.break\_link](changes/schema-component.break_link.md) | input: modified (1 paths), output: modified (10 paths) |
| [component.capture\_position](changes/schema-component.capture_position.md) | input: modified (3 paths) |
| [component.insert\_design](changes/schema-component.insert_design.md) | input: modified (5 paths), output: modified (1 paths) |
| [component.links](changes/schema-component.links.md) | output: modified (1 paths) |
| [component.list](changes/schema-component.list.md) | output: modified (1 paths) |
| [component.paste\_new](changes/schema-component.paste_new.md) | input: modified (3 paths) |
| [component.relink](changes/schema-component.relink.md) | input: modified (2 paths) |
| [construct.plane.at\_angle](changes/schema-construct.plane.at_angle.md) | input: modified (2 paths) |
| [diagnostics.crash\_reports](changes/schema-diagnostics.crash_reports.md) | output: modified (1 paths) |
| [doc.open](changes/schema-doc.open.md) | input: modified (3 paths), output: modified (1 paths) |
| [document.activate](changes/schema-document.activate.md) | input: modified (1 paths) |
| [document.list](changes/schema-document.list.md) | output: modified (2 paths) |
| [drawing.hole\_callout](changes/schema-drawing.hole_callout.md) | input: modified (2 paths) |
| [drawing.view.edit](changes/schema-drawing.view.edit.md) | input: modified (2 paths) |
| [drawing.view.inspect](changes/schema-drawing.view.inspect.md) | output: modified (2 paths) |
| [drawing.view.projected](changes/schema-drawing.view.projected.md) | input: modified (3 paths) |
| [drawing.view.projection\_for](changes/schema-drawing.view.projection_for.md) | input: modified (3 paths), output: modified (1 paths) |
| [explode.create](changes/schema-explode.create.md) | input: modified (2 paths) |
| [file.insert\_step](changes/schema-file.insert_step.md) | input: modified (3 paths), output: modified (2 paths) |
| [file.revert\_saved](changes/schema-file.revert_saved.md) | output: modified (1 paths) |
| [form.prototype.validate](changes/schema-form.prototype.validate.md) | output: modified (5 paths) |
| [frame.member](changes/schema-frame.member.md) | input: modified (1 paths) |
| [frame.trim](changes/schema-frame.trim.md) | input: modified (4 paths) |
| [inspect.accessibility](changes/schema-inspect.accessibility.md) | input: modified (3 paths) |
| [inspect.draft](changes/schema-inspect.draft.md) | input: modified (3 paths) |
| [inspect.interference](changes/schema-inspect.interference.md) | input: modified (3 paths), output: modified (1 paths) |
| [inspect.section](changes/schema-inspect.section.md) | input: modified (2 paths) |
| [joint.as\_built](changes/schema-joint.as_built.md) | output: modified (9 paths) |
| [joint.cam](changes/schema-joint.cam.md) | output: modified (9 paths) |
| [joint.create](changes/schema-joint.create.md) | output: modified (9 paths) |
| [joint.delete](changes/schema-joint.delete.md) | output: modified (9 paths) |
| [joint.drive](changes/schema-joint.drive.md) | output: modified (9 paths) |
| [joint.edit](changes/schema-joint.edit.md) | input: modified (2 paths), output: modified (9 paths) |
| [joint.gear](changes/schema-joint.gear.md) | output: modified (9 paths) |
| [joint.inspect](changes/schema-joint.inspect.md) | output: modified (9 paths) |
| [joint.limits](changes/schema-joint.limits.md) | output: modified (9 paths) |
| [joint.list](changes/schema-joint.list.md) | output: modified (14 paths) |
| [joint.motion\_link](changes/schema-joint.motion_link.md) | output: modified (9 paths) |
| [joint.rack\_pinion](changes/schema-joint.rack_pinion.md) | output: modified (9 paths) |
| [joint.reach](changes/schema-joint.reach.md) | input: modified (2 paths), output: modified (9 paths) |
| [joint.screw](changes/schema-joint.screw.md) | output: modified (9 paths) |
| [joint.solve](changes/schema-joint.solve.md) | output: modified (9 paths) |
| [mesh.section\_stack](changes/schema-mesh.section_stack.md) | input: modified (2 paths) |
| [model.faces](changes/schema-model.faces.md) | output: modified (10 paths) |
| [motion.list](changes/schema-motion.list.md) | output: modified (4 paths) |
| [motion.simulate](changes/schema-motion.simulate.md) | input: modified (10 paths), output: modified (14 paths) |
| [motion.study](changes/schema-motion.study.md) | input: modified (2 paths) |
| [occurrence.copy](changes/schema-occurrence.copy.md) | input: modified (3 paths) |
| [occurrence.ground](changes/schema-occurrence.ground.md) | output: modified (9 paths) |
| [occurrence.move](changes/schema-occurrence.move.md) | input: modified (4 paths) |
| [parts.fastener](changes/schema-parts.fastener.md) | input: modified (9 paths), output: modified (4 paths) |
| [parts.insert](changes/schema-parts.insert.md) | input: modified (9 paths), output: modified (4 paths) |
| [plastic.boss](changes/schema-plastic.boss.md) | input: modified (2 paths) |
| [plastic.rest](changes/schema-plastic.rest.md) | input: modified (3 paths) |
| [plastic.snap\_fit](changes/schema-plastic.snap_fit.md) | input: modified (3 paths) |
| [plugin.inspect](changes/schema-plugin.inspect.md) | output: modified (2 paths) |
| [plugin.install](changes/schema-plugin.install.md) | output: modified (2 paths) |
| [plugin.list](changes/schema-plugin.list.md) | output: modified (2 paths) |
| [render.camera.fit](changes/schema-render.camera.fit.md) | output: modified (2 paths) |
| [render.camera.get](changes/schema-render.camera.get.md) | output: modified (2 paths) |
| [render.camera.set](changes/schema-render.camera.set.md) | input: modified (2 paths), output: modified (2 paths) |
| [render.library.environment.apply](changes/schema-render.library.environment.apply.md) | input: modified (3 paths) |
| [render.library.studio.apply](changes/schema-render.library.studio.apply.md) | input: modified (2 paths) |
| [render.library.studio.prepare](changes/schema-render.library.studio.prepare.md) | input: modified (2 paths) |
| [render.preflight](changes/schema-render.preflight.md) | output: modified (1 paths) |
| [render.settings.apply](changes/schema-render.settings.apply.md) | output: modified (2 paths) |
| [render.settings.capture\_hdr](changes/schema-render.settings.capture_hdr.md) | input: modified (2 paths) |
| [render.settings.set](changes/schema-render.settings.set.md) | input: modified (2 paths) |
| [selection.delete](changes/schema-selection.delete.md) | output: modified (1 paths) |
| [sheet.flange](changes/schema-sheet.flange.md) | input: modified (5 paths) |
| [sheet.hardware](changes/schema-sheet.hardware.md) | input: modified (2 paths) |
| [sheet.perforate](changes/schema-sheet.perforate.md) | input: modified (1 paths) |
| [sheet.tab](changes/schema-sheet.tab.md) | input: modified (1 paths) |
| [sketch.constraint.equal](changes/schema-sketch.constraint.equal.md) | input: modified (4 paths) |
| [sketch.constraint.symmetry](changes/schema-sketch.constraint.symmetry.md) | input: modified (3 paths), output: modified (1 paths) |
| [sketch.create](changes/schema-sketch.create.md) | input: modified (2 paths) |
| [sketch.detach\_point](changes/schema-sketch.detach_point.md) | input: modified (3 paths) |
| [sketch.finish](changes/schema-sketch.finish.md) | output: modified (2 paths) |
| [sketch.inspect](changes/schema-sketch.inspect.md) | output: modified (2 paths) |
| [sketch.isoparametric\_curve](changes/schema-sketch.isoparametric_curve.md) | input: modified (2 paths) |
| [sketch.move](changes/schema-sketch.move.md) | input: modified (2 paths) |
| [sketch.pattern.rectangular](changes/schema-sketch.pattern.rectangular.md) | input: modified (4 paths) |
| [sketch.rectangle.edge\_center](changes/schema-sketch.rectangle.edge_center.md) | input: modified (2 paths) |
| [sketch.redefine](changes/schema-sketch.redefine.md) | input: modified (2 paths) |
| [sketch.references](changes/schema-sketch.references.md) | output: modified (5 paths) |
| [sketch.spline.control\_point](changes/schema-sketch.spline.control_point.md) | input: modified (5 paths) |
| [sketch.spline.control\_point\_5](changes/schema-sketch.spline.control_point_5.md) | input: modified (2 paths) |
| [sketch.spline.fit\_point](changes/schema-sketch.spline.fit_point.md) | input: modified (1 paths) |
| [sketch.spline.fit\_tolerance](changes/schema-sketch.spline.fit_tolerance.md) | input: modified (1 paths) |
| [sketch.transform](changes/schema-sketch.transform.md) | input: modified (2 paths) |
| [sketch.update\_references](changes/schema-sketch.update_references.md) | input: modified (1 paths) |
| [solid.box](changes/schema-solid.box.md) | input: modified (4 paths) |
| [solid.cell\_grid](changes/schema-solid.cell_grid.md) | input: modified (1 paths) |
| [solid.coil](changes/schema-solid.coil.md) | input: modified (3 paths) |
| [solid.combine](changes/schema-solid.combine.md) | input: modified (9 paths), output: modified (1 paths) |
| [solid.cylinder](changes/schema-solid.cylinder.md) | input: modified (1 paths) |
| [solid.dogbone](changes/schema-solid.dogbone.md) | input: modified (2 paths) |
| [solid.draft](changes/schema-solid.draft.md) | input: modified (2 paths) |
| [solid.emboss](changes/schema-solid.emboss.md) | input: modified (1 paths) |
| [solid.extrude](changes/schema-solid.extrude.md) | input: modified (2 paths) |
| [solid.move](changes/schema-solid.move.md) | input: modified (2 paths) |
| [solid.pattern.circular](changes/schema-solid.pattern.circular.md) | input: modified (2 paths) |
| [solid.revolve](changes/schema-solid.revolve.md) | input: modified (3 paths) |
| [solid.split\_face](changes/schema-solid.split_face.md) | input: modified (2 paths) |
| [solid.sweep](changes/schema-solid.sweep.md) | input: modified (3 paths) |
| [solid.transform\_face](changes/schema-solid.transform_face.md) | input: modified (2 paths) |
| [surface.boundary](changes/schema-surface.boundary.md) | input: modified (2 paths) |
| [surface.chamfer](changes/schema-surface.chamfer.md) | input: modified (5 paths) |
| [surface.extend](changes/schema-surface.extend.md) | input: modified (1 paths) |
| [surface.extrude](changes/schema-surface.extrude.md) | input: modified (1 paths) |
| [surface.fillet](changes/schema-surface.fillet.md) | input: modified (6 paths) |
| [surface.loft](changes/schema-surface.loft.md) | input: modified (1 paths) |
| [surface.midsurface](changes/schema-surface.midsurface.md) | input: modified (4 paths) |
| [surface.midsurface\_analyze](changes/schema-surface.midsurface_analyze.md) | input: modified (3 paths), output: modified (17 paths) |
| [surface.morph](changes/schema-surface.morph.md) | input: modified (2 paths) |
| [surface.patch](changes/schema-surface.patch.md) | input: modified (1 paths) |
| [surface.revolve](changes/schema-surface.revolve.md) | input: modified (3 paths) |
| [surface.ruled](changes/schema-surface.ruled.md) | input: modified (2 paths) |
| [surface.sweep](changes/schema-surface.sweep.md) | input: modified (3 paths) |
| [timeline.delete](changes/schema-timeline.delete.md) | output: modified (1 paths) |
| [timeline.edit](changes/schema-timeline.edit.md) | output: modified (2 paths) |
| [timeline.suppress](changes/schema-timeline.suppress.md) | output: modified (2 paths) |
| [view.pick](changes/schema-view.pick.md) | input: modified (2 paths) |
| [weld.create](changes/schema-weld.create.md) | input: modified (3 paths) |
