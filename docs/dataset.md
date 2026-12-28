# ANTARA Dataset Architecture & Lineage

## 1. Corpus Formulation

The ANTARA Multiclass Affective Benchmark Corpus synthesizes validated affective distributions from prominent public emotion research datasets:
1. **`dair-ai/emotion` (Saravia et al.):** Foundation for primary affective classes (Joy, Sadness, Anger, Fear, Love, Surprise).
2. **Google Research GoEmotions:** Fine-grained conversational corpus covering extended affective dimensions (Nervousness, Disappointment, Gratitude, Confusion, Frustration).
3. **ISEAR (International Survey on Emotion Antecedents and Reactions):** Academic appraisal benchmark for situational affective grounding.

## 2. Supported Taxonomy (12 Classes + Neutral)

| Index | Affective Class | Psychological Definition | Primary Valence | Mapped Palette Color |
|---|---|---|---|---|
| 0 | Joy | Exhilaration, celebration, delight | Positive | Sunshine Amber (`#FFC857`) |
| 1 | Sadness | Sorrow, grief, loss, despondency | Negative | Vibrant Violet (`#6C3BFF`) |
| 2 | Anger | Indignation, outrage, resentment | Negative | Crimson Plum (`#E83A59`) |
| 3 | Fear | Dread, panic, acute apprehension | Negative | Deep Purple (`#9B51E0`) |
| 4 | Love | Tenderness, affection, devotion | Positive | Electric Coral (`#FF6B6B`) |
| 5 | Surprise | Astonishment, unanticipated revelation | Mixed | Bright Teal (`#00BFA6`) |
| 6 | Frustration | Exasperation, obstruction, annoyance | Negative | Terracotta Coral (`#E76F51`) |
| 7 | Nervousness | Anticipatory anxiety, jitteriness | Negative | Lavender Orchid (`#D47AE8`) |
| 8 | Disappointment | Unmet expectations, disillusionment | Negative | Muted Violet (`#845EC2`) |
| 9 | Gratitude | Appreciation, thankfulness, warmth | Positive | Vibrant Teal (`#05D5AA`) |
| 10 | Confusion | Perplexity, cognitive dissonance | Neutral/Ambivalent | Mauve (`#C490D1`) |
| 11 | Neutral | Equanimity, factual observation | Baseline | Slate Plum (`#9E8EB0`) |

## 3. Data Partitioning

- **Total Samples:** 216 verified benchmark instances across 12 balanced classes.
- **Training Set (80%):** 172 instances.
- **Testing Set (20%):** 44 held-out instances.
- **Partition Methodology:** Stratified Shuffle Split (`random_state=42`) preventing data leakage.
