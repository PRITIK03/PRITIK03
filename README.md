![Pritik Kumar Mohanty — AI Engineer | LLM & RAG Systems | Backend Architect. Every answer owes you a source.](assets/hero.svg)

<p align="center">
  <a href="https://www.linkedin.com/in/pritikkumar">LinkedIn</a> ·
  <a href="mailto:pritikkumar03@gmail.com">Email</a> ·
  <a href="https://www.youtube.com/@hector9941">YouTube</a> &nbsp;
  <img src="assets/discord.svg" alt="Discord username hector._2" width="138" align="middle">
</p>

Where did the model get that answer? I built [Veritas](https://github.com/PRITIK03/veritas-agent) to check each reply against the passages it retrieved, list the sources and flag anything it can’t verify.

I build Python services for computer vision and agentic RAG. As an **AI/ML intern at TC Consulting Services**, I help plan AWS deployments and design review workflows for internal AI tools.

![2024 · Computer vision → 2025 · Backend and APIs → 2026 · Agentic AI and AWS](assets/journey.svg)

<details>
<summary><strong>Experience &amp; education</strong></summary>

- **TC Consulting Services** · AI/ML intern, October 2026–present. I’m designing a submission and review workflow for an internal catalog of AI skills and plugins.
- **Sciqus Infotech** · AI engineering trainee, February–August 2026. I built a [churn detection system](https://github.com/PRITIK03/Unsupervised-real-time-customer-churn-detection-using-Online-Isolation-Forest-with-continuous-incre) with scheduled model updates, configurable thresholds and a monitoring dashboard.
- **Zetheta Algorithms** · Quantitative research intern, January–February 2026. I simulated extreme market conditions and studied when correlations between assets break down.
- **Bluestock** · Software development intern, starting July 2025. I built REST APIs in Python and Flask.
- **Unified Mentor** · Data science intern, January–March 2025. I built price prediction and recommendation models.

**B.Tech in Artificial Intelligence and Data Science** · N. K. Orchid College of Engineering and Technology, Solapur, 2026.

</details>

<details>
<summary><strong>Churn detection</strong> · Two customers, 20 events each. Who’s going quiet?</summary>

One account usually logs 20 events a week. The other logs 60. Here’s what the same weekly count looks like against each customer’s history.

![Illustrative data. Customer A stays near 20 events per week. Customer B drops from 60 to 20.](assets/baselines.svg)

At Sciqus, I replaced a single baseline for all customers with two exponentially weighted moving averages per account. The short one picks up a sudden drop. The long one tells me what’s normal for that customer.

*The chart uses fictional data.*

</details>

## Research & competitions

- **[HyperRouteX](https://doi.org/10.1109/CIPHER70417.2026.11523859)** · I co-authored a paper on AI traffic control for CIPHER 2026, held at NIT Jalandhar.
- **[Remedy AI](https://doi.org/10.1109/ICONAT66879.2025.11362542)** · Our paper on symptom analysis and nutrition guidance appeared in the IEEE ICONAT 2025 proceedings.

I built a [solar panel dust detector](https://github.com/PRITIK03/Hybrid-VGG16-SVM-Framework-for-Automated-Dust-Detection-on-Solar-Panels-Advancing-Energy-Efficiency) using VGG16 features, an SVM and **1,000+ real-world images**. Our utility patent application for monitoring dust and sending cleaning alerts was published in April 2025.

<details>
<summary><strong>Competition results &amp; hackathons</strong></summary>

- **First place** at Karmayogi Institute of Technology and **second place** at PCCOER for solar panel dust detection. I helped with research and connected the model to the web interface.
- **Top-two finalist** at SVERI, Pandharpur.
- **CodeRush 1.0** · With team InsightMiners, I built a [pollution map](https://github.com/PRITIK03/InsightMiners_Coderush-1.0) to track PM₂.₅ and NO₂. My [satellite GIS work](https://github.com/PRITIK03/Integrated-Satellite-GIS-Pollution-Detection-and-Alert-System) also explores how pollution risk changes over time.

</details>

## How I build AI systems

![Documents flow through embedding, FAISS and an LLM. Images flow through VGG16 and an SVM. FastAPI or Flask serves inference, with latency and error monitoring on AWS.](assets/architecture.svg)

<details>
<summary><strong>Inside Veritas</strong> · From question to verdict</summary>

1. The [router](https://github.com/PRITIK03/veritas-agent/blob/main/app/graph/router.py) picks the local FAISS index or web search.
2. The [verifier](https://github.com/PRITIK03/veritas-agent/blob/main/app/graph/grounding.py) checks the draft against the passages it found. Empty results, timeouts and ambiguous verdicts all fail the check.
3. If the check fails, the [LangGraph pipeline](https://github.com/PRITIK03/veritas-agent/blob/main/app/graph/pipeline.py) retries retrieval once. If the second check fails too, the answer stays **unverified**.

</details>

<details>
<summary><strong>Tools I use</strong> · ML, APIs, cloud and frontend</summary>

| Area | Tools |
| --- | --- |
| **AI/ML & LLMs** | LangChain, LangGraph, FAISS, scikit-learn, TensorFlow, SHAP |
| **Backend & APIs** | Python, FastAPI, Flask, Pydantic, Docker, pytest |
| **Cloud & Data** | AWS, Terraform, PostgreSQL, pgvector, Redis, MySQL |
| **Frontend** | TypeScript, React, Next.js, Tailwind CSS, Streamlit |

For document processing, I use Python and Streamlit to [compare files and highlight changes](https://github.com/PRITIK03/doc-analyzer-pro). For cloud planning, [InfraMind](https://github.com/PRITIK03/Infra-Mind) uses live AWS pricing to size compute, database and cache resources. It exports Terraform configuration for review.

</details>

## GitHub activity

![GitHub stats, contribution streaks, top languages and a 3D contribution calendar](assets/activity.svg)

<details>
<summary>How the numbers are calculated</summary>

Streaks cover the dates shown. A day counts when GitHub records a contribution. The current streak includes yesterday if today is still empty. Repository statistics exclude forks and private repositories. Language shares use byte counts.

</details>

![Profile views](https://komarev.com/ghpvc/?username=PRITIK03&color=0e75b6)
