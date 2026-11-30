# AI writing patterns in English

Based on Wikipedia's *Signs of AI writing* (WikiProject AI Cleanup), published analyses of LLM vocabulary drift, and common detector features. No single word proves anything; density and combination do.

Weight: ★★★ strong tell · ★★ tell in quantity · ★ normal for humans, suspicious when stacked.

## 1. Vocabulary ★★★
The "LLM register". Words whose frequency in academic and web writing jumped after 2023:

- **Verbs:** delve, underscore, highlight, showcase, foster, leverage, harness, bolster, elevate, unlock, empower, streamline, navigate, embark, boast, garner, resonate, align with, encompass.
- **Adjectives:** pivotal, crucial, vital, paramount, intricate, multifaceted, nuanced, comprehensive, meticulous, commendable, invaluable, seamless, robust, holistic, transformative, groundbreaking, cutting-edge, unparalleled, vibrant, bustling, nestled, breathtaking, captivating, ever-evolving.
- **Nouns:** tapestry, testament, realm, landscape, journey, beacon, cornerstone, synergy, interplay, plethora, myriad, game-changer.

Fix: use the plain word (use, show, help, important, detailed, complex) or, better, replace the evaluation with a fact.

## 2. Significance inflation ★★★
"X plays a pivotal role in...", "stands as a testament to...", "serves as a reminder that...", "marks a significant milestone", "paving the way for", "leaving a lasting legacy". The model ties every detail to a bigger theme. Say what the thing does and stop.

## 3. Signposting and filler ★★★
"It's important to note that", "It's worth mentioning", "Notably,", "Importantly,", "That being said,", "With that in mind,", "At the end of the day,", "In essence,". Delete the signpost; keep the content.

Sentence-initial "Moreover/Furthermore/Additionally/Consequently/Ultimately/Overall": keep under ~1 per 300 words.

## 4. Syntactic templates ★★★
1. **Negative parallelism:** "It's not just X, it's Y", "Not only X but also Y", "This isn't about X; it's about Y".
2. **Rule of three:** "fast, reliable, and secure". Break into two, four, or one developed item.
3. **Trailing participle commentary:** "..., highlighting the importance of...", "..., underscoring its commitment to...", "..., ensuring that...".
4. **Template transitions:** "Here's the thing:", "Let's dive in", "The key lies in", "This is where X comes in".
5. **Colon reveals:** "The result? A 30% increase." Once is fine; as a habit it's a tell.
6. **False balance:** every claim followed by "however, challenges remain".

## 5. Structure ★★★
- Intro that restates the prompt, three symmetric body sections, a "Challenges" paragraph, a conclusion starting "In conclusion," that restates everything and ends with "the future looks bright".
- Every paragraph: topic sentence → two support sentences → interpretive wrap-up.
- Sentence lengths clustered at 15-25 words; paragraphs of near-identical size.

## 6. Vague attribution ★★★
"Experts say", "Studies show", "Critics argue", "Observers note", "Research suggests" with no source. Cite the real one or cut/hedge. Never invent citations.

## 7. Formatting ★★
- Em dashes (—) everywhere, especially where a comma or parentheses would do. One or two per piece at most.
- Title Case Headings On Everything; headings in a short essay.
- Bullets with **Bold Label:** explanation.
- Bold for emphasis mid-paragraph; emojis in professional text.
- Curly quotes mixed with straight quotes (sign of pasting).

## 8. Chat residue ★★★
"Certainly!", "Great question!", "I hope this helps", "Feel free to reach out", "Let me know if you'd like...", "As an AI language model", "As of my last update", unfilled "[Your Name]".

## 9. Hedging stacks ★
"It could be argued that, to some extent, this may potentially...". Hedge once, where you actually doubt, and say why.

## 10. Over-correction to avoid
Forced slang, fragments everywhere, "And"/"But" starting half the sentences, thesaurus swaps (the signature of paraphrasers; Turnitin has a dedicated "AI-paraphrased" category and a bypasser detector for English), deliberate typos, invented personal anecdotes.

## 11. Corrective framing and reveals (2025-2026 models) ★★★
"Contrary to popular belief...", "What no one tells you is...", "The real problem isn't X", "The question is no longer whether...", "The result? ...", "Here's where it gets interesting", "And that changes everything", "Let's be honest", "The short answer:". State the point directly.

## 12. Model-specific tells (2026, indicative)
- About two thirds of tells are specific to one model family (Graphite study, as reported by Inc.). Ask which model produced the text.
- Em dashes are no longer a general tell: Gemini almost dropped them; Claude still overuses them (The Economist analysis, via Fast Company).
- The stronger cross-model signal is **uniformity**: long sentences of similar length, blocky paragraphs, light or regular punctuation.
- Reported words: "dependable" (Claude), "another dimension" and corrective framing (OpenAI), "quiet/quietly" across models (anecdotal).