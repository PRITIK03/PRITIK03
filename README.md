![Pritik Kumar Mohanty — AI Engineer | LLM & RAG Systems | Backend Architect. Every answer owes you a source.](assets/hero.svg)

<p align="center">
  <a href="https://www.linkedin.com/in/pritikkumar"><img src="assets/contact-linkedin.svg" alt="LinkedIn" height="34"></a>&nbsp;<a href="https://www.youtube.com/@hector9941"><img src="assets/contact-youtube.svg" alt="YouTube" height="34"></a>
  <img src="assets/contact-discord.svg" alt="Discord username hector._2" height="34">&nbsp;<a href="mailto:pritikkumar03@gmail.com"><img src="assets/contact-email.svg" alt="Email Pritik" height="34"></a>
</p>

Where did the model get that answer? I built [Veritas](https://github.com/PRITIK03/veritas-agent) to check each reply against the passages it retrieved, list the sources and flag anything it can’t verify.

I build Python services for computer vision and agentic RAG. At **TC Consulting Services**, I help plan AWS deployments.

## Experience & education

![2024 · Computer vision → 2025 · Backend and APIs → 2026 · Agentic AI and AWS](assets/career-timeline.svg)

- **TC Consulting Services** · *Oct 2026–present*<br>
  AI/ML intern · I’m designing the submission and review process for an internal catalog of AI skills and plugins.
- **Sciqus Infotech** · *Feb–Aug 2026*<br>
  AI engineering trainee · I built a [churn detector](https://github.com/PRITIK03/Unsupervised-real-time-customer-churn-detection-using-Online-Isolation-Forest-with-continuous-incre) with scheduled updates, adjustable alerts and a monitoring dashboard.
- **Zetheta Algorithms** · *Jan–Feb 2026*<br>
  Quantitative research intern · I simulated market shocks to see when correlations between assets break down.
- **Bluestock** · *Started Jul 2025*<br>
  Software development intern · I wrote REST APIs in Python and Flask.
- **Unified Mentor** · *Jan–Mar 2025*<br>
  Data science intern · I built price prediction and recommendation models.

**B.Tech in Artificial Intelligence and Data Science**<br>
N. K. Orchid College of Engineering and Technology, Solapur · *2026*

## Churn detection

**Two customers logged 20 events this week. Who’s going quiet?** One usually logs 20. The other usually logs 60.

![Illustrative data. Customer A stays near 20 events per week. Customer B drops from 60 to 20.](assets/churn-detection.svg)

I’d check on **Customer B**. At Sciqus, I replaced a single baseline for everyone with two exponentially weighted moving averages per account. The short one catches sudden changes. The long one tracks what’s normal for that customer.

*The chart uses fictional data.*

## Research & competitions

![Three areas of my research. Traffic control, symptom analysis and solar panel dust detection.](assets/research.svg)

### IEEE papers

- [**HyperRouteX** — Next-Gen AI Traffic Control](https://doi.org/10.1109/CIPHER70417.2026.11523859) · CIPHER 2026, NIT Jalandhar
- [Design and Implementation of **Remedy AI** — An AI-Driven Platform for Symptom Analysis and Nutrition Guidance](https://doi.org/10.1109/ICONAT66879.2025.11362542) · ICONAT 2025

### Solar panel inspection

I trained a [dust detector](https://github.com/PRITIK03/Hybrid-VGG16-SVM-Framework-for-Automated-Dust-Detection-on-Solar-Panels-Advancing-Energy-Efficiency) on **1,000+ real-world images** using VGG16 features and an SVM, then connected it to a web interface. Our utility patent application for dust monitoring and cleaning alerts was published in April 2025.

### Competition results & hackathons

<img src="assets/trophy.svg" width="22" height="22" align="middle" alt=""> **First prizes** · KIT Kolhapur & PCCOE Pune<br>
<img src="assets/medal.svg" width="22" height="22" align="middle" alt=""> **Top-two finalist** · SVERI, Pandharpur

![A satellite signal travels to a pin on a folded map.](assets/map-trace.svg)

**CodeRush 1.0** · With InsightMiners, I [mapped PM₂.₅ and NO₂ levels](https://github.com/PRITIK03/InsightMiners_Coderush-1.0). My [satellite GIS work](https://github.com/PRITIK03/Integrated-Satellite-GIS-Pollution-Detection-and-Alert-System) explores how pollution risk changes over time.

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

![My GitHub stats, streaks and top languages above a sunset skyline. Each building represents one day of contributions.](assets/skyline.svg)

<details>
<summary>How the numbers are calculated</summary>

Streaks cover the dates shown. A day counts when GitHub records a contribution. The current streak includes yesterday if today is still empty. Repository statistics exclude forks and private repositories. Language shares use byte counts.

</details>

[![Send me the edge case I missed.](assets/signoff.svg)](mailto:pritikkumar03@gmail.com)

<p align="center"><img src="https://komarev.com/ghpvc/?username=PRITIK03&amp;color=0e75b6" alt="Profile views"></p>
