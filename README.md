<div align="center">

<img src="https://capsule-render.vercel.app/api?type=soft&color=0:090a0f,55:111827,100:1e293b&height=175&section=header&text=JSON%20Form%20Renderer&fontSize=38&fontColor=f8fafc&fontAlignY=42&desc=Schema-Driven%20Nested%20JSON%20to%20Styled%20HTML%20and%20PDF%20Engine&descColor=94a3b8&descAlignY=66&descSize=15&animation=fadeIn" width="100%" alt="Dynamic JSON Form Renderer Banner" />

<br />

<!-- Tech Stack Badges -->
<p>
  <img src="https://img.shields.io/badge/Python-3.8+-1E293B?logo=python&style=flat-square&labelColor=090A0F&logoColor=E2E8F0" alt="Python" />
  <img src="https://img.shields.io/badge/Jinja2-Templating-1E293B?logo=jinja&style=flat-square&labelColor=090A0F&logoColor=E2E8F0" alt="Jinja2" />
  <img src="https://img.shields.io/badge/WeasyPrint-PDF%20Generation-1E293B?logo=adobeacrobatreader&style=flat-square&labelColor=090A0F&logoColor=E2E8F0" alt="WeasyPrint" />
  <img src="https://img.shields.io/badge/JSON-Schema%20Driven-1E293B?logo=json&style=flat-square&labelColor=090A0F&logoColor=E2E8F0" alt="JSON" />
  <img src="https://img.shields.io/badge/HTML5%20%26%20CSS3-Card%20Layout-1E293B?logo=html5&style=flat-square&labelColor=090A0F&logoColor=E2E8F0" alt="HTML5 & CSS3" />
</p>

<!-- GitHub Dynamic Badges -->
<p>
  <a href="https://github.com/j-pushkaraj/dynamic-json-form-renderer/stargazers"><img src="https://img.shields.io/github/stars/j-pushkaraj/dynamic-json-form-renderer?logo=github&style=flat-square&labelColor=090A0F&logoColor=E2E8F0&color=1E293B" alt="GitHub Stars" /></a>
  <a href="https://github.com/j-pushkaraj/dynamic-json-form-renderer/network/members"><img src="https://img.shields.io/github/forks/j-pushkaraj/dynamic-json-form-renderer?logo=git&style=flat-square&labelColor=090A0F&logoColor=E2E8F0&color=1E293B" alt="GitHub Forks" /></a>
  <img src="https://img.shields.io/github/repo-size/j-pushkaraj/dynamic-json-form-renderer?logo=files&style=flat-square&labelColor=090A0F&logoColor=E2E8F0&color=1E293B" alt="Repo Size" />
  <img src="https://img.shields.io/github/last-commit/j-pushkaraj/dynamic-json-form-renderer?logo=clockify&style=flat-square&labelColor=090A0F&logoColor=E2E8F0&color=1E293B" alt="Last Commit" />
</p>

<!-- Quick Navigation -->
<p>
  <a href="#overview">Overview</a> •
  <a href="#features">Features</a> •
  <a href="#architecture">Architecture</a> •
  <a href="#tech-stack">Tech Stack</a> •
  <a href="#getting-started">Getting Started</a> •
  <a href="#json-schema">JSON Schema</a> •
  <a href="#project-structure">Structure</a>
</p>

</div>

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg" width="100%" alt="" />
</div>

<a id="overview"></a>
## Executive Overview

**Dynamic JSON Form Renderer** is a zero-hardcoding Python document generation engine that transforms arbitrary, deeply nested form definitions (`definition.json`) and submission payloads (`data.json`) into clean, human-readable **HTML** (`output.html`) and print-ready **PDF** (`output.pdf`) reports. Powered by recursive JSON flattening, **Jinja2** templating, and **WeasyPrint**, it is purpose-built for generating customer dossiers, KYC forms, onboarding summaries, and structured reports where schemas evolve independently of code.

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg" width="100%" alt="" />
</div>

<a id="features"></a>
## Key Features

| Capability | Description |
| :--- | :--- |
| 🌲 **Recursive JSON Auto-Flattening** | `flatten_json()` traverses nested dictionaries (`contact.address.city`) and indexed arrays (`items[0]`) into flat dot-notation keys automatically. |
| 🧹 **Smart Empty-Field Pruning** | Automatically filters out `None` values, blank strings, and panels with no populated fields so output reports stay crisp and clutter-free. |
| 🧩 **Schema-Driven Panel Mapping** | Reads Form.io-style `panel` blocks and `{ "key", "label" }` component definitions from `definition.json` — zero code changes required when fields change. |
| 🎨 **Modern Card-Based HTML Layout** | Renders via `template.html` into responsive elevated white cards with structured key-value rows and clean typography. |
| 📑 **One-Step PDF Export** | Converts the rendered HTML artifact directly into a publication-ready `output.pdf` using **WeasyPrint**. |
| 📦 **Ready-to-Run Sample Included** | Ships with a full *Customer Information Summary* dataset (`definition.json`, `data.json`) and pre-generated `output.html` / `output.pdf` previews. |

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg" width="100%" alt="" />
</div>

<a id="architecture"></a>
## Rendering Pipeline

