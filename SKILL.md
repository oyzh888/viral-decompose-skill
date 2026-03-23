---
name: audio-viral-decompose
description: Audio-first skill for decomposing a video or audio file into evidence-backed key points, timed structure segments, hook logic, and user-specified analysis priorities. Use when the user wants more than a generic summary, especially for short-form content analysis, script reverse engineering, viral structure diagnosis, or manually steerable content decomposition.
---

# Audio Viral Decompose

Use this skill when the user gives you a video or audio file and wants a structured teardown, not a vague recap. The first version is audio-first: prioritize speech, pacing, turns, argument flow, and hook mechanics. Visual analysis is optional and should be attached only through manual screenshots or user-provided frames.

## When To Use

Use this skill if the user asks for any of the following:

- "拆这个视频/音频，告诉我重点"
- "不要泛泛总结，要按我关心的维度拆"
- "分析它为什么能留人/转化/起号"
- "帮我拆脚本结构、钩子、转折、CTA"
- "给我一个可人工接管的中间结果"

Do not use this skill for casual media summaries. This skill is for methodical decomposition with traceable evidence.

## Operating Principle

The output must be a human-steerable pipeline, not a black-box conclusion.

Always preserve these properties:

1. Evidence first. Every important conclusion must point back to a transcript span or timestamp.
2. Fixed structure before freeform commentary. Segment the material first, then interpret it.
3. User focus outranks defaults. If the user says "只看销售转化" or "重点看逻辑节奏", optimize around that and compress everything else.
4. No generic filler. Avoid empty takeaways like "内容很吸引人" unless you explain exactly which line, device, or transition caused the effect.
5. Human override ready. Return intermediate artifacts that a human can edit: transcript chunks, structure labels, key claims, disputed items, open questions.

## Inputs To Gather

Collect these before analysis. If one is missing, infer carefully and label the assumption.

- `source_path`: local path to audio or video
- `task_goal`: what the user wants from the teardown
- `focus_priorities`: required analysis axes, ordered by importance
- `target_platform`: Douyin, Xiaohongshu, YouTube, podcast, ad creative, or unknown
- `target_outcome`: retention, conversion, trust, emotion, education, or mixed
- `strictness`: how opinionated the structure labeling should be

If the user only says "拆重点", default to:

- `focus_priorities`: `["hook", "key points", "turning points", "cta", "replicable tactics"]`
- `target_outcome`: `mixed`
- `strictness`: `strict`

## Workflow

### 1. Prepare the media

Run the helper script first to extract an analysis-ready audio file and metadata:

```bash
python3 scripts/prepare_media.py /abs/path/to/input.mp4 --output-dir /tmp/audio-viral-decompose
```

If the user explicitly wants screenshots or visual anchors, add either:

```bash
python3 scripts/prepare_media.py /abs/path/to/input.mp4 --output-dir /tmp/audio-viral-decompose --screenshots "3.2,7.8,15.0"
```

or:

```bash
python3 scripts/prepare_media.py /abs/path/to/input.mp4 --output-dir /tmp/audio-viral-decompose --screenshot-count 6
```

Use the generated `media_manifest.json` as the canonical source of file paths and timing metadata.

### 2. Transcribe first, then analyze

Do not start with thematic interpretation. First obtain a timestamped transcript.

Preferred order:

1. If a reliable transcript already exists, use it.
2. Otherwise transcribe the extracted WAV/audio with the best available speech-capable model.
3. Normalize the transcript into short timestamped units that can be cited later.

Minimum transcript quality bar:

- timestamps present
- speaker changes noted if obvious
- major filler words can be cleaned, but meaning and rhetorical rhythm must stay intact

### 3. Build the segment map

Convert transcript units into structural segments. Use the taxonomy in `references/structure-taxonomy.md`.

A valid segment must have:

- `start_time`
- `end_time`
- `transcript_excerpt`
- `structure_type`
- `why_it_exists`
- `evidence`

Do not create segments purely by sentence boundaries. Split on rhetorical function:

- hook entry
- problem framing
- contrast
- trust signal
- payoff
- action ask
- emotional turn
- expert logic

### 4. Analyze only the requested priorities

Before writing commentary, restate the active analysis priorities and constrain the analysis to them.

Examples:

- If user priority is sales conversion: emphasize objections, trust construction, promise design, CTA pressure, risk reversal.
- If user priority is retention: emphasize first 3 seconds, open loops, pacing resets, interruptions, curiosity gaps.
- If user priority is logic rhythm: emphasize thesis order, causal jumps, proof density, reframes, compression ratio.

Everything not in scope should be brief.

### 5. Produce intermediate artifacts, not just conclusions

Return all of the following:

- a concise executive summary
- a timestamped segment table
- the top evidence-backed key points
- "viral or effective" candidates with reasons
- uncertain or weakly-supported judgments
- reusable tactics the user can port into another script
- optional screenshot notes if frames were provided

The exact JSON contract is in `references/output-schema.md`.

### 6. Expose intervention points

After the first pass, explicitly list what a human can override:

- segment boundaries
- structure labels
- which line counts as the hook
- which claims are actually core points
- which part is the real conversion trigger
- which dimensions should be re-analyzed

If asked to iterate, preserve the previous structure and only re-run the requested part.

## Output Rules

Always keep the response grounded and non-generic.

- Every major claim needs either timestamps or a short cited excerpt.
- Mark inference vs direct evidence explicitly.
- If transcript quality is weak, say so and lower confidence.
- If the content lacks a clear hook or CTA, say that directly instead of hallucinating one.
- If the user gives a custom framework, map your output to that framework rather than forcing your own labels.

## Recommended Response Shape

Use this order unless the user asks for a different format:

1. `Analysis scope`
2. `Executive summary`
3. `Segment breakdown`
4. `Key points for the user's requested focus`
5. `Reusable tactics`
6. `Human override suggestions`
7. `Structured JSON`

Prefer concise prose plus a machine-readable JSON block.

## References

- Read `references/structure-taxonomy.md` before assigning structure labels.
- Read `references/output-schema.md` before emitting the final JSON.

