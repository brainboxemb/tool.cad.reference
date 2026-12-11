{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "mirror",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/mirror.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/mirror.json)

Feature definitions \> mirror

## Native reference text

### mirror

```json
{"type": "mirror", "objects": {"type": "bodies", "bodies": ["F2.b0"]},
 "plane": "yz", "combine": false, "compute": "adjust"}
```

A pattern of one copy, element 1 (`<mirror>:inst1(<face>)`). Mirrored
bodies are new bodies; `combine` joins each to its original when they
touch, and with `combine_any` (mitcad#1006, as for patterns) to every
mirrored body or image before it that it touches. `original_bodies`, and
fillets and chamfers among the features, as for patterns.

Mirrored features take a pattern's `compute` (mitcad#2430). With `adjust`
an extrusion whose end depends on bodies (to the next face, up to an
object, through all bodies; a sketch profile or a body face) is built
again at the image, as a pattern's copies are: its profile, start offset
and direction reflected, its end found again there, so that the image of
a boss extruded to the next face ends on the face below it on its side,
however far the body's other side lies. So is a rib or a web whose tool
depends on bodies (To Next, or Extend Ends; mitcad#2431), as at a
pattern's copies: its curves and sketch plane reflected, its sides taken
about the reflected plane so that the image grows and lies where the
original's mirror image does (a rib's flip, direction and the far side
of Normal to Curves are the images of the original's, its side 1 and
side 2 change places in the reflected plane; a web, grown along the
sketch normal, is flipped there), and its next faces found again at the
image. Any other tool (an extrusion by distances, a primitive, a rib or
web by a depth without Extend Ends, a hole, a revolution) is reflected
as the finished body; `identical` and `optimized` reflect every one. An up to
an object extent keeps its object, as in a pattern: the image of a boss
up to a face on the original's side runs to that face too (choose
`identical` to reflect it instead). A mirror of features added or edited
without `compute` gets `adjust`, stored with it
(`MirrorDef::settle_compute`). A version flag besides: a mirror saved
without `compute` (a design written before mitcad#2430) works as
`adjust` but reflects every finished tool, as mirrors did, so that the
design keeps its result until the mirror is edited. A pattern with
`adjust` whose features include a mirror with `adjust` stored builds
the mirrored tool again at each of its copies as well (mitcad#2432), so
that each copy of the image ends on that copy's bodies; where the
mirror reflects its finished tool (saved without `compute`, or
`identical`, `optimized`), the pattern moves that reflected tool, and a
pattern with `identical` or `optimized` moves every tool. The `.f3d` import maps the file's compute option, as
for patterns; the FreeCAD import gives its mirrors of features
`identical`, as its patterns (FreeCAD reflects the features' shapes).
Tests: `core.model.features-patterns` (`mirror_rebuild_tests.rs`: what the
kernel is asked to build, the stored option, a design saved before, a
pattern of a mirror), `cli.mirror_to_next` (a boss to the next face
mirrored over a lower part of the block: Adjust ends on it, Identical
reaches nothing), `cli.mirror_to_next_reported` (a reported design's
mirror of a pattern of bosses up to an inside wall, saved before: as
saved its image of the middle boss ends short of the wall; edited to
Adjust it reaches it and the body is symmetric about the mirror plane;
Identical gives the saved result), `cli.mirror_rib_to_next` (mitcad#2431:
a rib and a web To Next, each with its thickness on one side, mirrored
over the lower part: built down to it on the side of the original's
image) and `cli.mirror_pattern_to_next` (a pattern of the boss's mirror
whose copy stands over the lower part: its image ends there with
Adjust, reaches nothing from a mirror with Identical). `scale` and
`scale_groups` (mitcad#539) as for patterns
with two elements: the image scaled by the factor about its own centre
(FreeCAD's Scaled transformation after a mirror).

The mirror image of a nearly symmetric body lies on the body almost
everywhere, nearly but not exactly, and a boolean of the whole shapes
intersects every such pair of faces (minutes for free-form faces, often
with a wrong result). `combine` therefore joins an image that differs
from its body in at most half of the faces of each only where they
differ by more than 0.1 mm (`Kernel::join_near_copy`, mitcad#88):
material of the image within 0.1 mm of the body's faces is left out, and
an image that differs nowhere by more gives the body unchanged. Any other
image is joined whole. `MITCAD_NO_NEAR_COPIES=1` joins every image whole
(for comparisons).
