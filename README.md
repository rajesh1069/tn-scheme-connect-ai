
# 🏛️ TN Scheme Connect AI

> Government schemes shouldn't require a treasure hunt.
> Find the information. Verify the source. Avoid the guesswork.

An independent educational chatbot prototype designed
to simplify access to Tamil Nadu government scheme
information using structured retrieval, knowledge
graphs, guardrails and automated evaluations.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-red)
![Neo4j](https://img.shields.io/badge/Neo4j-Graph-green)
![Evaluations](https://img.shields.io/badge/Evals-8%2F8-success)
![Status](https://img.shields.io/badge/Status-Prototype-orange)

## 🎯 Problem Statement

Government scheme information can be difficult to
navigate. Traditional chatbots may also generate
unsupported or incomplete answers.

This project explores a grounded, source-aware
approach to government scheme discovery.

## ✨ Key Features

- Government scheme information extraction
- Structured JSON dataset
- Neo4j knowledge graph prototype
- OpenAI generation experiments
- Three-layer guardrail architecture
- Deterministic fallback responses
- Automated evaluation framework
- JSON and Markdown evaluation reports
- Streamlit conversational interface
- Official source references
- Zero paid API calls in local chatbot mode

## 🏗️ Architecture

```mermaid
flowchart TD
    A[Citizen Question] --> B[Input Guardrail]
    B -->|Allowed| C[Local JSON Retrieval]
    B -->|Blocked| X[Safe Rejection]
    C --> D[Context Guardrail]
    D -->|Valid Records| E[Deterministic Response]
    D -->|No Records| Y[No Data Response]
    E --> F[Output Guardrail]
    F --> G[Citizen Response]
    G --> H[Official Source Reference]
    I[Neo4j AuraDB Prototype] -. Future Integration .-> C
    J[OpenAI Generation Experiment] -. Tested Separately .-> E
    K[Automated Evaluations] -. Validates Components .-> F
```

## 🧠 Knowledge Graph

The graph prototype contains:

- 1 Department node
- 5 Scheme nodes
- 5 LISTS_SCHEME relationships

```mermaid
graph LR
    D[Agriculture - Farmers Welfare Department]
    D -->|LISTS_SCHEME| S1[Training to Farmers]
    D -->|LISTS_SCHEME| S2[Foundation and Certified Seeds]
    D -->|LISTS_SCHEME| S3[Nuclear Poly Hedrosis Virus]
    D -->|LISTS_SCHEME| S4[Rhizobium Packets - Oilseeds]
    D -->|LISTS_SCHEME| S5[Distribution of Gypsum]
```

## 🛡️ Guardrail Architecture

| Layer | Purpose |
|---|---|
| Input | Detect invalid and selected suspicious questions |
| Context | Validate fields, source URLs and duplicate IDs |
| Output | Check listing completeness and render grounded answers |

## 📊 Evaluation Results

| Metric | Result |
|---|---|
| Automated evaluation tests | 8/8 passed |
| Streamlit functional tests | 6/6 passed |
| Input guardrail tests | 7/7 passed |
| Indexed schemes | 5 |
| Guardrail layers | 3 |
| Local chatbot API calls | 0 |
| Generation experiment tokens | 956 |

In a two-scheme generation experiment, the initial
LLM answer returned only one scheme.

A deterministic output guardrail improved final
listing completeness from 50% to 100% for that
specific test.

These results apply to the defined prototype tests,
not to all possible citizen questions.

## 📸 Application Screenshots

### Chatbot Interface

![Chatbot](screenshots/01_chatbot_home.png)

### Scheme Retrieval

![Retrieval](screenshots/02_scheme_retrieval.png)

### Guardrail Protection

![Guardrails](screenshots/03_guardrail_protection.png)

### Unavailable Information Handling

![No Data](screenshots/04_no_data_handling.png)

### Evaluation Report

![Evaluations](screenshots/05_evaluation_report.png)

## 🚀 Getting Started

Create and activate a Python virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\activate
python -m pip install streamlit
```

Launch the local chatbot:

```powershell
python -m streamlit run app.py --server.address 127.0.0.1 --browser.gatherUsageStats false
```

Open http://127.0.0.1:8501 in your browser.

No OpenAI or Neo4j credentials are required
for the local chatbot mode.

## 🧪 Run Evaluations

```powershell
python evaluate_pipeline.py
python generate_eval_report.py
```

Evaluation reports are available in:

- reports/evaluation_report.json
- reports/evaluation_report.md

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| BeautifulSoup | Website information extraction |
| Neo4j AuraDB | Knowledge graph prototype |
| Cypher | Graph queries |
| OpenAI API | LLM generation experiments |
| Streamlit | Chatbot interface |
| JSON | Structured data and evaluation reports |
| Mermaid | Architecture visualization |

## ⚠️ Known Limitations

- Only five scheme records are currently indexed.
- The chatbot uses local JSON retrieval and keyword matching.
- Live Python-to-Neo4j connectivity remains unresolved
  due to TLS certificate validation.
- The current UI uses deterministic responses.
- Automated evaluations use simulated LLM output.
- Eligibility, benefits and application procedures
  are not included in the current dataset.
- Guardrails are educational controls, not
  comprehensive production security measures.

## 🔮 Future Enhancements

- Secure live Neo4j integration
- Expanded government scheme coverage
- Semantic and hybrid retrieval
- Tamil and English language support
- Eligibility information discovery
- Advanced guardrails and evaluation datasets
- Live LLM integration with cost monitoring

## 🔗 Official Data Source

Government of Tamil Nadu:

https://www.tn.gov.in/scheme_list.php?dep_id=Mg==

## Disclaimer

This is an independent educational prototype.
It is not affiliated with or endorsed by the
Government of Tamil Nadu.

Users should verify scheme information, eligibility
and application procedures through official sources.

## 👨‍💻 Author

Rajagopal M

Generative AI | Cloud Infrastructure | Cybersecurity |
Intelligent Automation

Built as part of my hands-on Generative AI learning journey.

---

**Retrieve responsibly. Validate consistently. Answer reliably.**
