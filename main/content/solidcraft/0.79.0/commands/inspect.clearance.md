{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.clearance",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.clearance.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.clearance.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.clearance.json)

## Input JSON Schema

Find the solid bodies that overlap, and those closer than \`clearance\`, in world placement. Distances are measured on the exact faces and edges; the meshes only rule pairs out. Mesh bodies aren't measured: each is listed in \`unchecked\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` against ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Only pairs with one body in \`bodies\` and the other here. |  |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to check (default: every solid body but those in \`against\`). |  |
| ` clearance ` | ` number \| null ` | No | Report pairs closer than this, in mm: 0 to 1 000 000 (default 0). | default: ` null `; minimum: ` 0 `; maximum: ` 1000000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` envelopes ` | ` boolean \| null ` | No | Component envelopes (\`solid.bounding\_solid\` with \`component\`) are left out unless named (the default, false); true checks each one instead of the bodies inside it, and a body named inside one means it. An envelope is never paired with a body inside it. | default: ` null ` |
| ` ignore_thread_engagement ` | ` boolean \| null ` | No | True leaves out of \`overlaps\` and \`near\` a threaded part in a tapped hole of its own thread (same designation, same axis, threads overlapping along it): the screw of the library and its tapped hole share the thread's volume by design. They stay listed in \`thread\_engagements\`. \`nearest\` is not filtered. Default false: they are reported as any other pair. | default: ` null ` |
| ` min_volume ` | ` number \| null ` | No | Smaller overlaps count as contact, in mm³ (default 0.01). | default: ` null `; minimum: ` 0 `; maximum: ` 1000000000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` nearest ` | ` number \| null ` | No | Each body of \`bodies\` gets its this many nearest others, 0 to 1000 (default 0); a fraction is rounded down. | default: ` null `; minimum: ` 0 `; maximum: ` 1000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` pairs ` | [` PairList `](#input-json-schema-type-pairlist) \| ` null ` | No | Exactly these pairs of bodies, each \`\[body\_a, body\_b\]\`, instead of every \`bodies\` × \`against\` pair: not together with \`bodies\` or \`against\`. A body paired with itself is refused; a pair listed twice, or in both orders, is checked once. |  |
| ` review ` | ` boolean \| null ` | No | True says of each pair found what became of it since the last saved check (\`assembly.clash\_review.save\_check\`): new, changed, open, to fix or accepted, and lists the saved findings that are fixed or could not be checked. \`clearance\`, \`min\_volume\`, \`tolerance\`, \`skip\_within\`, \`envelopes\` and \`ignore\_thread\_engagement\` are then the saved check's where they are left out. Only reads. Default false. | default: ` null ` |
| ` skip_within ` | ` enum ` | No | Pairs not to check: of bodies of one occurrence (\`occurrence\`), or inside one placed component, its subcomponents included (\`component\`). null checks every pair. | enum: ` ["occurrence", "component", null] ` |
| ` tolerance ` | ` number \| null ` | No | A gap below this is contact, 0, in mm: 0 to 1 (default 1e-6). | default: ` null `; minimum: ` 0 `; maximum: ` 1.0 `; exclusiveMaximum: ` 1000000000.0 ` |


### Structure: ` against `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` pairs `

- ` anyOf 1 ` — [` PairList `](#input-json-schema-type-pairlist)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type PairList

` array ` of (` array ` of (` string `))

Pairs of bodies: a list of \[body\_a, body\_b\]. maxItems: ` 100000 `

- ` Array item ` — ` array ` of (` string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` string `

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "PairList": {
      "description": "Pairs of bodies: a list of [body_a, body_b].",
      "items": {
        "items": {
          "type": "string"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "maxItems": 100000,
      "type": "array"
    },
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Find the solid bodies that overlap, and those closer than `clearance`, in world placement.\nDistances are measured on the exact faces and edges; the meshes only rule pairs out. Mesh\nbodies aren't measured: each is listed in `unchecked`.",
  "properties": {
    "against": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Only pairs with one body in `bodies` and the other here."
    },
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies to check (default: every solid body but those in `against`)."
    },
    "clearance": {
      "default": null,
      "description": "Report pairs closer than this, in mm: 0 to 1 000 000 (default 0).",
      "exclusiveMaximum": 1000000000.0,
      "maximum": 1000000.0,
      "minimum": 0,
      "type": [
        "number",
        "null"
      ]
    },
    "envelopes": {
      "default": null,
      "description": "Component envelopes (`solid.bounding_solid` with `component`) are left out unless named\n(the default, false); true checks each one instead of the bodies inside it, and a body\nnamed inside one means it. An envelope is never paired with a body inside it.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "ignore_thread_engagement": {
      "default": null,
      "description": "True leaves out of `overlaps` and `near` a threaded part in a tapped hole of its own\nthread (same designation, same axis, threads overlapping along it): the screw of the\nlibrary and its tapped hole share the thread's volume by design. They stay listed in\n`thread_engagements`. `nearest` is not filtered. Default false: they are reported as any\nother pair.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "min_volume": {
      "default": null,
      "description": "Smaller overlaps count as contact, in mm³ (default 0.01).",
      "exclusiveMaximum": 1000000000.0,
      "maximum": 1000000000.0,
      "minimum": 0,
      "type": [
        "number",
        "null"
      ]
    },
    "nearest": {
      "default": null,
      "description": "Each body of `bodies` gets its this many nearest others, 0 to 1000 (default 0); a\nfraction is rounded down.",
      "exclusiveMaximum": 1000000000.0,
      "maximum": 1000.0,
      "minimum": 0,
      "type": [
        "number",
        "null"
      ]
    },
    "pairs": {
      "anyOf": [
        {
          "$ref": "#/$defs/PairList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Exactly these pairs of bodies, each `[body_a, body_b]`, instead of every `bodies` ×\n`against` pair: not together with `bodies` or `against`. A body paired with itself is\nrefused; a pair listed twice, or in both orders, is checked once."
    },
    "review": {
      "default": null,
      "description": "True says of each pair found what became of it since the last saved check\n(`assembly.clash_review.save_check`): new, changed, open, to fix or accepted, and lists the\nsaved findings that are fixed or could not be checked. `clearance`, `min_volume`,\n`tolerance`, `skip_within`, `envelopes` and `ignore_thread_engagement` are then the saved\ncheck's where they are left out. Only reads. Default false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "skip_within": {
      "description": "Pairs not to check: of bodies of one occurrence (`occurrence`), or inside one placed component, its subcomponents included (`component`). null checks every pair.",
      "enum": [
        "occurrence",
        "component",
        null
      ]
    },
    "tolerance": {
      "default": null,
      "description": "A gap below this is contact, 0, in mm: 0 to 1 (default 1e-6).",
      "exclusiveMaximum": 1000000000.0,
      "maximum": 1.0,
      "minimum": 0,
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "ClearanceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.clearance\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes | How many solid bodies were checked. | minimum: ` 0 `; format: ` "uint" ` |
| ` elapsed_ms ` | ` number ` | Yes | How long it took (ms): the same as \`ms\`. | format: ` "double" ` |
| ` ms ` | ` number ` | Yes | How long it took (ms). | format: ` "double" ` |
| ` near ` | ` array ` of ([` Reviewed2 `](#output-json-schema-type-reviewed2)) | Yes | Pairs closer than \`clearance\`, nearest first; a pair in contact is at 0. |  |
| ` nearest ` | ` object ` | Yes | With \`nearest\`: each body of \`bodies\`, with its nearest others (pairs in \`unchecked\` are omitted). |  |
| ` overlaps ` | ` array ` of ([` Reviewed `](#output-json-schema-type-reviewed)) | Yes | Pairs that share at least \`min\_volume\`. |  |
| ` pairs_checked ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` pairs_pruned ` | ` integer ` | Yes | Pairs ruled out by their boxes. | minimum: ` 0 `; format: ` "uint" ` |
| ` pairs_reused ` | ` integer ` | Yes | Of those, the pairs measured by an earlier call: neither body changed or moved since. | minimum: ` 0 `; format: ` "uint" ` |
| ` pairs_tested ` | ` integer ` | Yes | The pairs tested: measured now or taken from an earlier call, as \`pairs\_checked\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` truncated ` | ` boolean ` | Yes | Whether there were more pairs than one call measures. |  |
| ` unchecked ` | ` array ` of ([` Unchecked `](#output-json-schema-type-unchecked)) | Yes | Pairs whose overlap couldn't be worked out, and each mesh body, which isn't measured (\`b\` is then \`null\`). |  |
| ` unchecked_count ` | ` integer ` | Yes | Number of entries in \`unchecked\`: non-zero means the check is incomplete, so empty \`overlaps\` must not be read as clean while this is greater than 0. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` intended ` | ` array ` of ([` Reviewed3 `](#output-json-schema-type-reviewed3)) | No | The pairs that overlap or are closer than \`clearance\` but were declared intended, for the session (\`inspect.interference\`'s \`exclude\_pairs\` with a reason) or saved in the design (\`assembly.intended\_contact.add\`): left out of \`overlaps\` and \`near\`. Absent when there are none. |  |
| ` note ` | ` string \| null ` | No | Why nothing was compared, when the call's parameters make no pair. Absent otherwise. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` review ` | [` ReviewSummary `](#output-json-schema-type-reviewsummary) \| ` null ` | No | With \`review\`: how the check compares with the last saved one. Absent without it. |  |
| ` thread_engagements ` | ` array ` of ([` ThreadEngagement `](#output-json-schema-type-threadengagement)) | No | The pairs of \`overlaps\` and \`near\` that are a threaded part in a tapped hole of its own thread. Absent when there are none; left out of those two lists with \`ignore\_thread\_engagement\`. |  |
| ` thread_hand_mismatches ` | ` array ` of ([` ThreadHandMismatch `](#output-json-schema-type-threadhandmismatch)) | No | The pairs of \`overlaps\` and \`near\` that are a threaded part on the axis of a tapped hole of its size but of the other hand: why they are no thread engagement. Absent when there are none. |  |


### Structure: ` intended `

- ` Array item ` — [` Reviewed3 `](#output-json-schema-type-reviewed3)

### Structure: ` near `

- ` Array item ` — [` Reviewed2 `](#output-json-schema-type-reviewed2)

### Structure: ` overlaps `

- ` Array item ` — [` Reviewed `](#output-json-schema-type-reviewed)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` review `

- ` anyOf 1 ` — [` ReviewSummary `](#output-json-schema-type-reviewsummary)
- ` anyOf 2 ` — ` null `

### Structure: ` thread_engagements `

- ` Array item ` — [` ThreadEngagement `](#output-json-schema-type-threadengagement)

### Structure: ` thread_hand_mismatches `

- ` Array item ` — [` ThreadHandMismatch `](#output-json-schema-type-threadhandmismatch)

### Structure: ` unchecked `

- ` Array item ` — [` Unchecked `](#output-json-schema-type-unchecked)

### Referenced types

#### Output JSON Schema type ClashChange

` "moved" ` \| ` "value" `

What changed about a pair.

- ` oneOf 1 ` — ` "moved" `: The overlap is at another place of one of the bodies, also round a centre that stayed, or the bodies moved against each other, by more than 0.1 mm (\`moved\_mm\`). The overlap or gap may be another one as well.
- ` oneOf 2 ` — ` "value" `: The shared volume or the gap differs by more than 1 % and by more than the check's \`min\_volume\` or \`tolerance\`.

#### Output JSON Schema type ClashDecisionState

` "accepted" ` \| ` "to_fix" ` \| ` "open" `

What a person decided about a pair.

- ` oneOf 1 ` — ` "accepted" `: They are meant to meet. The same as an intended contact (\`assembly.intended\_contact.add\`).
- ` oneOf 2 ` — ` "to_fix" `: A clash to be fixed.
- ` oneOf 3 ` — ` "open" `: Not settled yet.

#### Output JSON Schema type ClashState

` "new" ` \| ` "changed" ` \| ` "open" ` \| ` "to_fix" ` \| ` "accepted" ` \| ` "fixed" ` \| ` "not_checked" `

A pair's state, seen from the last saved check.

- ` oneOf 1 ` — ` "new" `: Not in the last saved check, and nothing decided.
- ` oneOf 2 ` — ` "changed" `: The overlap, the gap or the place is another one than the one decided on, or than the one in the last saved check when nothing was decided.
- ` oneOf 3 ` — ` "open" `: As it was, and not settled.
- ` oneOf 4 ` — ` "to_fix" `: As it was, to be fixed.
- ` oneOf 5 ` — ` "accepted" `: As it was, accepted.
- ` oneOf 6 ` — ` "fixed" `: In the last saved check, and measured clear now.
- ` oneOf 7 ` — ` "not_checked" `: In the last saved check, or decided, and not measured by this check. Never read as fixed.

#### Output JSON Schema type ClashValue

` object `

What a check compares a pair with: the overlap or the gap it had.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center ` | ` array \| null ` | No | Where that volume had its centre. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` distance_mm ` | ` number \| null ` | No | How far apart they were, when they did not overlap (mm). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` volume_mm3 ` | ` number \| null ` | No | The volume the two shared, when they overlapped (mm³). | format: ` "double" ` |


#### Output JSON Schema type FixedPair

` object `

A saved finding that is gone.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` b ` | ` string ` | Yes |  |  |
| ` was ` | [` ClashValue `](#output-json-schema-type-clashvalue) | Yes | The overlap or gap it had. |  |
| ` decision ` | [` ClashDecisionState `](#output-json-schema-type-clashdecisionstate) \| ` null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` gone ` | ` array ` of (` string `) | No | Which of the two the design no longer has, by the name it had. Absent when it has both. |  |
| ` reason ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type Neighbour

` object `

One of a body's nearest others.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` distance_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type NotCheckedPair

` object `

A pair that was not checked.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` b ` | ` string ` | Yes |  |  |
| ` why ` | ` string ` | Yes | Why it was not. |  |
| ` decision ` | [` ClashDecisionState `](#output-json-schema-type-clashdecisionstate) \| ` null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | ` string \| null ` | No |  |  |
| ` was ` | [` ClashValue `](#output-json-schema-type-clashvalue) \| ` null ` | No | The overlap or gap saved of it; absent for a pair the last saved check did not find. |  |


#### Output JSON Schema type OverlapBounds

` object `

A box, by its corners.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PairReview

` object `

What became of a pair since the last saved check.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` state ` | [` ClashState `](#output-json-schema-type-clashstate) | Yes |  |  |
| ` change ` | [` ClashChange `](#output-json-schema-type-clashchange) \| ` null ` | No | For a changed pair: what changed. |  |
| ` decision ` | [` ClashDecisionState `](#output-json-schema-type-clashdecisionstate) \| ` null ` | No | What was decided about the pair; absent when nobody did. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` moved_mm ` | ` number \| null ` | No | For a pair that moved: how far (mm). | format: ` "double" ` |
| ` reason ` | ` string \| null ` | No | The reason saved with the decision. |  |
| ` was ` | [` ClashValue `](#output-json-schema-type-clashvalue) \| ` null ` | No | For a changed pair: the overlap or gap it is compared with. |  |


#### Output JSON Schema type ReviewCounts

` object `

How many pairs are in each state.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` accepted ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` changed ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` fixed ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` new ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` not_checked ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` open ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` to_fix ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ReviewSummary

` object `

How a check compares with the last saved one.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` counts ` | [` ReviewCounts `](#output-json-schema-type-reviewcounts) | Yes |  |  |
| ` fixed ` | ` array ` of ([` FixedPair `](#output-json-schema-type-fixedpair)) | Yes | The saved findings that are gone: their bodies were measured clear of each other, or one of them is not in the design any more (\`gone\`). |  |
| ` not_checked ` | ` array ` of ([` NotCheckedPair `](#output-json-schema-type-notcheckedpair)) | Yes | The saved findings this check does not answer, and the pairs of \`unchecked\`, with why. |  |
| ` compared_with ` | [` SavedCheck `](#output-json-schema-type-savedcheck) \| ` null ` | No | The last saved check; absent when the design has none, and every pair nobody decided about is new. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Reviewed

` object `

A pair found, and with \`review\` what became of it since the last saved check.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` area_mm2 ` | ` number ` | Yes | The area of the shared volume's surface (mm²). | format: ` "double" ` |
| ` b ` | ` string ` | Yes |  |  |
| ` bbox ` | [` OverlapBounds `](#output-json-schema-type-overlapbounds) | Yes |  |  |
| ` center ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` volume_mm3 ` | ` number ` | Yes | The volume they share (mm³). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` review ` | [` PairReview `](#output-json-schema-type-pairreview) \| ` null ` | No | With \`review\`: the pair's state. Absent without it. |  |


#### Output JSON Schema type Reviewed2

` object `

A pair found, and with \`review\` what became of it since the last saved check.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` b ` | ` string ` | Yes |  |  |
| ` distance_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` from ` | ` array ` of (` number `) | Yes | The nearest point on \`a\`. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` to ` | ` array ` of (` number `) | Yes | The nearest point on \`b\`. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` exact ` | ` boolean \| null ` | No | \`false\` when measured on the meshes, or where the search for the nearest points ended while the gap was still closing; absent when measured on the exact faces and edges. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` overlap_mm3 ` | ` number \| null ` | No | For a contact: the volume they share, below \`min\_volume\` (mm³). | format: ` "double" ` |
| ` review ` | [` PairReview `](#output-json-schema-type-pairreview) \| ` null ` | No | With \`review\`: the pair's state. Absent without it. |  |


#### Output JSON Schema type Reviewed3

` object `

A pair found, and with \`review\` what became of it since the last saved check.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` b ` | ` string ` | Yes |  |  |
| ` reason ` | ` string ` | Yes | Why the two are meant to meet, as declared. |  |
| ` distance_mm ` | ` number \| null ` | No | How far apart they are, when they do not overlap (mm; 0 in contact). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` review ` | [` PairReview `](#output-json-schema-type-pairreview) \| ` null ` | No | With \`review\`: the pair's state. Absent without it. |  |
| ` saved ` | [` SavedContactSides `](#output-json-schema-type-savedcontactsides) \| ` null ` | No | The saved intended contact that covers the pair, its two sides as saved. To remove it, pass each side's value to \`assembly.intended\_contact.remove\` as \`a\` and \`b\` (a body's name from \`body\` or \`gone\_body\`, an occurrence's id from \`occurrence\`), not the object that holds it. Absent when the pair was declared for this session only (\`inspect.interference\`'s \`exclude\_pairs\` with a reason), which is not saved; present beside \`session\` when the pair is both saved and declared for the session. |  |
| ` session ` | ` boolean ` | No | True when the pair is declared for this session (\`inspect.interference\`'s \`exclude\_pairs\` with a reason): that reason is the one shown, and removing the saved contact leaves the pair intended until the session ends. Absent otherwise. |  |
| ` volume_mm3 ` | ` number \| null ` | No | The volume they share, when they overlap (mm³). | format: ` "double" ` |


#### Output JSON Schema type SavedCheck

` object `

The saved check: its settings, as \`inspect.clearance\` takes them, and how much it found.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clearance ` | ` number ` | Yes |  | format: ` "double" ` |
| ` findings ` | ` integer ` | Yes | How many findings are saved to compare with. | minimum: ` 0 `; format: ` "uint" ` |
| ` min_volume ` | ` number ` | Yes |  | format: ` "double" ` |
| ` tolerance ` | ` number ` | Yes |  | format: ` "double" ` |
| ` configuration ` | ` string \| null ` | No | The configuration that was active. Absent for none. |  |
| ` envelopes ` | ` boolean ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` ignore_thread_engagement ` | ` boolean ` | No |  |  |
| ` skip_within ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type SavedContactSide

` object `

One side of a saved intended contact: a body by name, an occurrence by id, or a body that is gone by the name it had. \`assembly.intended\_contact.remove\` takes the value, not this object.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string \| null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` gone_body ` | ` string \| null ` | No | A body side whose body is gone (another body was later renamed to its name): it matches no body. |  |
| ` occurrence ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |


#### Output JSON Schema type SavedContactSides

` object `

A saved intended contact's two sides as saved.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` SavedContactSide `](#output-json-schema-type-savedcontactside) | Yes |  |  |
| ` b ` | [` SavedContactSide `](#output-json-schema-type-savedcontactside) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ThreadEngagement

` object `

A threaded part in a tapped hole of its own thread: the same designation, on the same axis. Shared by \`inspect.clearance\` and \`inspect.interference\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The body with the external thread (the screw). |  |
| ` b ` | ` string ` | Yes | The body with the internal thread (the tapped hole). |  |
| ` designation ` | ` string ` | Yes | The thread's designation, as the screw records it (\`M6\`). |  |
| ` engagement_length_mm ` | ` number ` | Yes | How far the two threads overlap along their common axis (mm). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ThreadHandMismatch

` object `

A threaded part on the axis of a tapped hole of its size and pitch but of the other hand, such as a right-hand screw in a hole of a mirrored body (a body mirror makes a right-hand thread left-hand). Still a collision: it stays in the findings, \`ignore\_thread\_engagement\` or not. Shared by \`inspect.clearance\` and \`inspect.interference\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The body with the external thread (the screw). |  |
| ` b ` | ` string ` | Yes | The body with the internal thread (the tapped hole). |  |
| ` designation ` | ` string ` | Yes | The thread's designation, as the screw records it (\`M6\`). |  |
| ` hole_hand ` | ` string ` | Yes | The tapped hole's hand: \`right\`, \`left\` or \`both\`. |  |
| ` overlap_length_mm ` | ` number ` | Yes | How far the two threaded stretches overlap along their common axis (mm). | format: ` "double" ` |
| ` screw_hand ` | ` string ` | Yes | The screw's hand: \`right\`, \`left\` or \`both\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Unchecked

` object `

A pair, or a mesh body, that wasn't measured.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` b ` | ` string \| null ` | Yes | The other body; \`null\` for a mesh body. |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` distance_mm ` | ` number \| null ` | No | Non-boolean minimum distance between the pair (mm), when overlap could not be worked out but the boundary distance was still computable; absent for mesh bodies or when distance could not be computed. | format: ` "double" ` |
| ` exact ` | ` boolean \| null ` | No | \`false\` when \`distance\_mm\` was measured on the meshes, or where the search for the nearest points ended while the gap was still closing; absent when measured on the exact faces and edges or when \`distance\_mm\` is absent. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ClashChange": {
      "description": "What changed about a pair.",
      "oneOf": [
        {
          "const": "moved",
          "description": "The overlap is at another place of one of the bodies, also round a centre that stayed, or\nthe bodies moved against each other, by more than 0.1 mm (`moved_mm`). The overlap or gap\nmay be another one as well.",
          "type": "string"
        },
        {
          "const": "value",
          "description": "The shared volume or the gap differs by more than 1 % and by more than the check's\n`min_volume` or `tolerance`.",
          "type": "string"
        }
      ]
    },
    "ClashDecisionState": {
      "description": "What a person decided about a pair.",
      "oneOf": [
        {
          "const": "accepted",
          "description": "They are meant to meet. The same as an intended contact (`assembly.intended_contact.add`).",
          "type": "string"
        },
        {
          "const": "to_fix",
          "description": "A clash to be fixed.",
          "type": "string"
        },
        {
          "const": "open",
          "description": "Not settled yet.",
          "type": "string"
        }
      ]
    },
    "ClashState": {
      "description": "A pair's state, seen from the last saved check.",
      "oneOf": [
        {
          "const": "new",
          "description": "Not in the last saved check, and nothing decided.",
          "type": "string"
        },
        {
          "const": "changed",
          "description": "The overlap, the gap or the place is another one than the one decided on, or than the one\nin the last saved check when nothing was decided.",
          "type": "string"
        },
        {
          "const": "open",
          "description": "As it was, and not settled.",
          "type": "string"
        },
        {
          "const": "to_fix",
          "description": "As it was, to be fixed.",
          "type": "string"
        },
        {
          "const": "accepted",
          "description": "As it was, accepted.",
          "type": "string"
        },
        {
          "const": "fixed",
          "description": "In the last saved check, and measured clear now.",
          "type": "string"
        },
        {
          "const": "not_checked",
          "description": "In the last saved check, or decided, and not measured by this check. Never read as fixed.",
          "type": "string"
        }
      ]
    },
    "ClashValue": {
      "description": "What a check compares a pair with: the overlap or the gap it had.",
      "properties": {
        "center": {
          "description": "Where that volume had its centre.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "distance_mm": {
          "description": "How far apart they were, when they did not overlap (mm).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "volume_mm3": {
          "description": "The volume the two shared, when they overlapped (mm³).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "FixedPair": {
      "description": "A saved finding that is gone.",
      "properties": {
        "a": {
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "decision": {
          "anyOf": [
            {
              "$ref": "#/$defs/ClashDecisionState"
            },
            {
              "type": "null"
            }
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gone": {
          "description": "Which of the two the design no longer has, by the name it had. Absent when it has both.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "reason": {
          "type": [
            "string",
            "null"
          ]
        },
        "was": {
          "$ref": "#/$defs/ClashValue",
          "description": "The overlap or gap it had."
        }
      },
      "required": [
        "a",
        "b",
        "was"
      ],
      "type": "object"
    },
    "Neighbour": {
      "description": "One of a body's nearest others.",
      "properties": {
        "body": {
          "type": "string"
        },
        "distance_mm": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "body",
        "distance_mm"
      ],
      "type": "object"
    },
    "NotCheckedPair": {
      "description": "A pair that was not checked.",
      "properties": {
        "a": {
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "decision": {
          "anyOf": [
            {
              "$ref": "#/$defs/ClashDecisionState"
            },
            {
              "type": "null"
            }
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "type": [
            "string",
            "null"
          ]
        },
        "was": {
          "anyOf": [
            {
              "$ref": "#/$defs/ClashValue"
            },
            {
              "type": "null"
            }
          ],
          "description": "The overlap or gap saved of it; absent for a pair the last saved check did not find."
        },
        "why": {
          "description": "Why it was not.",
          "type": "string"
        }
      },
      "required": [
        "a",
        "b",
        "why"
      ],
      "type": "object"
    },
    "OverlapBounds": {
      "description": "A box, by its corners.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "min": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "min",
        "max"
      ],
      "type": "object"
    },
    "PairReview": {
      "description": "What became of a pair since the last saved check.",
      "properties": {
        "change": {
          "anyOf": [
            {
              "$ref": "#/$defs/ClashChange"
            },
            {
              "type": "null"
            }
          ],
          "description": "For a changed pair: what changed."
        },
        "decision": {
          "anyOf": [
            {
              "$ref": "#/$defs/ClashDecisionState"
            },
            {
              "type": "null"
            }
          ],
          "description": "What was decided about the pair; absent when nobody did."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "moved_mm": {
          "description": "For a pair that moved: how far (mm).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "reason": {
          "description": "The reason saved with the decision.",
          "type": [
            "string",
            "null"
          ]
        },
        "state": {
          "$ref": "#/$defs/ClashState"
        },
        "was": {
          "anyOf": [
            {
              "$ref": "#/$defs/ClashValue"
            },
            {
              "type": "null"
            }
          ],
          "description": "For a changed pair: the overlap or gap it is compared with."
        }
      },
      "required": [
        "state"
      ],
      "type": "object"
    },
    "ReviewCounts": {
      "description": "How many pairs are in each state.",
      "properties": {
        "accepted": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "changed": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fixed": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "new": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "not_checked": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "open": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "to_fix": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "new",
        "changed",
        "open",
        "to_fix",
        "accepted",
        "fixed",
        "not_checked"
      ],
      "type": "object"
    },
    "ReviewSummary": {
      "description": "How a check compares with the last saved one.",
      "properties": {
        "compared_with": {
          "anyOf": [
            {
              "$ref": "#/$defs/SavedCheck"
            },
            {
              "type": "null"
            }
          ],
          "description": "The last saved check; absent when the design has none, and every pair nobody decided about\nis new."
        },
        "counts": {
          "$ref": "#/$defs/ReviewCounts"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fixed": {
          "description": "The saved findings that are gone: their bodies were measured clear of each other, or one of\nthem is not in the design any more (`gone`).",
          "items": {
            "$ref": "#/$defs/FixedPair"
          },
          "type": "array"
        },
        "not_checked": {
          "description": "The saved findings this check does not answer, and the pairs of `unchecked`, with why.",
          "items": {
            "$ref": "#/$defs/NotCheckedPair"
          },
          "type": "array"
        }
      },
      "required": [
        "counts",
        "fixed",
        "not_checked"
      ],
      "type": "object"
    },
    "Reviewed": {
      "description": "A pair found, and with `review` what became of it since the last saved check.",
      "properties": {
        "a": {
          "type": "string"
        },
        "area_mm2": {
          "description": "The area of the shared volume's surface (mm²).",
          "format": "double",
          "type": "number"
        },
        "b": {
          "type": "string"
        },
        "bbox": {
          "$ref": "#/$defs/OverlapBounds"
        },
        "center": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "review": {
          "anyOf": [
            {
              "$ref": "#/$defs/PairReview"
            },
            {
              "type": "null"
            }
          ],
          "description": "With `review`: the pair's state. Absent without it."
        },
        "volume_mm3": {
          "description": "The volume they share (mm³).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "a",
        "b",
        "volume_mm3",
        "area_mm2",
        "bbox",
        "center"
      ],
      "type": "object"
    },
    "Reviewed2": {
      "description": "A pair found, and with `review` what became of it since the last saved check.",
      "properties": {
        "a": {
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "distance_mm": {
          "format": "double",
          "type": "number"
        },
        "exact": {
          "description": "`false` when measured on the meshes, or where the search for the nearest points ended while\nthe gap was still closing; absent when measured on the exact faces and edges.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "description": "The nearest point on `a`.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "overlap_mm3": {
          "description": "For a contact: the volume they share, below `min_volume` (mm³).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "review": {
          "anyOf": [
            {
              "$ref": "#/$defs/PairReview"
            },
            {
              "type": "null"
            }
          ],
          "description": "With `review`: the pair's state. Absent without it."
        },
        "to": {
          "description": "The nearest point on `b`.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "a",
        "b",
        "distance_mm",
        "from",
        "to"
      ],
      "type": "object"
    },
    "Reviewed3": {
      "description": "A pair found, and with `review` what became of it since the last saved check.",
      "properties": {
        "a": {
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "distance_mm": {
          "description": "How far apart they are, when they do not overlap (mm; 0 in contact).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "description": "Why the two are meant to meet, as declared.",
          "type": "string"
        },
        "review": {
          "anyOf": [
            {
              "$ref": "#/$defs/PairReview"
            },
            {
              "type": "null"
            }
          ],
          "description": "With `review`: the pair's state. Absent without it."
        },
        "saved": {
          "anyOf": [
            {
              "$ref": "#/$defs/SavedContactSides"
            },
            {
              "type": "null"
            }
          ],
          "description": "The saved intended contact that covers the pair, its two sides as saved. To remove it,\npass each side's value to `assembly.intended_contact.remove` as `a` and `b` (a body's\nname from `body` or `gone_body`, an occurrence's id from `occurrence`), not the object\nthat holds it. Absent when the pair was declared for this session only\n(`inspect.interference`'s `exclude_pairs` with a reason), which is not saved; present\nbeside `session` when the pair is both saved and declared for the session."
        },
        "session": {
          "description": "True when the pair is declared for this session (`inspect.interference`'s\n`exclude_pairs` with a reason): that reason is the one shown, and removing the saved\ncontact leaves the pair intended until the session ends. Absent otherwise.",
          "type": "boolean"
        },
        "volume_mm3": {
          "description": "The volume they share, when they overlap (mm³).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "a",
        "b",
        "reason"
      ],
      "type": "object"
    },
    "SavedCheck": {
      "description": "The saved check: its settings, as `inspect.clearance` takes them, and how much it found.",
      "properties": {
        "clearance": {
          "format": "double",
          "type": "number"
        },
        "configuration": {
          "description": "The configuration that was active. Absent for none.",
          "type": [
            "string",
            "null"
          ]
        },
        "envelopes": {
          "type": "boolean"
        },
        "findings": {
          "description": "How many findings are saved to compare with.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "ignore_thread_engagement": {
          "type": "boolean"
        },
        "min_volume": {
          "format": "double",
          "type": "number"
        },
        "skip_within": {
          "type": [
            "string",
            "null"
          ]
        },
        "tolerance": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "clearance",
        "min_volume",
        "tolerance",
        "findings"
      ],
      "type": "object"
    },
    "SavedContactSide": {
      "description": "One side of a saved intended contact: a body by name, an occurrence by id, or a body that is\ngone by the name it had. `assembly.intended_contact.remove` takes the value, not this object.",
      "properties": {
        "body": {
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gone_body": {
          "description": "A body side whose body is gone (another body was later renamed to its name): it matches\nno body.",
          "type": [
            "string",
            "null"
          ]
        },
        "occurrence": {
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "SavedContactSides": {
      "description": "A saved intended contact's two sides as saved.",
      "properties": {
        "a": {
          "$ref": "#/$defs/SavedContactSide"
        },
        "b": {
          "$ref": "#/$defs/SavedContactSide"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "a",
        "b"
      ],
      "type": "object"
    },
    "ThreadEngagement": {
      "description": "A threaded part in a tapped hole of its own thread: the same designation, on the same axis.\nShared by `inspect.clearance` and `inspect.interference`.",
      "properties": {
        "a": {
          "description": "The body with the external thread (the screw).",
          "type": "string"
        },
        "b": {
          "description": "The body with the internal thread (the tapped hole).",
          "type": "string"
        },
        "designation": {
          "description": "The thread's designation, as the screw records it (`M6`).",
          "type": "string"
        },
        "engagement_length_mm": {
          "description": "How far the two threads overlap along their common axis (mm).",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "a",
        "b",
        "designation",
        "engagement_length_mm"
      ],
      "type": "object"
    },
    "ThreadHandMismatch": {
      "description": "A threaded part on the axis of a tapped hole of its size and pitch but of the other hand,\nsuch as a right-hand screw in a hole of a mirrored body (a body mirror makes a right-hand\nthread left-hand). Still a collision: it stays in the findings, `ignore_thread_engagement`\nor not. Shared by `inspect.clearance` and `inspect.interference`.",
      "properties": {
        "a": {
          "description": "The body with the external thread (the screw).",
          "type": "string"
        },
        "b": {
          "description": "The body with the internal thread (the tapped hole).",
          "type": "string"
        },
        "designation": {
          "description": "The thread's designation, as the screw records it (`M6`).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hole_hand": {
          "description": "The tapped hole's hand: `right`, `left` or `both`.",
          "type": "string"
        },
        "overlap_length_mm": {
          "description": "How far the two threaded stretches overlap along their common axis (mm).",
          "format": "double",
          "type": "number"
        },
        "screw_hand": {
          "description": "The screw's hand: `right`, `left` or `both`.",
          "type": "string"
        }
      },
      "required": [
        "a",
        "b",
        "designation",
        "screw_hand",
        "hole_hand",
        "overlap_length_mm"
      ],
      "type": "object"
    },
    "Unchecked": {
      "description": "A pair, or a mesh body, that wasn't measured.",
      "properties": {
        "a": {
          "type": "string"
        },
        "b": {
          "description": "The other body; `null` for a mesh body.",
          "type": [
            "string",
            "null"
          ]
        },
        "distance_mm": {
          "description": "Non-boolean minimum distance between the pair (mm), when overlap could not be worked out\nbut the boundary distance was still computable; absent for mesh bodies or when distance\ncould not be computed.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "exact": {
          "description": "`false` when `distance_mm` was measured on the meshes, or where the search for the nearest\npoints ended while the gap was still closing; absent when measured on the exact faces and\nedges or when `distance_mm` is absent.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "a",
        "b",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.clearance` returns.",
  "properties": {
    "bodies": {
      "description": "How many solid bodies were checked.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "elapsed_ms": {
      "description": "How long it took (ms): the same as `ms`.",
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "intended": {
      "description": "The pairs that overlap or are closer than `clearance` but were declared intended, for the\nsession (`inspect.interference`'s `exclude_pairs` with a reason) or saved in the design\n(`assembly.intended_contact.add`): left out of `overlaps` and `near`. Absent when there are\nnone.",
      "items": {
        "$ref": "#/$defs/Reviewed3"
      },
      "type": "array"
    },
    "ms": {
      "description": "How long it took (ms).",
      "format": "double",
      "type": "number"
    },
    "near": {
      "description": "Pairs closer than `clearance`, nearest first; a pair in contact is at 0.",
      "items": {
        "$ref": "#/$defs/Reviewed2"
      },
      "type": "array"
    },
    "nearest": {
      "additionalProperties": {
        "items": {
          "$ref": "#/$defs/Neighbour"
        },
        "type": "array"
      },
      "description": "With `nearest`: each body of `bodies`, with its nearest others (pairs in `unchecked` are\nomitted).",
      "type": "object"
    },
    "note": {
      "description": "Why nothing was compared, when the call's parameters make no pair. Absent otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "overlaps": {
      "description": "Pairs that share at least `min_volume`.",
      "items": {
        "$ref": "#/$defs/Reviewed"
      },
      "type": "array"
    },
    "pairs_checked": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pairs_pruned": {
      "description": "Pairs ruled out by their boxes.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pairs_reused": {
      "description": "Of those, the pairs measured by an earlier call: neither body changed or moved since.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pairs_tested": {
      "description": "The pairs tested: measured now or taken from an earlier call, as `pairs_checked`.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "review": {
      "anyOf": [
        {
          "$ref": "#/$defs/ReviewSummary"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `review`: how the check compares with the last saved one. Absent without it."
    },
    "thread_engagements": {
      "description": "The pairs of `overlaps` and `near` that are a threaded part in a tapped hole of its own\nthread. Absent when there are none; left out of those two lists with\n`ignore_thread_engagement`.",
      "items": {
        "$ref": "#/$defs/ThreadEngagement"
      },
      "type": "array"
    },
    "thread_hand_mismatches": {
      "description": "The pairs of `overlaps` and `near` that are a threaded part on the axis of a tapped hole\nof its size but of the other hand: why they are no thread engagement. Absent when there\nare none.",
      "items": {
        "$ref": "#/$defs/ThreadHandMismatch"
      },
      "type": "array"
    },
    "truncated": {
      "description": "Whether there were more pairs than one call measures.",
      "type": "boolean"
    },
    "unchecked": {
      "description": "Pairs whose overlap couldn't be worked out, and each mesh body, which isn't measured\n(`b` is then `null`).",
      "items": {
        "$ref": "#/$defs/Unchecked"
      },
      "type": "array"
    },
    "unchecked_count": {
      "description": "Number of entries in `unchecked`: non-zero means the check is incomplete, so empty\n`overlaps` must not be read as clean while this is greater than 0.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "overlaps",
    "near",
    "nearest",
    "unchecked",
    "unchecked_count",
    "bodies",
    "pairs_checked",
    "pairs_reused",
    "pairs_pruned",
    "pairs_tested",
    "truncated",
    "ms",
    "elapsed_ms"
  ],
  "title": "Clearance",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies?: [names] (default: every solid body, in world placement, but those in `against`; mesh bodies are not measured); against?: [names] (only pairs with one body in `bodies` and the other here); ignore_thread_engagement?: bool (default false: a threaded part of the library seated in a tapped hole of its own thread, same size and pitch on the same axis, is listed in thread_engagements: [{a: the screw, b: the tapped body, designation, engagement_length_mm}] and also stays in overlaps and near; true: it is left out of overlaps and near; a screw on the axis of a tapped hole of its size and pitch but of the other hand, such as one in a hole of a mirrored body (a body mirror makes a right-hand thread left-hand), stays in overlaps and near either way and is listed in thread_hand_mismatches: [{a: the screw, b: the tapped body, designation, screw_hand, hole_hand, overlap_length_mm}]); min_volume?: mm³ (default 0.01: smaller overlaps count as contact); clearance?: mm (default 0: report pairs closer than this); nearest?: n (each body of `bodies` gets its n nearest others); pairs?: [[body_a, body_b], …] (exactly these pairs, no `bodies` × `against` product: not with `bodies` or `against`; a body paired with itself is refused, a pair listed twice or in both orders is checked once); skip_within?: "occurrence" (pairs of bodies of one occurrence) | "component" (pairs of bodies inside one placed component, its subcomponents included) | null; envelopes?: bool (default false: component envelopes, solid.bounding_solid with `component`, are left out unless named; true: each is checked instead of the bodies inside it, and a body named inside one means it; an envelope is never paired with a body inside it); tolerance?: mm (default 1e-6: a gap below it is contact, 0); review?: bool (default false; true compares with the last saved check, assembly.clash_review.save_check, whose settings count where this call gives none: each pair of overlaps, near and intended then has review: {state: new | changed | open | to_fix | accepted, decision?: accepted | to_fix | open and reason? (what assembly.clash_review.set or assembly.intended_contact.add saved), change?: moved | value, was?: {volume_mm3?, center?, distance_mm?}, moved_mm?}, and the reply has review: {compared_with? (the saved check), counts {new, changed, open, to_fix, accepted, fixed, not_checked}, fixed: [{a, b, was, decision?, reason?, gone?: [names of the bodies the design no longer has]}], not_checked: [{a, b, why, was?, decision?, reason?}]}; changed: the volume or gap differs by more than 1 % and more than min_volume or tolerance, or the overlap moved by more than 0.1 mm as seen from one of the bodies, or the bodies against each other (not when both moved together, or one only turned about its own centre); a finding is fixed only when the pair was measured clear or a body is gone) → overlaps: [{a, b, volume_mm3, area_mm2, bbox, center}] and near (below) leave out the pairs declared intended, for the session (inspect.interference exclude_pairs with a reason) or saved in the design (assembly.intended_contact.add): those are intended?: [{a, b, reason, volume_mm3? | distance_mm?, saved?: {a, b: {body? | occurrence? | gone_body?}} (the saved contact's sides: pass each one's value, a body's name or an occurrence's id, to assembly.intended_contact.remove; absent for a pair declared for this session only), session?: true (declared for this session, whose reason is shown; removing the saved contact leaves it intended until the session ends)}]; near: [{a, b, distance_mm, from, to, overlap_mm3?: a contact's shared volume below min_volume, exact?: false when measured on the meshes, or where the search for the nearest points ended while the gap was still closing}], nearest by body (the same for pairs that overlap: 0); nearest: {body: [{body, distance_mm}]} (omits pairs in unchecked); unchecked: [{a, b, reason, distance_mm?, exact?}] (pairs whose overlap could not be worked out, with non-boolean minimum distance when computable and exact: false as in near; each mesh body, STL/3MF/OBJ import, is not measured and is listed as {a: name, b: null, reason: "mesh body: not checked"}, also when named in `bodies` or `against`; each pair with an open body (surface body or open shell) that touches or lies inside the other is listed with reason "open body: not checked ..." (and distance_mm when computable); the result's `bodies` counts the solid bodies only); unchecked_count (length of `unchecked`; non-zero means the check is incomplete); pairs_checked; pairs_reused (of those, measured by an earlier call: neither body changed or moved since); pairs_pruned (ruled out by their boxes); pairs_tested (the pairs measured or taken from an earlier call, as pairs_checked); truncated (true when more than 200000 pairs have boxes that meet, each box grown by half the clearance: the pairs past 200000 are not measured); ms and elapsed_ms (how long it took); note?: string (when the call makes no pair, so nothing was checked: one body in `bodies` and no `against`, or fewer than two solid bodies, or `bodies`, `against`, `pairs`, `skip_within` or `envelopes` leave none). Distances are measured on the exact faces and edges, the meshes only rule pairs out
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "inspect.clearance",
  "label": "Clearance",
  "panel": "",
  "params": "bodies?: [names] (default: every solid body, in world placement, but those in `against`; mesh bodies are not measured); against?: [names] (only pairs with one body in `bodies` and the other here); ignore_thread_engagement?: bool (default false: a threaded part of the library seated in a tapped hole of its own thread, same size and pitch on the same axis, is listed in thread_engagements: [{a: the screw, b: the tapped body, designation, engagement_length_mm}] and also stays in overlaps and near; true: it is left out of overlaps and near; a screw on the axis of a tapped hole of its size and pitch but of the other hand, such as one in a hole of a mirrored body (a body mirror makes a right-hand thread left-hand), stays in overlaps and near either way and is listed in thread_hand_mismatches: [{a: the screw, b: the tapped body, designation, screw_hand, hole_hand, overlap_length_mm}]); min_volume?: mm³ (default 0.01: smaller overlaps count as contact); clearance?: mm (default 0: report pairs closer than this); nearest?: n (each body of `bodies` gets its n nearest others); pairs?: [[body_a, body_b], …] (exactly these pairs, no `bodies` × `against` product: not with `bodies` or `against`; a body paired with itself is refused, a pair listed twice or in both orders is checked once); skip_within?: \"occurrence\" (pairs of bodies of one occurrence) | \"component\" (pairs of bodies inside one placed component, its subcomponents included) | null; envelopes?: bool (default false: component envelopes, solid.bounding_solid with `component`, are left out unless named; true: each is checked instead of the bodies inside it, and a body named inside one means it; an envelope is never paired with a body inside it); tolerance?: mm (default 1e-6: a gap below it is contact, 0); review?: bool (default false; true compares with the last saved check, assembly.clash_review.save_check, whose settings count where this call gives none: each pair of overlaps, near and intended then has review: {state: new | changed | open | to_fix | accepted, decision?: accepted | to_fix | open and reason? (what assembly.clash_review.set or assembly.intended_contact.add saved), change?: moved | value, was?: {volume_mm3?, center?, distance_mm?}, moved_mm?}, and the reply has review: {compared_with? (the saved check), counts {new, changed, open, to_fix, accepted, fixed, not_checked}, fixed: [{a, b, was, decision?, reason?, gone?: [names of the bodies the design no longer has]}], not_checked: [{a, b, why, was?, decision?, reason?}]}; changed: the volume or gap differs by more than 1 % and more than min_volume or tolerance, or the overlap moved by more than 0.1 mm as seen from one of the bodies, or the bodies against each other (not when both moved together, or one only turned about its own centre); a finding is fixed only when the pair was measured clear or a body is gone) → overlaps: [{a, b, volume_mm3, area_mm2, bbox, center}] and near (below) leave out the pairs declared intended, for the session (inspect.interference exclude_pairs with a reason) or saved in the design (assembly.intended_contact.add): those are intended?: [{a, b, reason, volume_mm3? | distance_mm?, saved?: {a, b: {body? | occurrence? | gone_body?}} (the saved contact's sides: pass each one's value, a body's name or an occurrence's id, to assembly.intended_contact.remove; absent for a pair declared for this session only), session?: true (declared for this session, whose reason is shown; removing the saved contact leaves it intended until the session ends)}]; near: [{a, b, distance_mm, from, to, overlap_mm3?: a contact's shared volume below min_volume, exact?: false when measured on the meshes, or where the search for the nearest points ended while the gap was still closing}], nearest by body (the same for pairs that overlap: 0); nearest: {body: [{body, distance_mm}]} (omits pairs in unchecked); unchecked: [{a, b, reason, distance_mm?, exact?}] (pairs whose overlap could not be worked out, with non-boolean minimum distance when computable and exact: false as in near; each mesh body, STL/3MF/OBJ import, is not measured and is listed as {a: name, b: null, reason: \"mesh body: not checked\"}, also when named in `bodies` or `against`; each pair with an open body (surface body or open shell) that touches or lies inside the other is listed with reason \"open body: not checked ...\" (and distance_mm when computable); the result's `bodies` counts the solid bodies only); unchecked_count (length of `unchecked`; non-zero means the check is incomplete); pairs_checked; pairs_reused (of those, measured by an earlier call: neither body changed or moved since); pairs_pruned (ruled out by their boxes); pairs_tested (the pairs measured or taken from an earlier call, as pairs_checked); truncated (true when more than 200000 pairs have boxes that meet, each box grown by half the clearance: the pairs past 200000 are not measured); ms and elapsed_ms (how long it took); note?: string (when the call makes no pair, so nothing was checked: one body in `bodies` and no `against`, or fewer than two solid bodies, or `bodies`, `against`, `pairs`, `skip_within` or `envelopes` leave none). Distances are measured on the exact faces and edges, the meshes only rule pairs out",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | metadata changed | input: modified, output: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | output: modified |
| 0.54.1 | metadata changed | input: modified, output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | output: modified |
| 0.50.0 | metadata changed | output: modified |
| 0.49.0 | metadata changed | output: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
