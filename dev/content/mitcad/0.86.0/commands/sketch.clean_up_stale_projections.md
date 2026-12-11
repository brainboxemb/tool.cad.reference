{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.clean_up_stale_projections",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.clean_up_stale_projections.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.clean_up_stale_projections.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.clean_up_stale_projections.json)

## Native command JSON Schema

Removes or trims projected curves that no longer match their source. Its reference: model\_reference \{"command": "sketch.clean\_up\_stale\_projections"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.clean_up_stale_projections" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.clean_up_stale_projections",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes or trims projected curves that no longer match their source. Its reference: model_reference {\"command\": \"sketch.clean_up_stale_projections\"}.",
  "examples": [
    {
      "cmd": "sketch.clean_up_stale_projections",
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.clean_up_stale_projections"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch"
  ],
  "title": "sketch.clean_up_stale_projections",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Sketch commands

| Command | Fields | Notes |
|---|---|---|
| `sketch.clean_up_stale_projections` | none | as other edits, and `stale` (`{"removed": [curves], "trimmed": [lines], "unlinked": [sources], "kept": [{"curve", "why"}], "preview": {"removed": [{"curve", "type", "geometry"}], "cut": [{"line", "start", "end"}]}}`; `why`: `region`, `user_curve`, `constrained` or `used`; `preview`: the removed curves as they were, geometry as the `sketch` query gives it, and the pieces trimmed off lines, from the old end to the new one, for a preview to draw) and `warnings` (the same in words, and regions later features use that change their names); undo step `Clean Up Stale Projections in Sketch1`; see [Clean Up Stale Projections](#clean-up-stale-projections) |

### Sketch commands > Clean Up Stale Projections

`sketch.clean_up_stale_projections` (mitcad#252, `sketch/stale.rs`) tidies
a sketch whose linked projections stopped following their sources (the
source changed shape since: an imported projection, a face edited
upstream). It works on the curves the last evaluation found stale (the
`sketch` query's `stale` of each projection), so the sketch must have
evaluated:

- a stale curve goes when it matters to nothing: it bounds no region a
  later feature uses (the profiles later features sweep, as they find
  them, and the regions their definitions name) and names no segment of
  one (a curve at a segment's end), no pattern, offset or text uses it, no
  constraint or dimension ties it, or a point that goes with it, to
  geometry that stays, and no curve of the user's ends on it; the others
  stay, listed in `kept` with why;

- a stale line that stays because it bounds a used region, and runs past
  the region, is trimmed to where the region's last segment on it ends
  (the user's line that closes the profile, the new outline's corner);
  only an end that nothing else holds moves (an old corner that only other
  stale lines share gets a point of its own), only when the points
  constrained onto the line stay on what is left and no dimension measures
  it, and only when every used region keeps its name and area;

- a projection that would still not follow (kept, lost, or with stale or
  unfollowed entities left) is unlinked: its entities stay as fixed
  references and the sketch stops warning; one whose entities all go goes
  with them. A projection is never linked again by geometry
  (`by_geometry`): following by geometry moves its entities to the
  nearest curves of the source, which can change the profiles and faces
  later features and other sketches see;

- a region whose name changes and that a later feature uses is a warning;
  the whole is one undo step, and it is refused when there is nothing to
  clean up.

### Sketch commands > The face's outline in a sketch on a face

A sketch on a planar face of a body can start with the face's outline,
and a profile can be converted whole (mitcad#2051):

- `sketch.create` with `"project_face": true` on a planar face
  (`{"face": …, "body": …}`, also another component's with `occurrence`)
  projects the face's outline into the new sketch as `sketch.project`
  with the face as `source` and `"linked": true` does, in the undo step
  that adds the sketch (`Add Sketch2`). The result lists the outline's
  entities in `projected`; a projection that fails leaves the sketch
  empty, with the reason in `warnings`. Origin planes, construction
  planes and curved faces get nothing, and so does every call without
  the field (scripts, imports). Create Sketch in the application sets it
  from its Sketch preference. The outline is a linked projection of the
  face marked `"automatic": true` in the sketch's `projections` (saved
  with the design, mitcad#2197): like the face's own edges, its curves do
  not split an area the sketch's own curves close (see
  [Profile selections](#profile-selections)); a face outline the user
  projects with `sketch.project` has no mark and splits as any
  projection does. Project Again keeps the mark, Convert to Unlinked
  Sketch Geometry (which takes the projection away) drops it, and the converted
  curves are the user's from then on. `sketch.redefine_plane` keeps the
  projection (it stays a projection of the old face, which
  `sketch.clean_up_stale_projections` handles once that face is gone).
