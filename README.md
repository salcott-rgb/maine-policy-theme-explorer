# Maine Policy Theme Explorer

A public-facing proof of concept for exploring Maine Revised Statutes Title 20-A, Part 5 by policy theme, statute, plain-language summary, and related policy concepts.

## Overview

The Maine Policy Theme Explorer organizes a representative set of statutes into a thematic structure designed for non-linear exploration.

The current proof of concept focuses on:

- **Layer 1 — Primary Theme:** the principal policy domain.
- **Layer 2 — Secondary Theme:** a narrower policy lens within the primary theme.

The underlying workbook also retains tertiary and quaternary themes and multiple tags so that statutes can be discovered through more than one policy concept.

This is a research and demonstration prototype. It is not legal advice and it is not a complete classification of Title 20-A, Part 5.

## Live Demonstration

After deployment, add the public Streamlit URL here:

**Live app:** `PASTE-YOUR-STREAMLIT-APP-URL-HERE`

## Current Features

The Streamlit application includes:

- full-text search across theme fields, titles, summaries, and tags;
- filtering by Primary Theme;
- filtering by Secondary Theme;
- filtering by chapter;
- guided policy-question buttons;
- plain-language statute summaries;
- “Why It Exists” policy-purpose statements;
- display of tertiary and quaternary themes when available;
- related-statute discovery based on shared themes and tags;
- Layer 1 → Layer 2 theme overview;
- access to the workbook's Theme Vocabulary; and
- CSV download of filtered results.

## Research Structure

```text
Statute
   ↓
Primary Theme
   ↓
Secondary Theme
   ↓
Tertiary Theme (optional)
   ↓
Quaternary Theme (optional)
   ↓
Theme Tags
   ↓
Plain-Language Summary
   ↓
Why It Exists
```

The web explorer emphasizes Layers 1 and 2 because they provide the clearest public navigation structure while retaining the deeper classifications for context and discovery.

## Data Source

The application reads:

```text
Chapter5_Policy_Theme_Map_Enhanced_POC.xlsx
```

The principal worksheet is:

```text
Policy_Theme_Map_POC
```

The workbook also includes:

- `Theme_Vocabulary` — definitions and examples for primary and secondary themes;
- `Layer1_2_Explorer_Index` — a compact Layer 1/Layer 2 index for explorer design; and
- `Read_Me` — notes on the proof-of-concept methodology and scope.

The source workbook identifies this as a representative proof of concept rather than a complete classification of Part 5.

## Repository Structure

```text
maine-policy-theme-explorer/
├── app.py
├── Chapter5_Policy_Theme_Map_Enhanced_POC.xlsx
├── requirements.txt
└── README.md
```

## Running Locally

```bash
cd ~/Documents/GitHub/maine-policy-theme-explorer
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py
```

Streamlit will normally provide a local browser address such as:

```text
http://localhost:8501
```

To stop the local application, return to Terminal and press `Control + C`.

## GitHub Desktop Workflow

Use the GitHub-connected folder as the permanent working copy:

```text
Documents/GitHub/maine-policy-theme-explorer
```

For an update:

1. Edit or replace the relevant file in that folder.
2. Open GitHub Desktop.
3. Review the files listed under **Changes**.
4. Enter a short commit summary.
5. Click **Commit to main**.
6. Click **Push origin**.

After the repository is connected to Streamlit Community Cloud, pushed changes can be reflected in the public deployment.

## Streamlit Community Cloud Deployment

Use:

```text
Repository: salcott-rbg/maine-policy-theme-explorer
Branch: main
Main file path: app.py
```

## Current Proof-of-Concept Themes

The workbook contains primary themes including Governance & Administration, Student Rights & Protections, Finance & Funding, Accountability & Reporting, Student Success, Institutional Authorization, Academic Programs & Quality, Facilities & Infrastructure, Workforce & Professional Education, and Historical / Repealed Programs.

## Handoff Notes

A new maintainer should understand four components:

1. **Theme methodology** — how statutes receive Primary, Secondary, and deeper thematic classifications.
2. **Workbook** — the reviewed source of structured theme data.
3. **Streamlit application** — the public interface.
4. **GitHub + Streamlit Community Cloud** — version control and hosting.

The web application should remain read-only. Changes to the thematic analysis should be reviewed in the source workbook and then published through the repository.

## Disclaimer

This project is a research and policy-analysis prototype. It is not an official publication of the State of Maine and should not be relied upon as legal advice or as a substitute for the official statutory text.
