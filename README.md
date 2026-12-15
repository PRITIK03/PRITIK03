[![Pritik Kumar Mohanty — AI Engineer | LLM & RAG Systems | Backend Architect](assets/hero.svg)](https://github.com/PRITIK03/Integrated-Satellite-GIS-Pollution-Detection-and-Alert-System)

<p align="center">
  <a href="https://www.linkedin.com/in/pritikkumar">LinkedIn</a> ·
  <a href="mailto:pritikkumar03@gmail.com">Email</a> ·
  <a href="https://www.youtube.com/@hector9941">YouTube</a> &nbsp;
  <img src="assets/discord.svg" alt="Discord username hector._2" width="138" align="middle">
</p>

I’m an **AI/ML engineering intern at TC Consulting Services**. I build Python APIs for computer vision and agentic RAG. In [Veritas](https://github.com/PRITIK03/veritas-agent), you can trace an answer back to its sources, see how the verifier judged it and check the estimated cost.

![2024 · Computer vision → 2025 · Backend and APIs → 2026 · Agentic AI and AWS](assets/journey.svg)

<details>
<summary><strong>Internships and early work</strong></summary>

- **TC Consulting Services** · AI/ML engineering intern since October 2026.
- **Sciqus Infotech / SciqusAMS** · Software engineering trainee, February–August 2026. I worked on ML deployment and monitoring, including [real-time churn detection](https://github.com/PRITIK03/Unsupervised-real-time-customer-churn-detection-using-Online-Isolation-Forest-with-continuous-incre).
- **Zetheta Algorithms** · Quantitative research intern, January–February 2026. I simulated extreme market conditions and studied when correlations between assets break down.
- **Bluestock** · Software development intern starting July 2025.
- **Unified Mentor** · Data science intern, January–March 2025.

I earned my B.Tech at N. K. Orchid College of Engineering and Technology, Solapur, in 2026.

</details>

## Research & competitions

I worked on the research behind our [solar panel dust detector](https://github.com/PRITIK03/Hybrid-VGG16-SVM-Framework-for-Automated-Dust-Detection-on-Solar-Panels-Advancing-Energy-Efficiency) and connected the model to its web interface. In 2025 the project placed **second at PCCOER** and went on to win **first at Karmayogi Institute of Technology**.

- **Utility patent** · A system that monitors dust on solar panels and sends cleaning alerts.
- **IEEE papers** · [Remedy AI, ICONAT 2025](https://doi.org/10.1109/ICONAT66879.2025.11362542) and [HyperRouteX, CIPHER 2026](https://doi.org/10.1109/CIPHER70417.2026.11523859).
- **CodeRush 1.0** · With team InsightMiners, I built a [pollution map](https://github.com/PRITIK03/InsightMiners_Coderush-1.0) to track PM₂.₅ and NO₂.

## How I build AI systems

![Documents flow through embedding, FAISS and an LLM. Images flow through VGG16 and an SVM. FastAPI or Flask serves inference, with latency and error monitoring on AWS.](assets/architecture.svg)

<details>
<summary><strong>Inside Veritas</strong> · From question to verdict</summary>

1. The [router](https://github.com/PRITIK03/veritas-agent/blob/main/app/graph/router.py) picks the local FAISS index or web search.
2. The [verifier](https://github.com/PRITIK03/veritas-agent/blob/main/app/graph/grounding.py) checks the draft against the passages it found. Empty results, timeouts and ambiguous verdicts all fail the check.
3. The [LangGraph pipeline](https://github.com/PRITIK03/veritas-agent/blob/main/app/graph/pipeline.py) allows one more retrieval attempt before returning the answer and its verdict.

</details>

<details>
<summary><strong>Tools I use</strong> · ML, APIs, cloud and frontend</summary>

| Area | Tools |
| --- | --- |
| **AI/ML & LLMs** | LangChain, LangGraph, FAISS, Gemini, TensorFlow, scikit-learn, OpenCV |
| **Backend & APIs** | Python, FastAPI, Flask, SQLAlchemy, REST, Docker |
| **Cloud & Data** | AWS, Terraform, PostgreSQL, pgvector, MySQL |
| **Frontend** | TypeScript, React, Next.js, Tailwind CSS, Streamlit |

For document processing, I use Python and Streamlit to [compare files and highlight changes](https://github.com/PRITIK03/doc-analyzer-pro). For cloud planning, [InfraMind](https://github.com/PRITIK03/Infra-Mind) sizes AWS resources and exports Terraform configuration.

</details>

## GitHub activity

![GitHub stats, contribution streaks, top languages and a 3D contribution calendar](assets/activity.svg)

<details>
<summary>How the numbers are calculated</summary>

Streaks cover the dates shown. A day counts when GitHub records a contribution. The current streak includes yesterday if today is still empty. Repository statistics exclude forks and private repositories. Language shares use byte counts.

</details>

![Profile views](https://komarev.com/ghpvc/?username=PRITIK03&color=0e75b6)
