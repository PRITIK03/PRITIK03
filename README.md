![Pritik Kumar Mohanty — AI Engineer | LLM & RAG Systems | Backend Architect. Every answer owes you a source.](assets/hero.svg)

<p align="center">
  <a href="https://www.linkedin.com/in/pritikkumar">LinkedIn</a> ·
  <a href="mailto:pritikkumar03@gmail.com">Email</a> ·
  <a href="https://www.youtube.com/@hector9941">YouTube</a> &nbsp;
  <img src="assets/discord.svg" alt="Discord username hector._2" width="138" align="middle">
</p>

Where did the model get that answer? I built [Veritas](https://github.com/PRITIK03/veritas-agent) to check each reply against the passages it retrieved, list the sources and flag anything it can’t verify.

I build Python services for computer vision and agentic RAG. At **TC Consulting Services**, I help plan AWS deployments for internal AI tools.

## Experience & education

![2024 · Computer vision → 2025 · Backend and APIs → 2026 · Agentic AI and AWS](assets/career-timeline.svg)

- **TC Consulting Services** · *Oct 2026–present*<br>
  AI/ML intern · I’m designing how teams submit and review AI skills and plugins for an internal catalog.
- **Sciqus Infotech** · *Feb–Aug 2026*<br>
  AI engineering trainee · I built a [churn detector](https://github.com/PRITIK03/Unsupervised-real-time-customer-churn-detection-using-Online-Isolation-Forest-with-continuous-incre) with scheduled model updates, adjustable thresholds and a monitoring dashboard.
- **Zetheta Algorithms** · *Jan–Feb 2026*<br>
  Quantitative research intern · I simulated market shocks to see when correlations between assets break down.
- **Bluestock** · *Started Jul 2025*<br>
  Software development intern · I built REST APIs in Python and Flask.
- **Unified Mentor** · *Jan–Mar 2025*<br>
  Data science intern · I built price prediction and recommendation models.

**B.Tech in Artificial Intelligence and Data Science** · N. K. Orchid College of Engineering and Technology, Solapur, 2026.

## Churn detection

**Two customers logged 20 events this week. Who’s going quiet?** One usually logs 20. The other usually logs 60.

![Illustrative data. Customer A stays near 20 events per week. Customer B drops from 60 to 20.](assets/churn-detection.svg)

I’d check on **Customer B**. At Sciqus, I replaced a single baseline for everyone with two exponentially weighted moving averages per account. The short one catches sudden changes. The long one tracks what’s normal for that customer.

*The chart uses fictional data.*

## Research & competitions

![Three areas of my research. Traffic control, symptom analysis and solar panel dust detection.](assets/research.svg)

- **[HyperRouteX](https://doi.org/10.1109/CIPHER70417.2026.11523859)** · I co-authored a paper on AI traffic control for CIPHER 2026, held at NIT Jalandhar.
- **[Remedy AI](https://doi.org/10.1109/ICONAT66879.2025.11362542)** · Our paper on symptom analysis and nutrition guidance appeared in the IEEE ICONAT 2025 proceedings.
- **[Solar panel dust detection](https://github.com/PRITIK03/Hybrid-VGG16-SVM-Framework-for-Automated-Dust-Detection-on-Solar-Panels-Advancing-Energy-Efficiency)** · I used VGG16 features and an SVM on **1,000+ real-world images**. Our utility patent application for dust monitoring and cleaning alerts was published in April 2025.

### Competition results & hackathons

Our solar panel detector took **first place at Karmayogi Institute of Technology** and **second at PCCOER**. I helped with the research and connected the model to the web interface. I was also a **top-two finalist at SVERI, Pandharpur**.

At **CodeRush 1.0**, I worked with team InsightMiners to build a [map of PM₂.₅ and NO₂ levels](https://github.com/PRITIK03/InsightMiners_Coderush-1.0). My [satellite GIS work](https://github.com/PRITIK03/Integrated-Satellite-GIS-Pollution-Detection-and-Alert-System) explores how pollution risk changes over time.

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
