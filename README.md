# viral-decompose-skill

> An OpenClaw skill for decomposing viral short-form videos into reusable content formulas — then regenerating platform-native posts from the extracted structure.

**Chain:** Video/Audio → Transcript → Segment Map → Viral Formula → Xiaohongshu / Douyin Post

---

## What It Does

Most "AI content tools" summarize. This skill **reverse-engineers**.

Give it a viral video. It returns:

- A timestamped segment map with structural labels (Hook, Pain Point, CTA, etc.)
- Evidence-backed analysis of *why* each section works
- Reusable tactics you can port to your own scripts
- A ready-to-publish Xiaohongshu / Douyin post in the same format

No generic takeaways. Every finding is tied to a specific moment in the video.

---

## Quick Start

### 1. Install (OpenClaw)

```bash
clawhub install viral-decompose
```

Or clone manually into your skills directory:

```bash
git clone https://github.com/oyzh888/viral-decompose-skill ~/.openclaw/skills/viral-decompose
```

### 2. Use in chat

```
# Decompose a video
拆解这个视频 → [attach file or paste local path]

# Decompose + generate a post
拆解这个视频，然后帮我生成一篇小红书
```

### 3. Run scripts directly

```bash
# Prepare media (extract audio, generate manifest)
python3 scripts/prepare_media.py /path/to/video.mp4 --output-dir /tmp/decompose-out

# With screenshots at specific timestamps
python3 scripts/prepare_media.py /path/to/video.mp4 \
  --output-dir /tmp/decompose-out \
  --screenshots "3.0,10.5,25.0"
```

---

## Skill Structure

```
viral-decompose-skill/
├── SKILL.md                    # OpenClaw skill definition
├── README.md                   # This file
├── references/
│   ├── structure-taxonomy.md   # Segment label definitions (Hook, CTA, etc.)
│   ├── output-schema.md        # JSON contract for analysis output
│   └── rewrite-guide.md        # Platform-native post generation rules
├── scripts/
│   └── prepare_media.py        # Audio extraction + screenshot helper
└── agents/
    └── openai.yaml             # Agent config
```

---

## Three-Stage Pipeline

### Stage 1: Decompose

Transcribe → segment by rhetorical function → label with taxonomy → score effectiveness.

Output: structured JSON with timestamped segments, evidence, and confidence markers.

### Stage 2: Extract Formula

Identify the reusable pattern: hook type, proof mechanism, emotional arc, CTA design.

Output: a platform-agnostic "formula" that works for any product or topic.

### Stage 3: Rewrite (New)

Apply the formula to a new topic. Generate a Xiaohongshu or Douyin post that:

- Matches the hook type and emotional arc of the original
- Uses platform-native language and hashtag conventions
- Includes a first-comment template for engagement seeding

See `references/rewrite-guide.md` for full rules.

---

## Output Example

```json
{
  "executive_summary": {
    "core_thesis": "Product credibility built through visual proof before verbal claim",
    "why_it_works": [
      "Hook uses regret framing in first 3 seconds — hard to scroll past",
      "Color contrast between outfit and product is pre-planned, not accidental",
      "No explicit push to buy — viewer requests trigger organic comment section"
    ]
  },
  "reusable_tactics": [
    {
      "tactic": "Delayed mechanism reveal",
      "how_to_reuse": "State a high-stakes result in second 1-3, withhold the how until after the pain point lands"
    },
    {
      "tactic": "Wardrobe-product color match",
      "how_to_reuse": "Coordinate clothing to product palette — trust through visual coherence, not verbal claim"
    }
  ]
}
```

---

## Segment Taxonomy

| Label | Purpose |
|---|---|
| `Hook` | Stop the scroll — curiosity, fear, status challenge |
| `Pain_Point` | Make the listener feel the cost of current state |
| `Benefit_Promise` | State the upside |
| `Effect_Comparison` | Before/after, old way vs new way |
| `Trust_Building` | Credentials, numbers, social proof |
| `Scenario_Simulation` | Put listener inside the use case |
| `Solution` | The actual fix, framework, or product |
| `Emotional_Twist` | Tonal reset, confession, reversal |
| `Expert_Attribution` | Explain the mechanism |
| `CTA` | Convert attention into action |

Full definitions in `references/structure-taxonomy.md`.

---

## Platforms Supported

| Platform | Decompose | Generate Post |
|---|---|---|
| Douyin | ✅ | ✅ |
| Xiaohongshu | ✅ | ✅ |
| YouTube | ✅ | 🚧 |
| Podcast | ✅ | — |

---

## Requirements

- Python 3.10+
- `ffmpeg` (for audio extraction)
- OpenClaw with a speech-capable model configured
- Optional: `Pillow` for screenshot extraction

```bash
pip install pillow
brew install ffmpeg  # or apt install ffmpeg
```

---

## Philosophy

> "Summarize less. Reverse-engineer more."

This skill is designed for people who want to understand *why* something worked, not just *what* it said. Every conclusion is traceable to a specific moment. Every tactic is portable.

---

## Contributing

PRs welcome. If you add a new platform rewrite module or segment taxonomy extension, please include at least one example output.

---

## License

MIT

---

Built with [OpenClaw](https://openclaw.ai) · [clawhub.com](https://clawhub.com)
