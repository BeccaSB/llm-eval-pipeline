# LLM Evaluation Pipeline

> 🇬🇧 English | [🇩🇪 Deutsch](#deutsch)

---

## 🇬🇧 English

### Overview

A modular, automated evaluation pipeline for testing Large Language Model (LLM) performance across multiple categories including bilingual (German/English) reasoning, software testing QA, and LLM meta-evaluation. Built to simulate real-world AI quality assurance workflows.

### Features

- Automated prompt-based LLM evaluation
- Keyword-based response scoring system
- Multi-category testing: `bilingual`, `llm_evaluation`, `software_testing`
- Color-coded terminal output for instant readability
- CSV export of results with timestamps
- Easily extendable prompt library in JSON format

### Results Summary

Evaluated across 15 hard, multi-step reasoning prompts:

| Category | Average Score |
|---|---|
| Bilingual (DE/EN) | ~80% |
| Software Testing QA | ~71% |
| LLM Evaluation | ~49% |
| **Overall Average** | **66.5%** |

> The lower scores on LLM meta-evaluation prompts reflect the genuine difficulty of asking a model to evaluate itself — an intentional design choice to stress-test the pipeline.

### Project Structure

```
llm-eval-pipeline/
├── data/
│   └── prompts.json        ← Test prompts (bilingual, QA, LLM eval)
├── results/
│   └── eval_TIMESTAMP.csv  ← Auto-generated results reports
├── src/
│   └── evaluator.py        ← Main evaluation script
├── requirements.txt
└── README.md
```

### Installation

1. Clone the repository:
```bash
git clone https://github.com/BeccaSB/llm-eval-pipeline.git
cd llm-eval-pipeline
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set your API key as an environment variable:

**Windows (PowerShell):**
```powershell
$env:ANTHROPIC_API_KEY="your-key-here"
```

**Mac/Linux:**
```bash
export ANTHROPIC_API_KEY="your-key-here"
```

### Usage

```bash
python src/evaluator.py
```

Results will be printed to the terminal and saved automatically to the `results/` folder as a timestamped CSV file.

### Adding Your Own Prompts

Open `data/prompts.json` and add a new entry following this structure:

```json
{
    "id": 16,
    "category": "your_category",
    "prompt": "Your prompt here",
    "expected_keywords": ["keyword1", "keyword2"]
}
```

### Tech Stack

- Python 3.11
- [Anthropic API](https://www.anthropic.com)
- pandas
- tabulate
- colorama

### Author

**Rebecca Sherwood** — AI/ML Data Engineer & Bilingual Software Tester  
Native German | Native-level English  
[GitHub](https://github.com/BeccaSB) | [LinkedIn](https://www.linkedin.com/in/rebecca-s-9a4b3096/)

---

---

## 🇩🇪 Deutsch

<a name="deutsch"></a>

### Überblick

Eine modulare, automatisierte Evaluierungspipeline zum Testen der Leistung von Large Language Models (LLMs) in mehreren Kategorien, darunter zweisprachiges (Deutsch/Englisch) Denken, Software-Test-QA und LLM-Meta-Evaluierung. Das Projekt simuliert reale KI-Qualitätssicherungsworkflows.

### Funktionen

- Automatisierte prompt-basierte LLM-Evaluierung
- Keyword-basiertes Bewertungssystem für Antworten
- Mehrkategorien-Tests: `bilingual`, `llm_evaluation`, `software_testing`
- Farbkodierte Terminalausgabe für sofortige Lesbarkeit
- CSV-Export der Ergebnisse mit Zeitstempeln
- Leicht erweiterbare Prompt-Bibliothek im JSON-Format

### Ergebnisübersicht

Evaluiert anhand von 15 anspruchsvollen, mehrstufigen Reasoning-Prompts:

| Kategorie | Durchschnittliche Punktzahl |
|---|---|
| Zweisprachig (DE/EN) | ~80% |
| Software-Testing QA | ~71% |
| LLM-Evaluierung | ~49% |
| **Gesamtdurchschnitt** | **66.5%** |

> Die niedrigeren Werte bei den LLM-Meta-Evaluierungsprompts spiegeln die echte Schwierigkeit wider, ein Modell zur Selbstevaluierung aufzufordern — eine bewusste Designentscheidung, um die Pipeline zu belasten.

### Projektstruktur

```
llm-eval-pipeline/
├── data/
│   └── prompts.json        ← Testprompts (zweisprachig, QA, LLM-Eval)
├── results/
│   └── eval_TIMESTAMP.csv  ← Automatisch generierte Ergebnisberichte
├── src/
│   └── evaluator.py        ← Hauptskript für die Evaluierung
├── requirements.txt
└── README.md
```

### Installation

1. Repository klonen:
```bash
git clone https://github.com/BeccaSB/llm-eval-pipeline.git
cd llm-eval-pipeline
```

2. Abhängigkeiten installieren:
```bash
pip install -r requirements.txt
```

3. API-Schlüssel als Umgebungsvariable setzen:

**Windows (PowerShell):**
```powershell
$env:ANTHROPIC_API_KEY="dein-schlüssel-hier"
```

**Mac/Linux:**
```bash
export ANTHROPIC_API_KEY="dein-schlüssel-hier"
```

### Verwendung

```bash
python src/evaluator.py
```

Die Ergebnisse werden im Terminal angezeigt und automatisch als CSV-Datei mit Zeitstempel im Ordner `results/` gespeichert.

### Eigene Prompts hinzufügen

Öffne `data/prompts.json` und füge einen neuen Eintrag nach dieser Struktur hinzu:

```json
{
    "id": 16,
    "category": "deine_kategorie",
    "prompt": "Dein Prompt hier",
    "expected_keywords": ["schlüsselwort1", "schlüsselwort2"]
}
```

### Technologien

- Python 3.11
- [Anthropic API](https://www.anthropic.com)
- pandas
- tabulate
- colorama

### Autorin

**Rebecca Sherwood** — KI/ML Data Engineer & Zweisprachige Software-Testerin  
Deutsch (Muttersprache) | Englisch (muttersprachliches Niveau)  
[GitHub](https://github.com/BeccaSB) | [LinkedIn](https://www.linkedin.com/in/rebecca-s-9a4b3096/)