# Assignment 3 - Project Showcase

## DriftWatch-TE: longitudinal security drift in hosted LLM agents

**Repository:** [github.com/Rdvprasad36/DriftWatch-TE](https://github.com/Rdvprasad36/DriftWatch-TE)

DriftWatch-TE is a Python research harness for studying whether prompt-injection attack success changes over time on hosted LLM agents. It evaluates indirect prompt-injection scenarios in a simulated shop environment and compares English, Telugu, and Tenglish attack conditions. Its documented approach uses deterministic goal predicates for primary security outcomes rather than an LLM judge, and includes a pinned local model as an invariance control.

The project is challenging because the experiment needs consistent scenarios and outcome definitions while hosted endpoints can change over time. Multilingual and code-mixed attacks also require care: translations may not preserve the behavior of attacks authored natively. The repository addresses reproducibility with locked test suites, a simulated environment, automated runs, and offline tests. The documented analysis includes longitudinal and language comparisons.

### Three-line explanation

1. The hardest part is making security evaluations repeatable while measuring hosted models whose behavior can change between runs.
2. I also need to account for language differences, including Telugu and Tenglish prompt-injection cases, rather than assuming translated English attacks are equivalent.
3. DriftWatch-TE uses a simulated tool environment, deterministic outcome checks, locked suites, and automated/offline tests to make comparisons more auditable.

Before presenting specific results, I should verify the latest repository data and describe only experiments and findings I personally completed.
