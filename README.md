<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:164e63,50:0891b2,100:2dd4bf&height=210&section=header&text=JSON%20Form%20Renderer&fontSize=40&fontColor=ffffff&fontAlignY=38&desc=Schema-Driven%20Nested%20JSON%20to%20Styled%20HTML%20and%20PDF%20Engine&descAlignY=62&descSize=17&animation=fadeIn" width="100%" alt="Dynamic JSON Form Renderer Banner" />
  <p>
    <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=16&duration=3000&pause=1000&color=2DD4BF&center=true&vCenter=true&width=760&height=34&lines=Recursive+Flattening+of+Deeply+Nested+JSON+Payloads;Schema-Driven+Form.io+Panel+Mapping+with+Blank+Field+Pruning;Automated+Styled+HTML+and+Print-Ready+PDF+via+WeasyPrint" alt="Animated Highlights" />
  </p>


<br />

<!-- Tech Stack Badges -->
<p>
  <img src="https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Jinja2-Templating-B41717?style=for-the-badge&logo=jinja&logoColor=white" alt="Jinja2" />
  <img src="https://img.shields.io/badge/WeasyPrint-PDF%20Generation-0891B2?style=for-the-badge&logo=adobeacrobatreader&logoColor=white" alt="WeasyPrint" />
  <img src="https://img.shields.io/badge/JSON-Schema%20Driven-164E63?style=for-the-badge&logo=json&logoColor=white" alt="JSON" />
  <img src="https://img.shields.io/badge/HTML5%20%26%20CSS3-Card%20Layout-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5 & CSS3" />
</p>

<!-- GitHub Dynamic Badges -->
<p>
  <a href="https://github.com/j-pushkaraj/dynamic-json-form-renderer/stargazers"><img src="https://img.shields.io/github/stars/j-pushkaraj/dynamic-json-form-renderer?style=for-the-badge&color=0891b2&logo=github" alt="GitHub Stars" /></a>
  <a href="https://github.com/j-pushkaraj/dynamic-json-form-renderer/network/members"><img src="https://img.shields.io/github/forks/j-pushkaraj/dynamic-json-form-renderer?style=for-the-badge&color=0e7490&logo=git" alt="GitHub Forks" /></a>
  <img src="https://img.shields.io/github/repo-size/j-pushkaraj/dynamic-json-form-renderer?style=for-the-badge&color=14b8a6&logo=files&logoColor=white" alt="Repo Size" />
  <img src="https://img.shields.io/github/last-commit/j-pushkaraj/dynamic-json-form-renderer?style=for-the-badge&color=164e63&logo=clockify&logoColor=white" alt="Last Commit" />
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
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

<a id="overview"></a>
## 📄 Executive Overview

**Dynamic JSON Form Renderer** is a zero-hardcoding Python document generation engine that transforms arbitrary, deeply nested form definitions (`definition.json`) and submission payloads (`data.json`) into clean, human-readable **HTML** (`output.html`) and print-ready **PDF** (`output.pdf`) reports. Powered by recursive JSON flattening, **Jinja2** templating, and **WeasyPrint**, it is purpose-built for generating customer dossiers, KYC forms, onboarding summaries, and structured reports where schemas evolve independently of code.

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

<a id="features"></a>
## ✨ Key Features

| Capability | Description |
| :--- | :--- |
| 🌲 **Recursive JSON Auto-Flattening** | `flatten_json()` traverses nested dictionaries (`contact.address.city`) and indexed arrays (`items[0]`) into flat dot-notation keys automatically. |
| 🧹 **Smart Empty-Field Pruning** | Automatically filters out `None` values, blank strings, and panels with no populated fields so output reports stay crisp and clutter-free. |
| 🧩 **Schema-Driven Panel Mapping** | Reads Form.io-style `panel` blocks and `{ "key", "label" }` component definitions from `definition.json` — zero code changes required when fields change. |
| 🎨 **Modern Card-Based HTML Layout** | Renders via `template.html` into responsive elevated white cards with structured key-value rows and clean typography. |
| 📑 **One-Step PDF Export** | Converts the rendered HTML artifact directly into a publication-ready `output.pdf` using **WeasyPrint**. |
| 📦 **Ready-to-Run Sample Included** | Ships with a full *Customer Information Summary* dataset (`definition.json`, `data.json`) and pre-generated `output.html` / `output.pdf` previews. |

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

<a id="architecture"></a>
## 🏗️ Rendering Pipeline

```mermaid
flowchart LR
    Def["definition.json (Panels, Keys & Labels)"] --> Parser["render_html() Engine (script.py)"]
    Data["data.json (Nested Form Payload)"] --> Flattener["flatten_json() (Dot & Index Keys)"]

    Flattener -->|Flat Key-Value Map| Parser
    Parser -->|Resolved Sections & Labels| Jinja["Jinja2 Engine (template.html)"]
    Jinja -->|Write UTF-8| OutHTML["output.html (Styled Card Report)"]
    OutHTML -->|WeasyPrint HTML().write_pdf()| OutPDF["output.pdf (Print-Ready Document)"]

    style Def fill:#164e63,stroke:#2dd4bf,stroke-width:2px,color:#ffffff
    style Data fill:#164e63,stroke:#2dd4bf,stroke-width:2px,color:#ffffff
    style Flattener fill:#0e7490,stroke:#5eead4,stroke-width:2px,color:#ffffff
    style Parser fill:#0891b2,stroke:#99f6e4,stroke-width:2px,color:#ffffff
    style Jinja fill:#0f766e,stroke:#2dd4bf,stroke-width:2px,color:#ffffff
    style OutHTML fill:#1e293b,stroke:#2dd4bf,stroke-width:2px,color:#f8fafc
    style OutPDF fill:#042f2e,stroke:#5eead4,stroke-width:2px,color:#ffffff
```

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

<a id="tech-stack"></a>
## 🛠️ Tech Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Core Runtime** | ![Python](https://img.shields.io/badge/Python_3-3776AB?style=flat-square&logo=python&logoColor=white) | Recursive JSON parsing, dot-path flattening, and orchestration (`script.py`) |
| **Templating** | ![Jinja2](https://img.shields.io/badge/Jinja2-B41717?style=flat-square&logo=jinja&logoColor=white) | Dynamic rendering of report title, panel sections, and field key-value rows |
| **PDF Engine** | ![WeasyPrint](https://img.shields.io/badge/WeasyPrint-0891B2?style=flat-square&logo=adobeacrobatreader&logoColor=white) | CSS-accurate conversion from `output.html` to `output.pdf` |
| **Markup & Styling** | ![HTML5](https://img.shields.io/badge/HTML5_&_CSS3-E34F26?style=flat-square&logo=html5&logoColor=white) | Card-based report layout (`template.html`) with flexbox field alignment |

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

<a id="getting-started"></a>
## 🚀 Getting Started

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
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

<a id="json-schema"></a>
## 🧩 Input JSON Schema Reference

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
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

<a id="project-structure"></a>
## 📁 Project Structure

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
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

<div align="center">

### 👨‍💻 Author

Built with ❤️ by **[Pushkaraj Joshi](https://github.com/j-pushkaraj)**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:164e63,50:0891b2,100:2dd4bf&height=110&section=footer" width="100%" alt="Dynamic JSON Form Renderer Footer" />

</div>
