# Output Schema

Emit one machine-readable JSON object after the human-readable analysis.

```json
{
  "source": {
    "path": "string",
    "type": "audio|video",
    "duration_sec": 0,
    "transcript_quality": "high|medium|low"
  },
  "analysis_scope": {
    "task_goal": "string",
    "focus_priorities": ["string"],
    "target_platform": "string",
    "target_outcome": "string",
    "assumptions": ["string"]
  },
  "executive_summary": {
    "core_thesis": "string",
    "why_it_works": ["string"],
    "main_weaknesses": ["string"]
  },
  "segments": [
    {
      "id": "seg_01",
      "start_time": 0.0,
      "end_time": 4.2,
      "structure_type": "Hook",
      "transcript_excerpt": "string",
      "why_it_exists": "string",
      "evidence": ["timestamped proof or excerpt"],
      "effectiveness_score": 1,
      "is_priority_segment": true,
      "inference_notes": ["string"]
    }
  ],
  "focus_findings": [
    {
      "priority": "string",
      "finding": "string",
      "evidence": ["string"],
      "confidence": "high|medium|low"
    }
  ],
  "key_points": [
    {
      "point": "string",
      "timestamps": ["00:03-00:07"],
      "why_it_matters": "string"
    }
  ],
  "reusable_tactics": [
    {
      "tactic": "string",
      "source_segment_ids": ["seg_01"],
      "how_to_reuse": "string"
    }
  ],
  "human_override_candidates": [
    {
      "type": "segment_boundary|structure_label|hook_choice|priority_judgment|cta_judgment",
      "target_id": "seg_01",
      "reason": "string"
    }
  ],
  "optional_visual_notes": [
    {
      "timestamp": 0.0,
      "image_path": "string",
      "note": "string"
    }
  ]
}
```

## Rules

### `analysis_scope`

Always write the active scope first so the output reflects the user's requested lens. If the user asked for one dimension only, keep `focus_priorities` short.

### `segments`

- `effectiveness_score` is 1-5, not a probability
- `evidence` should be concrete, usually a quote fragment plus time
- `inference_notes` should capture what is inferred rather than directly spoken

### `focus_findings`

This is where the user's real question gets answered. Do not let this collapse into a generic summary.

Bad:

- "内容有吸引力"

Good:

- "The speaker withholds the mechanism until after the listener is made to feel a concrete loss at 00:04-00:11, which increases retention through delayed resolution."

### `human_override_candidates`

Always provide at least one candidate when confidence is not high across the whole piece. This keeps the workflow editable rather than pretending to be final.

