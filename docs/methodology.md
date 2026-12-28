# ANTARA Research & Engineering Methodology

## 1. Affective Modeling Formulation

Emotion detection in written language is formulated as a multi-class probabilistic classification task. Given an input natural language sequence $X = (w_1, w_2, \dots, w_n)$, the objective is to estimate the posterior distribution over the discrete affective taxonomy $\mathcal{E}$:

$$P(E = e_k \mid X) = \frac{\exp(z_k)}{\sum_{j=1}^{|\mathcal{E}|} \exp(z_j)}, \quad e_k \in \mathcal{E}, \quad |\mathcal{E}| = 12$$

Where the logit vector $\mathbf{z} = \mathbf{W} \cdot \mathbf{\Phi}(X) + \mathbf{b}$ is parameterized by feature representation $\mathbf{\Phi}(X)$.

## 2. Feature Engineering & Representation

Rather than relying on uninterpretable opaque embeddings or slow external API endpoints, ANTARA uses an affective n-gram space $\mathbf{\Phi}(X) \in \mathbb{R}^{d}$ ($d = 10,000$):
- **Sublinear Term Frequency:** $\text{TF}_{\text{sub}}(t, d) = 1 + \log(\text{TF}(t, d))$ for $\text{TF} > 0$, damping the influence of repetitive words.
- **N-Gram Span:** Unigrams, bigrams, and trigrams capture local syntactic negations (e.g., `not happy`, `never felt better`).
- **Affective Punctuation Tokens:** Clusters of emotional punctuation are translated to discrete tokens (`[EMPH_EXCL]`, `[EMPH_QMARK]`) preserving affective prosody.

## 3. Emotional Intensity Quantification Formulation

In psychology and affective science (Russell's Circumplex Model & Plutchik's Wheel), intensity is distinct from categorical prediction confidence. High model confidence does not guarantee high psychological intensity. ANTARA formulates continuous intensity $I(X) \in [0.05, 0.99]$ as:

$$I(X) = \text{clip}\left(0.50 \cdot \min(1.0, 2.2 \cdot P(E_{\text{dom}})) + 0.25 \cdot \Delta_{\text{margin}} + 0.08 + \Lambda(X), \; 0.05, \; 0.99\right)$$

Where:
- $P(E_{\text{dom}})$ is the posterior probability of the top predicted class.
- $\Delta_{\text{margin}} = P(E_{\text{dom}}) - P(E_{\text{sec}})$ is the affective separation from the runner-up emotion.
- $\Lambda(X) = 0.08 \cdot N_{\text{amplifiers}} + 0.04 \cdot \min(N_{!}, 3) - 0.08 \cdot N_{\text{diminishers}}$ is the lexical modifier adjustment.

## 4. Stratified Validation Strategy

To prevent data leakage and guarantee empirical reproducibility:
- An 80/20 train/test split is enforced using `StratifiedShuffleSplit`.
- Random seed is strictly fixed to `42`.
- Class proportions are rigorously maintained across training and test partitions.
- Evaluation metrics (Accuracy, Macro F1, Weighted F1, Confusion Matrix) are computed solely on held-out test instances.