```mermaid
flowchart LR
    Def["definition.json (Panels, Keys & Labels)"] --> Parser["render_html() Engine (script.py)"]
    Data["data.json (Nested Form Payload)"] --> Flattener["flatten_json() (Dot & Index Keys)"]

    Flattener -->|Flat Key-Value Map| Parser
    Parser -->|Resolved Sections & Labels| Jinja["Jinja2 Engine (template.html)"]
    Jinja -->|Write UTF-8| OutHTML["output.html (Styled Card Report)"]
    OutHTML -->|WeasyPrint HTML().write_pdf()| OutPDF["output.pdf (Print-Ready Document)"]

    style Def fill:#0f172a,stroke:#64748b,stroke-width:1.5px,color:#f8fafc
    style Data fill:#111827,stroke:#818cf8,stroke-width:1.5px,color:#f8fafc
    style Flattener fill:#1e293b,stroke:#94a3b8,stroke-width:1.5px,color:#f8fafc
    style Parser fill:#0b1120,stroke:#38bdf8,stroke-width:1.5px,color:#f8fafc
    style Jinja fill:#171c2b,stroke:#a5b4fc,stroke-width:1.5px,color:#f8fafc
    style OutHTML fill:#0f172a,stroke:#64748b,stroke-width:1.5px,color:#f8fafc
    style OutPDF fill:#111827,stroke:#818cf8,stroke-width:1.5px,color:#f8fafc
```

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg" width="100%" alt="" />
</div>

<a id="tech-stack"></a>
## Tech Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Core Runtime** | ![Python](https://img.shields.io/badge/Python_3-1E293B?logo=python&style=flat-square&labelColor=090A0F&logoColor=E2E8F0) | Recursive JSON parsing, dot-path flattening, and orchestration (`script.py`) |
| **Templating** | ![Jinja2](https://img.shields.io/badge/Jinja2-1E293B?logo=jinja&style=flat-square&labelColor=090A0F&logoColor=E2E8F0) | Dynamic rendering of report title, panel sections, and field key-value rows |
| **PDF Engine** | ![WeasyPrint](https://img.shields.io/badge/WeasyPrint-1E293B?logo=adobeacrobatreader&style=flat-square&labelColor=090A0F&logoColor=E2E8F0) | CSS-accurate conversion from `output.html` to `output.pdf` |
| **Markup & Styling** | ![HTML5](https://img.shields.io/badge/HTML5_&_CSS3-1E293B?logo=html5&style=flat-square&labelColor=090A0F&logoColor=E2E8F0) | Card-based report layout (`template.html`) with flexbox field alignment |

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg" width="100%" alt="" />
</div>

<a id="getting-started"></a>
## Getting Started

### Prerequisites
- **Python 3.8+**
- **WeasyPrint system libraries** (Cairo, Pango, GDK-PixBuf — on macOS: `brew install pango`)

### 1. Clone & Install Dependencies
```bash
git clone https://github.com/j-pushkaraj/dynamic-json-form-renderer.git
cd dynamic-json-form-renderer

python3 -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
pip install jinja2 weasyprint
```

### 2. Generate HTML & PDF Output
```bash
python script.py
```

This reads `definition.json` and `data.json` from the repository root and produces:
- **`output.html`** — Styled, browser-viewable report
- **`output.pdf`** — Print-ready PDF generated via WeasyPrint

### 3. Programmatic Usage
You can also import `render_html` directly inside another Python service:

```python
from script import render_html

render_html(
    definition_path="definition.json",
    data_path="data.json",
    output_html_path="custom_report.html",
    output_pdf_path="custom_report.pdf",
)
```

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg" width="100%" alt="" />
</div>

<a id="json-schema"></a>
## Input JSON Schema Reference

<details>
<summary><b>📋 Sample <code>definition.json</code> (Form Structure & Labels)</b></summary>

```json
[
  {
    "title": "Customer Information Summary",
    "components": [
      {
        "type": "panel",
        "title": "Personal Information",
        "components": [
          { "key": "personal.firstName", "label": "First Name" },
          { "key": "personal.lastName", "label": "Last Name" },
          { "key": "personal.dob", "label": "Date of Birth" }
        ]
      },
      {
        "type": "panel",
        "title": "Contact Details",
        "components": [
          { "key": "contact.email", "label": "Email Address" },
          { "key": "contact.address.street", "label": "Street" },
          { "key": "contact.address.city", "label": "City" }
        ]
      }
    ]
  }
]
```

</details>

<details>
<summary><b>🗂️ Sample <code>data.json</code> (Deeply Nested Submission Payload)</b></summary>

```json
{
  "personal": {
    "firstName": "Akashay",
    "lastName": "Kumar",
    "dob": "1995-08-12"
  },
  "contact": {
    "email": "Akashay.kumar@example.com",
    "phone": "+91-9876543210",
    "address": {
      "street": "221B Baker Street",
      "city": "Mumbai",
      "zip": "400001",
      "country": "India"
    }
  },
  "preferences": {
    "newsletter": "Yes",
    "contactMethod": "Email"
  }
}
```

</details>

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg" width="100%" alt="" />
</div>

<a id="project-structure"></a>
## Project Structure

```text
dynamic-json-form-renderer/
├── script.py          # Recursive flatten_json() + render_html() HTML/PDF generator
├── template.html      # Jinja2 card-layout template with embedded responsive CSS
├── definition.json    # Sample panel/field schema definition
├── data.json          # Sample nested customer submission payload
├── output.html        # Generated HTML report preview
├── output.pdf         # Generated WeasyPrint PDF report preview
└── README.md          # Project documentation
```

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg" width="100%" alt="" />
</div>

<div align="center">

### Author

Built with ❤️ by **[Pushkaraj Joshi](https://github.com/j-pushkaraj)**

<img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/footer.svg" width="100%" alt="Dynamic JSON Form Renderer Footer" />

</div>
