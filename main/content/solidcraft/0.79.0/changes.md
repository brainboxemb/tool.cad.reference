{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.79.0",
  "title": "SolidCraft 0.79.0 changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

[Exact registry JSON diff](../../../solidcraft/0.79.0/changes-from-0.77.0.json)

## Registry changes from 0.77.0

33 added · 0 removed · 159 changed · 1112 unchanged.

### Registry: added (33)

| Command | Change summary |
| --- | --- |
| [annotation.check.audit](changes/registry-annotation.check.audit.md) | New native record |
| [annotation.check.compare](changes/registry-annotation.check.compare.md) | New native record |
| [annotation.datum\_system.list](changes/registry-annotation.datum_system.list.md) | New native record |
| [annotation.graphics.read](changes/registry-annotation.graphics.read.md) | New native record |
| [annotation.zone.save\_check](changes/registry-annotation.zone.save_check.md) | New native record |
| [body.visual\_style](changes/registry-body.visual_style.md) | New native record |
| [browser.name\_order](changes/registry-browser.name_order.md) | New native record |
| [browser.see\_through](changes/registry-browser.see_through.md) | New native record |
| [browser.toggle\_bodies](changes/registry-browser.toggle_bodies.md) | New native record |
| [canvas.check\_dimensions](changes/registry-canvas.check_dimensions.md) | New native record |
| [drawing.dimension.compare](changes/registry-drawing.dimension.compare.md) | New native record |
| [drawing.sketch.line\_weight](changes/registry-drawing.sketch.line_weight.md) | New native record |
| [file.export\_parts](changes/registry-file.export_parts.md) | New native record |
| [form.prototype.edit\_curve](changes/registry-form.prototype.edit_curve.md) | New native record |
| [inspect.section.curves](changes/registry-inspect.section.curves.md) | New native record |
| [inspect.undercuts](changes/registry-inspect.undercuts.md) | New native record |
| [inspect.value\_at](changes/registry-inspect.value_at.md) | New native record |
| [measurement.add](changes/registry-measurement.add.md) | New native record |
| [measurement.delete](changes/registry-measurement.delete.md) | New native record |
| [measurement.edit](changes/registry-measurement.edit.md) | New native record |
| [measurement.list](changes/registry-measurement.list.md) | New native record |
| [motion.motor\_check](changes/registry-motion.motor_check.md) | New native record |
| [occurrence.rename](changes/registry-occurrence.rename.md) | New native record |
| [route.guide](changes/registry-route.guide.md) | New native record |
| [select.same\_surface](changes/registry-select.same_surface.md) | New native record |
| [sketch.snap.hold](changes/registry-sketch.snap.hold.md) | New native record |
| [tab.view.preview\_selection](changes/registry-tab.view.preview_selection.md) | New native record |
| [timeline.inspect\_pick](changes/registry-timeline.inspect_pick.md) | New native record |
| [tolerance.study.evaluate](changes/registry-tolerance.study.evaluate.md) | New native record |
| [tolerance.study.simulate](changes/registry-tolerance.study.simulate.md) | New native record |
| [view.body\_styles](changes/registry-view.body_styles.md) | New native record |
| [view.roll\_left](changes/registry-view.roll_left.md) | New native record |
| [view.roll\_right](changes/registry-view.roll_right.md) | New native record |

### Registry: removed (0)

None.

### Registry: changed (159)

| Command | Change summary |
| --- | --- |
| [annotation.check](changes/registry-annotation.check.md) | params |
| [annotation.frame.add](changes/registry-annotation.frame.add.md) | params |
| [annotation.frame.edit](changes/registry-annotation.frame.edit.md) | params |
| [annotation.zone.check](changes/registry-annotation.zone.check.md) | params |
| [appearance.assign](changes/registry-appearance.assign.md) | params |
| [assembly.drag\_scope](changes/registry-assembly.drag_scope.md) | params |
| [assembly.mass\_properties](changes/registry-assembly.mass_properties.md) | icon |
| [body.mass](changes/registry-body.mass.md) | icon |
| [browser.visibility](changes/registry-browser.visibility.md) | params |
| [component.break\_link](changes/registry-component.break_link.md) | params |
| [component.capture\_position](changes/registry-component.capture_position.md) | params |
| [component.from\_bodies](changes/registry-component.from_bodies.md) | params |
| [component.links](changes/registry-component.links.md) | params |
| [component.mirror](changes/registry-component.mirror.md) | params |
| [component.physical\_override](changes/registry-component.physical_override.md) | icon |
| [component.properties](changes/registry-component.properties.md) | icon |
| [component.update\_links](changes/registry-component.update_links.md) | params |
| [construct.axis.normal\_to\_face](changes/registry-construct.axis.normal_to_face.md) | params |
| [construct.plane.along\_path](changes/registry-construct.plane.along_path.md) | params |
| [construct.plane.at\_angle](changes/registry-construct.plane.at_angle.md) | params |
| [construct.plane.axis\_point](changes/registry-construct.plane.axis_point.md) | params |
| [construct.plane.midplane](changes/registry-construct.plane.midplane.md) | params |
| [construct.plane.offset](changes/registry-construct.plane.offset.md) | params |
| [construct.plane.perpendicular](changes/registry-construct.plane.perpendicular.md) | params |
| [construct.plane.square\_to\_line](changes/registry-construct.plane.square_to_line.md) | params |
| [construct.plane.tangent](changes/registry-construct.plane.tangent.md) | params |
| [construct.plane.three\_points](changes/registry-construct.plane.three_points.md) | params |
| [construct.plane.two\_edges](changes/registry-construct.plane.two_edges.md) | params |
| [doc.open](changes/registry-doc.open.md) | params |
| [doc.recover](changes/registry-doc.recover.md) | params |
| [drawing.center\_circle.add](changes/registry-drawing.center_circle.add.md) | params |
| [drawing.center\_circle.edit](changes/registry-drawing.center_circle.edit.md) | params |
| [drawing.center\_marks.from\_holes](changes/registry-drawing.center_marks.from_holes.md) | params |
| [drawing.check](changes/registry-drawing.check.md) | params |
| [drawing.create](changes/registry-drawing.create.md) | params |
| [drawing.dimension.add](changes/registry-drawing.dimension.add.md) | params |
| [drawing.dimension.attach](changes/registry-drawing.dimension.attach.md) | params |
| [drawing.dimension.edit](changes/registry-drawing.dimension.edit.md) | params |
| [drawing.dimension.from\_model](changes/registry-drawing.dimension.from_model.md) | params |
| [drawing.dimension.inspect](changes/registry-drawing.dimension.inspect.md) | params |
| [drawing.dimension.repair](changes/registry-drawing.dimension.repair.md) | params |
| [drawing.gdt.frame.add](changes/registry-drawing.gdt.frame.add.md) | params |
| [drawing.gdt.frame.edit](changes/registry-drawing.gdt.frame.edit.md) | params |
| [drawing.inspect](changes/registry-drawing.inspect.md) | params |
| [drawing.note.add](changes/registry-drawing.note.add.md) | params |
| [drawing.note.edit](changes/registry-drawing.note.edit.md) | params |
| [drawing.scene.hit](changes/registry-drawing.scene.hit.md) | params |
| [drawing.set](changes/registry-drawing.set.md) | params |
| [drawing.sheet.add](changes/registry-drawing.sheet.add.md) | params |
| [drawing.sheet.set](changes/registry-drawing.sheet.set.md) | params |
| [drawing.sketch.inspect](changes/registry-drawing.sketch.inspect.md) | params |
| [drawing.table.edit](changes/registry-drawing.table.edit.md) | params |
| [drawing.view.auxiliary](changes/registry-drawing.view.auxiliary.md) | params |
| [drawing.view.base](changes/registry-drawing.view.base.md) | params |
| [drawing.view.edit](changes/registry-drawing.view.edit.md) | params |
| [drawing.view.flat](changes/registry-drawing.view.flat.md) | params |
| [drawing.view.inspect](changes/registry-drawing.view.inspect.md) | params |
| [drawing.view.projected](changes/registry-drawing.view.projected.md) | params |
| [drawing.view.snapshot](changes/registry-drawing.view.snapshot.md) | params |
| [file.export](changes/registry-file.export.md) | params |
| [file.export\_step](changes/registry-file.export_step.md) | params |
| [file.insert\_step](changes/registry-file.insert_step.md) | params |
| [file.new](changes/registry-file.new.md) | params |
| [form.prototype.insert\_points](changes/registry-form.prototype.insert_points.md) | params |
| [form.prototype.tool.preview](changes/registry-form.prototype.tool.preview.md) | params |
| [form.prototype.topology](changes/registry-form.prototype.topology.md) | params |
| [frame.end\_plate](changes/registry-frame.end_plate.md) | params |
| [frame.end\_plate.inspect](changes/registry-frame.end_plate.inspect.md) | params |
| [frame.end\_plate.split](changes/registry-frame.end_plate.split.md) | params |
| [frame.member](changes/registry-frame.member.md) | params |
| [frame.profile.insert](changes/registry-frame.profile.insert.md) | params |
| [frame.profile.list](changes/registry-frame.profile.list.md) | params |
| [frame.profile.properties](changes/registry-frame.profile.properties.md) | params |
| [inspect.clearance](changes/registry-inspect.clearance.md) | params |
| [inspect.compare](changes/registry-inspect.compare.md) | params |
| [inspect.measure](changes/registry-inspect.measure.md) | params |
| [inspect.parameter\_variants](changes/registry-inspect.parameter_variants.md) | params |
| [inspect.section](changes/registry-inspect.section.md) | params |
| [inspect.section.list](changes/registry-inspect.section.list.md) | params |
| [inspect.section.measure](changes/registry-inspect.section.measure.md) | params |
| [inspect.zebra](changes/registry-inspect.zebra.md) | params |
| [joint.create](changes/registry-joint.create.md) | params |
| [joint.edit](changes/registry-joint.edit.md) | params |
| [joint.origin](changes/registry-joint.origin.md) | params |
| [joint.sweep](changes/registry-joint.sweep.md) | params |
| [model.edges](changes/registry-model.edges.md) | params |
| [model.faces](changes/registry-model.faces.md) | params |
| [motion.simulate](changes/registry-motion.simulate.md) | params |
| [motion.study](changes/registry-motion.study.md) | params |
| [occurrence.copy](changes/registry-occurrence.copy.md) | params |
| [occurrence.move](changes/registry-occurrence.move.md) | params |
| [occurrence.properties](changes/registry-occurrence.properties.md) | icon |
| [parameters.change](changes/registry-parameters.change.md) | params |
| [parts.insert](changes/registry-parts.insert.md) | params |
| [parts.library](changes/registry-parts.library.md) | params |
| [render.batch](changes/registry-render.batch.md) | params |
| [render.library.surface.unbind](changes/registry-render.library.surface.unbind.md) | params |
| [route.create](changes/registry-route.create.md) | params |
| [route.edit](changes/registry-route.edit.md) | params |
| [route.list](changes/registry-route.list.md) | params |
| [selection.delete](changes/registry-selection.delete.md) | params |
| [sketch.constraint.equal](changes/registry-sketch.constraint.equal.md) | params |
| [sketch.construction\_line](changes/registry-sketch.construction_line.md) | params |
| [sketch.construction\_line.angle](changes/registry-sketch.construction_line.angle.md) | params |
| [sketch.construction\_line.bisector](changes/registry-sketch.construction_line.bisector.md) | params |
| [sketch.construction\_line.horizontal](changes/registry-sketch.construction_line.horizontal.md) | params |
| [sketch.construction\_line.parallel](changes/registry-sketch.construction_line.parallel.md) | params |
| [sketch.construction\_line.perpendicular](changes/registry-sketch.construction_line.perpendicular.md) | params |
| [sketch.construction\_line.tangent\_at](changes/registry-sketch.construction_line.tangent_at.md) | params |
| [sketch.construction\_line.tangent\_external](changes/registry-sketch.construction_line.tangent_external.md) | params |
| [sketch.construction\_line.tangent\_two](changes/registry-sketch.construction_line.tangent_two.md) | params |
| [sketch.construction\_line.vertical](changes/registry-sketch.construction_line.vertical.md) | params |
| [sketch.create](changes/registry-sketch.create.md) | params |
| [sketch.dimension](changes/registry-sketch.dimension.md) | params |
| [sketch.edit\_text](changes/registry-sketch.edit_text.md) | params |
| [sketch.equation\_curve](changes/registry-sketch.equation_curve.md) | params |
| [sketch.equation\_curve.edit](changes/registry-sketch.equation_curve.edit.md) | params |
| [sketch.extend](changes/registry-sketch.extend.md) | params |
| [sketch.insert\_svg](changes/registry-sketch.insert_svg.md) | params |
| [sketch.intersect](changes/registry-sketch.intersect.md) | params |
| [sketch.project\_to\_surface](changes/registry-sketch.project_to_surface.md) | params |
| [sketch.redefine](changes/registry-sketch.redefine.md) | params |
| [sketch.slot.overall](changes/registry-sketch.slot.overall.md) | params |
| [sketch.spline.fit\_point](changes/registry-sketch.spline.fit_point.md) | params |
| [sketch.text](changes/registry-sketch.text.md) | params |
| [solid.chamfer](changes/registry-solid.chamfer.md) | params |
| [solid.convert\_blend](changes/registry-solid.convert_blend.md) | params |
| [solid.extrude](changes/registry-solid.extrude.md) | params |
| [solid.fillet](changes/registry-solid.fillet.md) | params |
| [solid.hole](changes/registry-solid.hole.md) | params |
| [solid.mirror](changes/registry-solid.mirror.md) | params |
| [solid.offset\_face](changes/registry-solid.offset_face.md) | params |
| [solid.pattern.circular](changes/registry-solid.pattern.circular.md) | params |
| [solid.pattern.path](changes/registry-solid.pattern.path.md) | params |
| [solid.pattern.rectangular](changes/registry-solid.pattern.rectangular.md) | params |
| [solid.rib](changes/registry-solid.rib.md) | params |
| [solid.sweep](changes/registry-solid.sweep.md) | params |
| [solid.tab\_slot](changes/registry-solid.tab_slot.md) | params |
| [solid.thread](changes/registry-solid.thread.md) | params |
| [solid.web](changes/registry-solid.web.md) | params |
| [surface.boundary](changes/registry-surface.boundary.md) | params |
| [surface.extend](changes/registry-surface.extend.md) | params |
| [surface.extrude](changes/registry-surface.extrude.md) | params |
| [surface.match](changes/registry-surface.match.md) | params |
| [surface.patch](changes/registry-surface.patch.md) | params |
| [surface.sweep](changes/registry-surface.sweep.md) | params |
| [timeline.add](changes/registry-timeline.add.md) | params |
| [timeline.delete](changes/registry-timeline.delete.md) | params |
| [timeline.dependents](changes/registry-timeline.dependents.md) | params |
| [timeline.edit](changes/registry-timeline.edit.md) | params |
| [timeline.export\_script](changes/registry-timeline.export_script.md) | params |
| [timeline.inspect](changes/registry-timeline.inspect.md) | params |
| [timeline.move\_many](changes/registry-timeline.move_many.md) | params |
| [timeline.redefine](changes/registry-timeline.redefine.md) | params |
| [timeline.reorder](changes/registry-timeline.reorder.md) | params |
| [timeline.reorder\_many](changes/registry-timeline.reorder_many.md) | params |
| [timeline.suppress](changes/registry-timeline.suppress.md) | params |
| [view.normal\_to](changes/registry-view.normal_to.md) | params |
| [view.visual\_style](changes/registry-view.visual_style.md) | params |

[Exact typed schema JSON diff](../../../solidcraft/0.79.0/schema-changes-from-0.77.0.json)

## Typed schema changes from 0.77.0

33 added · 0 removed · 387 changed · 884 unchanged.

### Typed schema: added (33)

| Command | Change summary |
| --- | --- |
| [annotation.check.audit](changes/schema-annotation.check.audit.md) | New native record |
| [annotation.check.compare](changes/schema-annotation.check.compare.md) | New native record |
| [annotation.datum\_system.list](changes/schema-annotation.datum_system.list.md) | New native record |
| [annotation.graphics.read](changes/schema-annotation.graphics.read.md) | New native record |
| [annotation.zone.save\_check](changes/schema-annotation.zone.save_check.md) | New native record |
| [body.visual\_style](changes/schema-body.visual_style.md) | New native record |
| [browser.name\_order](changes/schema-browser.name_order.md) | New native record |
| [browser.see\_through](changes/schema-browser.see_through.md) | New native record |
| [browser.toggle\_bodies](changes/schema-browser.toggle_bodies.md) | New native record |
| [canvas.check\_dimensions](changes/schema-canvas.check_dimensions.md) | New native record |
| [drawing.dimension.compare](changes/schema-drawing.dimension.compare.md) | New native record |
| [drawing.sketch.line\_weight](changes/schema-drawing.sketch.line_weight.md) | New native record |
| [file.export\_parts](changes/schema-file.export_parts.md) | New native record |
| [form.prototype.edit\_curve](changes/schema-form.prototype.edit_curve.md) | New native record |
| [inspect.section.curves](changes/schema-inspect.section.curves.md) | New native record |
| [inspect.undercuts](changes/schema-inspect.undercuts.md) | New native record |
| [inspect.value\_at](changes/schema-inspect.value_at.md) | New native record |
| [measurement.add](changes/schema-measurement.add.md) | New native record |
| [measurement.delete](changes/schema-measurement.delete.md) | New native record |
| [measurement.edit](changes/schema-measurement.edit.md) | New native record |
| [measurement.list](changes/schema-measurement.list.md) | New native record |
| [motion.motor\_check](changes/schema-motion.motor_check.md) | New native record |
| [occurrence.rename](changes/schema-occurrence.rename.md) | New native record |
| [route.guide](changes/schema-route.guide.md) | New native record |
| [select.same\_surface](changes/schema-select.same_surface.md) | New native record |
| [sketch.snap.hold](changes/schema-sketch.snap.hold.md) | New native record |
| [tab.view.preview\_selection](changes/schema-tab.view.preview_selection.md) | New native record |
| [timeline.inspect\_pick](changes/schema-timeline.inspect_pick.md) | New native record |
| [tolerance.study.evaluate](changes/schema-tolerance.study.evaluate.md) | New native record |
| [tolerance.study.simulate](changes/schema-tolerance.study.simulate.md) | New native record |
| [view.body\_styles](changes/schema-view.body_styles.md) | New native record |
| [view.roll\_left](changes/schema-view.roll_left.md) | New native record |
| [view.roll\_right](changes/schema-view.roll_right.md) | New native record |

### Typed schema: removed (0)

None.

### Typed schema: changed (387)

| Command | Change summary |
| --- | --- |
| [annotation.check](changes/schema-annotation.check.md) | input: modified (1 paths), output: modified (7 paths) |
| [annotation.choices](changes/schema-annotation.choices.md) | input: modified (1 paths), output: modified (1 paths) |
| [annotation.datum.add](changes/schema-annotation.datum.add.md) | output: modified (3 paths) |
| [annotation.datum.inspect](changes/schema-annotation.datum.inspect.md) | output: modified (3 paths) |
| [annotation.frame.add](changes/schema-annotation.frame.add.md) | input: modified (3 paths), output: modified (3 paths) |
| [annotation.frame.edit](changes/schema-annotation.frame.edit.md) | input: modified (2 paths) |
| [annotation.frame.inspect](changes/schema-annotation.frame.inspect.md) | output: modified (3 paths) |
| [annotation.list](changes/schema-annotation.list.md) | output: modified (3 paths) |
| [annotation.zone.check](changes/schema-annotation.zone.check.md) | input: modified (1 paths), output: modified (1 paths) |
| [appearance.assign](changes/schema-appearance.assign.md) | input: modified (2 paths), output: modified (2 paths) |
| [appearance.chain](changes/schema-appearance.chain.md) | output: modified (2 paths) |
| [appearance.copy](changes/schema-appearance.copy.md) | output: modified (2 paths) |
| [appearance.favorite](changes/schema-appearance.favorite.md) | input: modified (3 paths), output: modified (2 paths) |
| [appearance.library](changes/schema-appearance.library.md) | output: modified (2 paths) |
| [appearance.list](changes/schema-appearance.list.md) | output: modified (3 paths) |
| [appearance.paint](changes/schema-appearance.paint.md) | input: modified (3 paths), output: modified (2 paths) |
| [appearance.paste](changes/schema-appearance.paste.md) | input: modified (1 paths), output: modified (2 paths) |
| [appearance.pick\_up](changes/schema-appearance.pick_up.md) | output: modified (2 paths) |
| [appearance.replace](changes/schema-appearance.replace.md) | input: modified (3 paths) |
| [assembly.constraint.create](changes/schema-assembly.constraint.create.md) | input: modified (1 paths), output: modified (1 paths) |
| [assembly.constraint.edit](changes/schema-assembly.constraint.edit.md) | output: modified (2 paths) |
| [assembly.drag\_scope](changes/schema-assembly.drag_scope.md) | input: modified (2 paths), output: modified (1 paths) |
| [browser.isolate](changes/schema-browser.isolate.md) | output: modified (1 paths) |
| [browser.opacity](changes/schema-browser.opacity.md) | output: modified (1 paths) |
| [browser.order](changes/schema-browser.order.md) | output: modified (1 paths) |
| [browser.show\_all](changes/schema-browser.show_all.md) | input: modified (1 paths), output: modified (1 paths) |
| [browser.swap\_visibility](changes/schema-browser.swap_visibility.md) | output: modified (1 paths) |
| [browser.toggle\_planes](changes/schema-browser.toggle_planes.md) | input: modified (1 paths), output: modified (1 paths) |
| [browser.toggle\_reference](changes/schema-browser.toggle_reference.md) | input: modified (1 paths), output: modified (1 paths) |
| [browser.unisolate](changes/schema-browser.unisolate.md) | input: modified (1 paths), output: modified (1 paths) |
| [browser.visibility](changes/schema-browser.visibility.md) | input: modified (4 paths), output: modified (1 paths) |
| [component.capture\_position](changes/schema-component.capture_position.md) | output: modified (2 paths) |
| [component.extract](changes/schema-component.extract.md) | input: modified (1 paths) |
| [component.from\_bodies](changes/schema-component.from_bodies.md) | input: modified (1 paths), output: modified (5 paths) |
| [component.links](changes/schema-component.links.md) | input: modified (3 paths) |
| [component.mirror](changes/schema-component.mirror.md) | output: modified (2 paths) |
| [component.update\_links](changes/schema-component.update_links.md) | input: modified (1 paths) |
| [construct.axis](changes/schema-construct.axis.md) | output: modified (7 paths) |
| [construct.axis.edge](changes/schema-construct.axis.edge.md) | output: modified (7 paths) |
| [construct.axis.normal\_to\_face](changes/schema-construct.axis.normal_to_face.md) | input: modified (5 paths), output: modified (7 paths) |
| [construct.axis.through\_cylinder](changes/schema-construct.axis.through_cylinder.md) | output: modified (7 paths) |
| [construct.axis.two\_planes](changes/schema-construct.axis.two_planes.md) | output: modified (7 paths) |
| [construct.axis.two\_points](changes/schema-construct.axis.two_points.md) | output: modified (7 paths) |
| [construct.plane](changes/schema-construct.plane.md) | output: modified (7 paths) |
| [construct.plane.along\_path](changes/schema-construct.plane.along_path.md) | input: modified (4 paths), output: modified (7 paths) |
| [construct.plane.at\_angle](changes/schema-construct.plane.at_angle.md) | input: modified (3 paths), output: modified (7 paths) |
| [construct.plane.axis\_point](changes/schema-construct.plane.axis_point.md) | input: modified (4 paths), output: modified (7 paths) |
| [construct.plane.midplane](changes/schema-construct.plane.midplane.md) | input: modified (4 paths), output: modified (7 paths) |
| [construct.plane.offset](changes/schema-construct.plane.offset.md) | input: modified (4 paths), output: modified (7 paths) |
| [construct.plane.perpendicular](changes/schema-construct.plane.perpendicular.md) | input: modified (4 paths), output: modified (7 paths) |
| [construct.plane.square\_to\_line](changes/schema-construct.plane.square_to_line.md) | input: modified (4 paths), output: modified (7 paths) |
| [construct.plane.tangent](changes/schema-construct.plane.tangent.md) | input: modified (3 paths), output: modified (7 paths) |
| [construct.plane.three\_points](changes/schema-construct.plane.three_points.md) | input: modified (4 paths), output: modified (7 paths) |
| [construct.plane.two\_edges](changes/schema-construct.plane.two_edges.md) | input: modified (4 paths), output: modified (7 paths) |
| [construct.point](changes/schema-construct.point.md) | output: modified (7 paths) |
| [construct.point.along\_path](changes/schema-construct.point.along_path.md) | output: modified (7 paths) |
| [construct.point.average](changes/schema-construct.point.average.md) | output: modified (7 paths) |
| [construct.point.center](changes/schema-construct.point.center.md) | output: modified (7 paths) |
| [construct.point.edge\_plane](changes/schema-construct.point.edge_plane.md) | output: modified (7 paths) |
| [construct.point.three\_planes](changes/schema-construct.point.three_planes.md) | output: modified (7 paths) |
| [construct.point.two\_edges](changes/schema-construct.point.two_edges.md) | output: modified (7 paths) |
| [construct.point.vertex](changes/schema-construct.point.vertex.md) | output: modified (7 paths) |
| [doc.open](changes/schema-doc.open.md) | input: modified (5 paths), output: modified (7 paths) |
| [doc.recover](changes/schema-doc.recover.md) | output: modified (4 paths) |
| [doc.recovery\_discard](changes/schema-doc.recovery_discard.md) | output: modified (1 paths) |
| [document.units](changes/schema-document.units.md) | output: modified (1 paths) |
| [drawing.center\_circle.add](changes/schema-drawing.center_circle.add.md) | input: modified (1 paths) |
| [drawing.center\_circle.edit](changes/schema-drawing.center_circle.edit.md) | input: modified (5 paths) |
| [drawing.center\_line.add](changes/schema-drawing.center_line.add.md) | input: modified (1 paths) |
| [drawing.center\_marks.from\_holes](changes/schema-drawing.center_marks.from_holes.md) | input: modified (1 paths) |
| [drawing.check](changes/schema-drawing.check.md) | output: modified (1 paths) |
| [drawing.create](changes/schema-drawing.create.md) | input: modified (1 paths) |
| [drawing.dimension.add](changes/schema-drawing.dimension.add.md) | input: modified (2 paths), output: modified (3 paths) |
| [drawing.dimension.attach](changes/schema-drawing.dimension.attach.md) | output: modified (3 paths) |
| [drawing.dimension.edit](changes/schema-drawing.dimension.edit.md) | input: modified (4 paths), output: modified (1 paths) |
| [drawing.dimension.inspect](changes/schema-drawing.dimension.inspect.md) | output: modified (3 paths) |
| [drawing.dimension.repair](changes/schema-drawing.dimension.repair.md) | output: modified (3 paths) |
| [drawing.export](changes/schema-drawing.export.md) | output: modified (1 paths) |
| [drawing.gdt.frame.add](changes/schema-drawing.gdt.frame.add.md) | input: modified (3 paths) |
| [drawing.gdt.frame.edit](changes/schema-drawing.gdt.frame.edit.md) | input: modified (2 paths) |
| [drawing.hardware\_callout.add](changes/schema-drawing.hardware_callout.add.md) | input: modified (1 paths) |
| [drawing.note.add](changes/schema-drawing.note.add.md) | input: modified (2 paths) |
| [drawing.note.edit](changes/schema-drawing.note.edit.md) | input: modified (2 paths) |
| [drawing.print](changes/schema-drawing.print.md) | output: modified (1 paths) |
| [drawing.set](changes/schema-drawing.set.md) | input: modified (2 paths) |
| [drawing.sheet.add](changes/schema-drawing.sheet.add.md) | input: modified (1 paths) |
| [drawing.sheet.set](changes/schema-drawing.sheet.set.md) | input: modified (1 paths) |
| [drawing.sketch.create](changes/schema-drawing.sketch.create.md) | output: modified (2 paths) |
| [drawing.sketch.edit](changes/schema-drawing.sketch.edit.md) | output: modified (2 paths) |
| [drawing.sketch.inspect](changes/schema-drawing.sketch.inspect.md) | output: modified (2 paths) |
| [drawing.symbol.place](changes/schema-drawing.symbol.place.md) | input: modified (1 paths) |
| [drawing.table.add](changes/schema-drawing.table.add.md) | input: modified (2 paths) |
| [drawing.table.edit](changes/schema-drawing.table.edit.md) | input: modified (2 paths) |
| [drawing.view.base](changes/schema-drawing.view.base.md) | input: modified (3 paths) |
| [drawing.view.edit](changes/schema-drawing.view.edit.md) | input: modified (7 paths) |
| [drawing.view.inspect](changes/schema-drawing.view.inspect.md) | output: modified (5 paths) |
| [drawing.view.snapshot](changes/schema-drawing.view.snapshot.md) | input: modified (2 paths), output: modified (1 paths) |
| [drawing.view.standard](changes/schema-drawing.view.standard.md) | input: modified (2 paths) |
| [edit.checkpoint](changes/schema-edit.checkpoint.md) | output: modified (1 paths) |
| [edit.restore\_checkpoint](changes/schema-edit.restore_checkpoint.md) | output: modified (1 paths) |
| [face.delete](changes/schema-face.delete.md) | output: modified (7 paths) |
| [file.export](changes/schema-file.export.md) | input: modified (4 paths), output: modified (26 paths) |
| [file.export\_3mf](changes/schema-file.export_3mf.md) | output: modified (26 paths) |
| [file.export\_obj](changes/schema-file.export_obj.md) | output: modified (26 paths) |
| [file.export\_step](changes/schema-file.export_step.md) | input: modified (8 paths), output: modified (28 paths) |
| [file.export\_stl](changes/schema-file.export_stl.md) | output: modified (26 paths) |
| [file.insert\_step](changes/schema-file.insert_step.md) | input: modified (1 paths), output: modified (6 paths) |
| [file.new](changes/schema-file.new.md) | input: modified (1 paths), output: modified (3 paths) |
| [file.revert\_saved](changes/schema-file.revert_saved.md) | output: modified (7 paths) |
| [file.save\_mesh](changes/schema-file.save_mesh.md) | input: modified (3 paths) |
| [file.stl\_to\_step](changes/schema-file.stl_to_step.md) | output: modified (26 paths) |
| [form.edit](changes/schema-form.edit.md) | output: modified (3 paths) |
| [form.edit\_face](changes/schema-form.edit_face.md) | output: modified (3 paths) |
| [form.edit\_face.move](changes/schema-form.edit_face.move.md) | output: modified (3 paths) |
| [form.extrude](changes/schema-form.extrude.md) | output: modified (3 paths) |
| [form.pipe](changes/schema-form.pipe.md) | output: modified (3 paths) |
| [form.prototype.close](changes/schema-form.prototype.close.md) | output: modified (3 paths) |
| [form.prototype.create](changes/schema-form.prototype.create.md) | output: modified (3 paths) |
| [form.prototype.detach\_surface](changes/schema-form.prototype.detach_surface.md) | output: modified (3 paths) |
| [form.prototype.extrude\_drag](changes/schema-form.prototype.extrude_drag.md) | output: modified (3 paths) |
| [form.prototype.freeze](changes/schema-form.prototype.freeze.md) | output: modified (3 paths) |
| [form.prototype.insert\_edge](changes/schema-form.prototype.insert_edge.md) | output: modified (3 paths) |
| [form.prototype.insert\_loop](changes/schema-form.prototype.insert_loop.md) | output: modified (3 paths) |
| [form.prototype.insert\_points](changes/schema-form.prototype.insert_points.md) | output: modified (3 paths) |
| [form.prototype.inspect](changes/schema-form.prototype.inspect.md) | output: modified (3 paths) |
| [form.prototype.interpolate](changes/schema-form.prototype.interpolate.md) | output: modified (3 paths) |
| [form.prototype.isolate](changes/schema-form.prototype.isolate.md) | output: modified (3 paths) |
| [form.prototype.make\_circular](changes/schema-form.prototype.make_circular.md) | output: modified (3 paths) |
| [form.prototype.make\_symmetric](changes/schema-form.prototype.make_symmetric.md) | output: modified (3 paths) |
| [form.prototype.match](changes/schema-form.prototype.match.md) | output: modified (3 paths) |
| [form.prototype.parameters](changes/schema-form.prototype.parameters.md) | output: modified (3 paths) |
| [form.prototype.project](changes/schema-form.prototype.project.md) | output: modified (3 paths) |
| [form.prototype.pull](changes/schema-form.prototype.pull.md) | output: modified (3 paths) |
| [form.prototype.quality](changes/schema-form.prototype.quality.md) | output: modified (3 paths) |
| [form.prototype.redo](changes/schema-form.prototype.redo.md) | output: modified (3 paths) |
| [form.prototype.refine](changes/schema-form.prototype.refine.md) | output: modified (3 paths) |
| [form.prototype.set\_surface\_vertices](changes/schema-form.prototype.set_surface_vertices.md) | output: modified (3 paths) |
| [form.prototype.set\_vertices](changes/schema-form.prototype.set_vertices.md) | output: modified (3 paths) |
| [form.prototype.smooth](changes/schema-form.prototype.smooth.md) | output: modified (3 paths) |
| [form.prototype.symmetry](changes/schema-form.prototype.symmetry.md) | output: modified (3 paths) |
| [form.prototype.tool.apply](changes/schema-form.prototype.tool.apply.md) | output: modified (3 paths) |
| [form.prototype.tool.begin](changes/schema-form.prototype.tool.begin.md) | output: modified (3 paths) |
| [form.prototype.tool.cancel](changes/schema-form.prototype.tool.cancel.md) | output: modified (3 paths) |
| [form.prototype.tool.preview](changes/schema-form.prototype.tool.preview.md) | input: modified (2 paths), output: modified (3 paths) |
| [form.prototype.topology](changes/schema-form.prototype.topology.md) | output: modified (3 paths) |
| [form.prototype.transform](changes/schema-form.prototype.transform.md) | output: modified (3 paths) |
| [form.prototype.undo](changes/schema-form.prototype.undo.md) | output: modified (3 paths) |
| [form.prototype.unweld](changes/schema-form.prototype.unweld.md) | output: modified (3 paths) |
| [form.prototype.weld](changes/schema-form.prototype.weld.md) | output: modified (3 paths) |
| [form.refined\_weld](changes/schema-form.refined_weld.md) | output: modified (7 paths) |
| [form.revolve](changes/schema-form.revolve.md) | output: modified (3 paths) |
| [form.surface](changes/schema-form.surface.md) | output: modified (3 paths) |
| [frame.cope](changes/schema-frame.cope.md) | output: modified (7 paths) |
| [frame.end\_cap](changes/schema-frame.end_cap.md) | output: modified (7 paths) |
| [frame.end\_plate](changes/schema-frame.end_plate.md) | input: modified (1 paths), output: modified (7 paths) |
| [frame.end\_plate.inspect](changes/schema-frame.end_plate.inspect.md) | output: modified (2 paths) |
| [frame.gusset](changes/schema-frame.gusset.md) | output: modified (7 paths) |
| [frame.joint\_plate](changes/schema-frame.joint_plate.md) | output: modified (7 paths) |
| [frame.member](changes/schema-frame.member.md) | output: modified (7 paths) |
| [frame.multi\_trim](changes/schema-frame.multi_trim.md) | output: modified (7 paths) |
| [frame.plate](changes/schema-frame.plate.md) | output: modified (7 paths) |
| [frame.profile.list](changes/schema-frame.profile.list.md) | input: modified (1 paths) |
| [frame.remove\_member](changes/schema-frame.remove_member.md) | output: modified (7 paths) |
| [frame.rotate\_member](changes/schema-frame.rotate_member.md) | output: modified (7 paths) |
| [frame.trim](changes/schema-frame.trim.md) | output: modified (7 paths) |
| [inspect.accessibility](changes/schema-inspect.accessibility.md) | output: modified (5 paths) |
| [inspect.clearance](changes/schema-inspect.clearance.md) | output: modified (2 paths) |
| [inspect.compare](changes/schema-inspect.compare.md) | input: modified (1 paths), output: modified (13 paths) |
| [inspect.curvature\_map](changes/schema-inspect.curvature_map.md) | output: modified (5 paths) |
| [inspect.draft](changes/schema-inspect.draft.md) | output: modified (5 paths) |
| [inspect.environment\_map](changes/schema-inspect.environment_map.md) | output: modified (5 paths) |
| [inspect.interference](changes/schema-inspect.interference.md) | output: modified (1 paths) |
| [inspect.measure](changes/schema-inspect.measure.md) | input: modified (1 paths), output: modified (2 paths) |
| [inspect.overhang](changes/schema-inspect.overhang.md) | output: modified (5 paths) |
| [inspect.parameter\_variants](changes/schema-inspect.parameter_variants.md) | input: modified (8 paths), output: modified (3 paths) |
| [inspect.section](changes/schema-inspect.section.md) | input: modified (3 paths), output: modified (2 paths) |
| [inspect.section.list](changes/schema-inspect.section.list.md) | output: modified (2 paths) |
| [inspect.section.measure](changes/schema-inspect.section.measure.md) | output: modified (8 paths) |
| [inspect.section.show](changes/schema-inspect.section.show.md) | output: modified (2 paths) |
| [inspect.thickness](changes/schema-inspect.thickness.md) | output: modified (5 paths) |
| [inspect.zebra](changes/schema-inspect.zebra.md) | input: modified (4 paths), output: modified (5 paths) |
| [joint.as\_built](changes/schema-joint.as_built.md) | input: modified (1 paths), output: modified (1 paths) |
| [joint.cam](changes/schema-joint.cam.md) | input: modified (1 paths) |
| [joint.create](changes/schema-joint.create.md) | input: modified (2 paths), output: modified (1 paths) |
| [joint.drive](changes/schema-joint.drive.md) | output: modified (1 paths) |
| [joint.edit](changes/schema-joint.edit.md) | input: modified (3 paths), output: modified (2 paths) |
| [joint.inspect](changes/schema-joint.inspect.md) | output: modified (3 paths) |
| [joint.list](changes/schema-joint.list.md) | output: modified (1 paths) |
| [joint.origin](changes/schema-joint.origin.md) | input: modified (3 paths) |
| [joint.sweep](changes/schema-joint.sweep.md) | output: modified (1 paths) |
| [library.entry.favorite](changes/schema-library.entry.favorite.md) | output: modified (2 paths) |
| [material.create](changes/schema-material.create.md) | output: modified (2 paths) |
| [material.edit](changes/schema-material.edit.md) | output: modified (2 paths) |
| [material.inspect](changes/schema-material.inspect.md) | output: modified (2 paths) |
| [material.list](changes/schema-material.list.md) | output: modified (2 paths) |
| [mesh.convert](changes/schema-mesh.convert.md) | output: modified (7 paths) |
| [mesh.reduce](changes/schema-mesh.reduce.md) | output: modified (7 paths) |
| [model.edges](changes/schema-model.edges.md) | input: modified (2 paths) |
| [model.faces](changes/schema-model.faces.md) | input: modified (2 paths) |
| [motion.simulate](changes/schema-motion.simulate.md) | output: modified (20 paths) |
| [motion.study](changes/schema-motion.study.md) | input: modified (2 paths) |
| [motion.trace.keep](changes/schema-motion.trace.keep.md) | input: modified (2 paths) |
| [occurrence.align](changes/schema-occurrence.align.md) | input: modified (1 paths) |
| [occurrence.copy](changes/schema-occurrence.copy.md) | output: modified (2 paths) |
| [occurrence.move](changes/schema-occurrence.move.md) | output: modified (1 paths) |
| [parameters.change](changes/schema-parameters.change.md) | input: modified (1 paths) |
| [parts.fastener](changes/schema-parts.fastener.md) | input: modified (4 paths) |
| [parts.insert](changes/schema-parts.insert.md) | input: modified (4 paths) |
| [parts.library](changes/schema-parts.library.md) | output: modified (4 paths) |
| [parts.seats](changes/schema-parts.seats.md) | output: modified (1 paths) |
| [plastic.boss](changes/schema-plastic.boss.md) | output: modified (7 paths) |
| [plastic.lip](changes/schema-plastic.lip.md) | output: modified (7 paths) |
| [plastic.rest](changes/schema-plastic.rest.md) | output: modified (7 paths) |
| [plastic.snap\_fit](changes/schema-plastic.snap_fit.md) | output: modified (7 paths) |
| [plugin.inspect](changes/schema-plugin.inspect.md) | output: modified (1 paths) |
| [plugin.install](changes/schema-plugin.install.md) | output: modified (1 paths) |
| [plugin.list](changes/schema-plugin.list.md) | output: modified (1 paths) |
| [render.batch](changes/schema-render.batch.md) | input: modified (2 paths) |
| [render.library.appearance.apply](changes/schema-render.library.appearance.apply.md) | output: modified (2 paths) |
| [render.library.surface.bind](changes/schema-render.library.surface.bind.md) | output: modified (1 paths) |
| [render.library.surface.unbind](changes/schema-render.library.surface.unbind.md) | output: modified (4 paths) |
| [route.body](changes/schema-route.body.md) | output: modified (7 paths) |
| [route.create](changes/schema-route.create.md) | input: modified (2 paths) |
| [route.edit](changes/schema-route.edit.md) | input: modified (2 paths) |
| [route.list](changes/schema-route.list.md) | output: modified (3 paths) |
| [select.edge\_loop](changes/schema-select.edge_loop.md) | input: modified (2 paths), output: modified (1 paths) |
| [selection.delete](changes/schema-selection.delete.md) | input: modified (1 paths), output: modified (2 paths) |
| [shaft\_spline.insert](changes/schema-shaft_spline.insert.md) | output: modified (7 paths) |
| [sheet.bead](changes/schema-sheet.bead.md) | output: modified (7 paths) |
| [sheet.convert](changes/schema-sheet.convert.md) | output: modified (7 paths) |
| [sheet.corner\_join](changes/schema-sheet.corner_join.md) | output: modified (7 paths) |
| [sheet.flange](changes/schema-sheet.flange.md) | output: modified (7 paths) |
| [sheet.flat\_pattern](changes/schema-sheet.flat_pattern.md) | output: modified (1 paths) |
| [sheet.fold](changes/schema-sheet.fold.md) | output: modified (7 paths) |
| [sheet.hardware](changes/schema-sheet.hardware.md) | output: modified (7 paths) |
| [sheet.hem](changes/schema-sheet.hem.md) | output: modified (7 paths) |
| [sheet.jog](changes/schema-sheet.jog.md) | output: modified (7 paths) |
| [sheet.path\_flange](changes/schema-sheet.path_flange.md) | output: modified (7 paths) |
| [sheet.perforate](changes/schema-sheet.perforate.md) | output: modified (7 paths) |
| [sheet.recognize](changes/schema-sheet.recognize.md) | output: modified (7 paths) |
| [sheet.refold](changes/schema-sheet.refold.md) | output: modified (7 paths) |
| [sheet.tab](changes/schema-sheet.tab.md) | output: modified (7 paths) |
| [sheet.unfold](changes/schema-sheet.unfold.md) | output: modified (7 paths) |
| [sketch.auto\_constrain](changes/schema-sketch.auto_constrain.md) | output: modified (1 paths) |
| [sketch.auto\_constrain\_from\_datum](changes/schema-sketch.auto_constrain_from_datum.md) | output: modified (1 paths) |
| [sketch.break](changes/schema-sketch.break.md) | output: modified (1 paths) |
| [sketch.chamfer.distance\_angle](changes/schema-sketch.chamfer.distance_angle.md) | output: modified (1 paths) |
| [sketch.chamfer.equal\_distance](changes/schema-sketch.chamfer.equal_distance.md) | output: modified (1 paths) |
| [sketch.chamfer.two\_distance](changes/schema-sketch.chamfer.two_distance.md) | output: modified (1 paths) |
| [sketch.constraint.coincident](changes/schema-sketch.constraint.coincident.md) | input: modified (1 paths) |
| [sketch.constraint.collinear](changes/schema-sketch.constraint.collinear.md) | input: modified (1 paths) |
| [sketch.constraint.concentric](changes/schema-sketch.constraint.concentric.md) | input: modified (1 paths) |
| [sketch.constraint.curvature](changes/schema-sketch.constraint.curvature.md) | input: modified (1 paths) |
| [sketch.constraint.equal](changes/schema-sketch.constraint.equal.md) | input: modified (4 paths) |
| [sketch.constraint.midpoint](changes/schema-sketch.constraint.midpoint.md) | input: modified (1 paths) |
| [sketch.constraint.parallel](changes/schema-sketch.constraint.parallel.md) | input: modified (2 paths) |
| [sketch.constraint.perpendicular](changes/schema-sketch.constraint.perpendicular.md) | input: modified (2 paths) |
| [sketch.constraint.symmetry](changes/schema-sketch.constraint.symmetry.md) | input: modified (3 paths) |
| [sketch.constraint.tangent](changes/schema-sketch.constraint.tangent.md) | input: modified (2 paths) |
| [sketch.construction\_line](changes/schema-sketch.construction_line.md) | input: modified (2 paths) |
| [sketch.construction\_line.angle](changes/schema-sketch.construction_line.angle.md) | input: modified (2 paths) |
| [sketch.construction\_line.bisector](changes/schema-sketch.construction_line.bisector.md) | input: modified (2 paths) |
| [sketch.construction\_line.horizontal](changes/schema-sketch.construction_line.horizontal.md) | input: modified (2 paths) |
| [sketch.construction\_line.parallel](changes/schema-sketch.construction_line.parallel.md) | input: modified (2 paths) |
| [sketch.construction\_line.perpendicular](changes/schema-sketch.construction_line.perpendicular.md) | input: modified (2 paths) |
| [sketch.construction\_line.tangent\_at](changes/schema-sketch.construction_line.tangent_at.md) | input: modified (2 paths) |
| [sketch.construction\_line.tangent\_external](changes/schema-sketch.construction_line.tangent_external.md) | input: modified (2 paths) |
| [sketch.construction\_line.tangent\_two](changes/schema-sketch.construction_line.tangent_two.md) | input: modified (2 paths) |
| [sketch.construction\_line.vertical](changes/schema-sketch.construction_line.vertical.md) | input: modified (2 paths) |
| [sketch.create](changes/schema-sketch.create.md) | input: modified (7 paths) |
| [sketch.edit\_text](changes/schema-sketch.edit_text.md) | input: modified (2 paths) |
| [sketch.equation\_curve](changes/schema-sketch.equation_curve.md) | input: modified (2 paths) |
| [sketch.equation\_curve.edit](changes/schema-sketch.equation_curve.edit.md) | input: modified (2 paths) |
| [sketch.extend](changes/schema-sketch.extend.md) | output: modified (1 paths) |
| [sketch.finish](changes/schema-sketch.finish.md) | output: modified (2 paths) |
| [sketch.finish\_auto\_constrain](changes/schema-sketch.finish_auto_constrain.md) | output: modified (1 paths) |
| [sketch.include\_3d](changes/schema-sketch.include_3d.md) | input: modified (2 paths) |
| [sketch.insert\_dxf](changes/schema-sketch.insert_dxf.md) | input: modified (3 paths), output: modified (1 paths) |
| [sketch.insert\_svg](changes/schema-sketch.insert_svg.md) | input: modified (2 paths), output: modified (1 paths) |
| [sketch.inspect](changes/schema-sketch.inspect.md) | output: modified (1 paths) |
| [sketch.intersect](changes/schema-sketch.intersect.md) | input: modified (2 paths) |
| [sketch.move](changes/schema-sketch.move.md) | output: modified (1 paths) |
| [sketch.project](changes/schema-sketch.project.md) | input: modified (2 paths) |
| [sketch.project\_to\_surface](changes/schema-sketch.project_to_surface.md) | input: modified (9 paths), output: modified (2 paths) |
| [sketch.redefine](changes/schema-sketch.redefine.md) | input: modified (11 paths), output: modified (2 paths) |
| [sketch.scale](changes/schema-sketch.scale.md) | output: modified (1 paths) |
| [sketch.slot.overall](changes/schema-sketch.slot.overall.md) | input: modified (1 paths) |
| [sketch.snap.next](changes/schema-sketch.snap.next.md) | input: modified (1 paths), output: modified (2 paths) |
| [sketch.snap.previous](changes/schema-sketch.snap.previous.md) | input: modified (1 paths), output: modified (2 paths) |
| [sketch.spline.fit\_point](changes/schema-sketch.spline.fit_point.md) | input: modified (1 paths) |
| [sketch.text](changes/schema-sketch.text.md) | input: modified (1 paths) |
| [sketch.transform](changes/schema-sketch.transform.md) | output: modified (1 paths) |
| [sketch.trim](changes/schema-sketch.trim.md) | output: modified (1 paths) |
| [sketch.trim.path](changes/schema-sketch.trim.path.md) | output: modified (1 paths) |
| [solid.align](changes/schema-solid.align.md) | input: modified (1 paths), output: modified (7 paths) |
| [solid.boundary\_fill](changes/schema-solid.boundary_fill.md) | output: modified (7 paths) |
| [solid.bounding\_solid](changes/schema-solid.bounding_solid.md) | output: modified (7 paths) |
| [solid.box](changes/schema-solid.box.md) | output: modified (7 paths) |
| [solid.cell\_grid](changes/schema-solid.cell_grid.md) | output: modified (7 paths) |
| [solid.chamfer](changes/schema-solid.chamfer.md) | input: modified (3 paths), output: modified (7 paths) |
| [solid.coil](changes/schema-solid.coil.md) | output: modified (7 paths) |
| [solid.combine](changes/schema-solid.combine.md) | input: modified (1 paths), output: modified (7 paths) |
| [solid.cone](changes/schema-solid.cone.md) | output: modified (7 paths) |
| [solid.convert\_blend](changes/schema-solid.convert_blend.md) | output: modified (6 paths) |
| [solid.cylinder](changes/schema-solid.cylinder.md) | output: modified (7 paths) |
| [solid.dogbone](changes/schema-solid.dogbone.md) | output: modified (7 paths) |
| [solid.dome](changes/schema-solid.dome.md) | output: modified (7 paths) |
| [solid.draft](changes/schema-solid.draft.md) | output: modified (7 paths) |
| [solid.emboss](changes/schema-solid.emboss.md) | output: modified (7 paths) |
| [solid.extrude](changes/schema-solid.extrude.md) | input: modified (3 paths), output: modified (7 paths) |
| [solid.fillet](changes/schema-solid.fillet.md) | input: modified (3 paths), output: modified (7 paths) |
| [solid.finger\_joint](changes/schema-solid.finger_joint.md) | output: modified (7 paths) |
| [solid.hole](changes/schema-solid.hole.md) | input: modified (6 paths), output: modified (7 paths) |
| [solid.living\_hinge](changes/schema-solid.living_hinge.md) | output: modified (7 paths) |
| [solid.loft](changes/schema-solid.loft.md) | output: modified (7 paths) |
| [solid.mirror](changes/schema-solid.mirror.md) | input: modified (3 paths), output: modified (9 paths) |
| [solid.move](changes/schema-solid.move.md) | output: modified (8 paths) |
| [solid.offset\_face](changes/schema-solid.offset_face.md) | input: modified (2 paths), output: modified (7 paths) |
| [solid.parting\_draft](changes/schema-solid.parting_draft.md) | output: modified (7 paths) |
| [solid.pattern.circular](changes/schema-solid.pattern.circular.md) | input: modified (3 paths), output: modified (7 paths) |
| [solid.pattern.path](changes/schema-solid.pattern.path.md) | input: modified (3 paths), output: modified (7 paths) |
| [solid.pattern.rectangular](changes/schema-solid.pattern.rectangular.md) | input: modified (3 paths), output: modified (7 paths) |
| [solid.pipe](changes/schema-solid.pipe.md) | output: modified (7 paths) |
| [solid.press\_pull](changes/schema-solid.press_pull.md) | output: modified (7 paths) |
| [solid.remove](changes/schema-solid.remove.md) | output: modified (7 paths) |
| [solid.replace\_face](changes/schema-solid.replace_face.md) | output: modified (7 paths) |
| [solid.revolve](changes/schema-solid.revolve.md) | output: modified (7 paths) |
| [solid.rib](changes/schema-solid.rib.md) | input: modified (5 paths), output: modified (7 paths) |
| [solid.scale](changes/schema-solid.scale.md) | input: modified (3 paths), output: modified (7 paths) |
| [solid.shell](changes/schema-solid.shell.md) | output: modified (7 paths) |
| [solid.solid\_sweep](changes/schema-solid.solid_sweep.md) | output: modified (7 paths) |
| [solid.sphere](changes/schema-solid.sphere.md) | output: modified (7 paths) |
| [solid.split\_body](changes/schema-solid.split_body.md) | output: modified (7 paths) |
| [solid.split\_face](changes/schema-solid.split_face.md) | output: modified (7 paths) |
| [solid.sweep](changes/schema-solid.sweep.md) | input: modified (2 paths), output: modified (7 paths) |
| [solid.tab\_slot](changes/schema-solid.tab_slot.md) | input: modified (7 paths), output: modified (7 paths) |
| [solid.thread](changes/schema-solid.thread.md) | input: modified (1 paths) |
| [solid.torus](changes/schema-solid.torus.md) | output: modified (7 paths) |
| [solid.transform\_face](changes/schema-solid.transform_face.md) | output: modified (7 paths) |
| [solid.vertex\_chamfer](changes/schema-solid.vertex_chamfer.md) | output: modified (7 paths) |
| [solid.web](changes/schema-solid.web.md) | input: modified (5 paths), output: modified (7 paths) |
| [solid.wedge](changes/schema-solid.wedge.md) | output: modified (7 paths) |
| [surface.blend](changes/schema-surface.blend.md) | output: modified (7 paths) |
| [surface.boundary](changes/schema-surface.boundary.md) | input: modified (2 paths), output: modified (7 paths) |
| [surface.chamfer](changes/schema-surface.chamfer.md) | output: modified (7 paths) |
| [surface.convert\_to\_nurbs](changes/schema-surface.convert_to_nurbs.md) | output: modified (7 paths) |
| [surface.edit\_face](changes/schema-surface.edit_face.md) | output: modified (7 paths) |
| [surface.extend](changes/schema-surface.extend.md) | input: modified (1 paths), output: modified (7 paths) |
| [surface.extrude](changes/schema-surface.extrude.md) | input: modified (5 paths), output: modified (7 paths) |
| [surface.fair](changes/schema-surface.fair.md) | output: modified (7 paths) |
| [surface.fillet](changes/schema-surface.fillet.md) | output: modified (7 paths) |
| [surface.from\_net](changes/schema-surface.from_net.md) | output: modified (7 paths) |
| [surface.inset](changes/schema-surface.inset.md) | output: modified (7 paths) |
| [surface.loft](changes/schema-surface.loft.md) | output: modified (7 paths) |
| [surface.match](changes/schema-surface.match.md) | input: modified (1 paths), output: modified (7 paths) |
| [surface.midsurface](changes/schema-surface.midsurface.md) | input: modified (2 paths), output: modified (7 paths) |
| [surface.midsurface\_analyze](changes/schema-surface.midsurface_analyze.md) | output: modified (8 paths) |
| [surface.morph](changes/schema-surface.morph.md) | output: modified (7 paths) |
| [surface.offset](changes/schema-surface.offset.md) | output: modified (7 paths) |
| [surface.patch](changes/schema-surface.patch.md) | input: modified (1 paths), output: modified (9 paths) |
| [surface.rebuild](changes/schema-surface.rebuild.md) | output: modified (7 paths) |
| [surface.reverse\_normal](changes/schema-surface.reverse_normal.md) | output: modified (7 paths) |
| [surface.revolve](changes/schema-surface.revolve.md) | output: modified (7 paths) |
| [surface.ruled](changes/schema-surface.ruled.md) | output: modified (7 paths) |
| [surface.stitch](changes/schema-surface.stitch.md) | output: modified (7 paths) |
| [surface.sweep](changes/schema-surface.sweep.md) | input: modified (5 paths), output: modified (7 paths) |
| [surface.thicken](changes/schema-surface.thicken.md) | output: modified (7 paths) |
| [surface.trim](changes/schema-surface.trim.md) | output: modified (7 paths) |
| [surface.tspline](changes/schema-surface.tspline.md) | output: modified (7 paths) |
| [surface.tspline.fill](changes/schema-surface.tspline.fill.md) | output: modified (7 paths) |
| [surface.tspline.replace](changes/schema-surface.tspline.replace.md) | output: modified (7 paths) |
| [surface.unstitch](changes/schema-surface.unstitch.md) | output: modified (7 paths) |
| [surface.untrim](changes/schema-surface.untrim.md) | output: modified (7 paths) |
| [timeline.add](changes/schema-timeline.add.md) | input: modified (1 paths) |
| [timeline.delete](changes/schema-timeline.delete.md) | input: modified (1 paths), output: modified (1 paths) |
| [timeline.dependents](changes/schema-timeline.dependents.md) | input: modified (6 paths), output: modified (4 paths) |
| [timeline.edit](changes/schema-timeline.edit.md) | output: modified (10 paths) |
| [timeline.inspect](changes/schema-timeline.inspect.md) | output: modified (15 paths) |
| [timeline.move\_many](changes/schema-timeline.move_many.md) | output: modified (6 paths) |
| [timeline.redefine](changes/schema-timeline.redefine.md) | output: modified (12 paths) |
| [timeline.reorder](changes/schema-timeline.reorder.md) | output: modified (6 paths) |
| [timeline.reorder\_many](changes/schema-timeline.reorder_many.md) | output: modified (6 paths) |
| [timeline.suppress](changes/schema-timeline.suppress.md) | output: modified (6 paths) |
| [view.status\_details](changes/schema-view.status_details.md) | output: modified (5 paths) |
| [view.status\_items](changes/schema-view.status_items.md) | output: modified (5 paths) |
| [view.visual\_style](changes/schema-view.visual_style.md) | input: modified (2 paths), output: modified (2 paths) |
| [weld.status](changes/schema-weld.status.md) | output: modified (1 paths) |
