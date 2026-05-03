# Oncology Patients Dashboard

Interactive clinical dashboard built as part of the Microcredential in AI and Big Data in Health (UAB / Hospital Parc Taulí, 2026).

**[View live dashboard](https://minikira85.github.io/dashboard_pacientes_oncologicos/dashboard_oncologico.html)**

---

## About

This dashboard visualises 10,000 synthetic oncology patient records generated with `cancer.py`, structured to match real hospital data formats. Using synthetic data at this scale allows full exploration of clinical patterns without the ethical and legal constraints that come with real patient records — a standard approach in health data science for development and demonstration purposes.

The dataset covers a five-year period (2020–2025) and includes diagnosis codes, visit types, severity levels, episode durations, and regional distribution across patients.

---

## What the dashboard shows

| Panel | Description |
|---|---|
| Top diagnoses | The 10 most frequent oncology diagnoses by visit count |
| Visit trends | Time series of visits by type across 2020–2025 |
| Severity distribution | Breakdown of severity levels by visit type |
| Episode duration | Median length of stay by severity level |
| Geographic distribution | Patient origin by region |

---

## Stack

`Python` · `Chart.js` · `HTML/CSS` · `Google Colab` · `GitHub Pages`

The data generation script (`cancer.py`) was written in Python and executed in Google Colab. The dashboard is a standalone HTML file with embedded JavaScript, deployed via GitHub Pages with no backend required.

---

## Academic context

Developed for Task T6 of the [Microcredential in AI and Big Data in Health](https://www.uab.cat) — UAB / Hospital Parc Taulí, 2026.
