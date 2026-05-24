# layoff-skill (裁员.skill)

> Layoff Handling & AI-era Career Transition Strategy

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

<div align="center">

**When AI reshapes the workplace, when layoffs become reality**  
**We help you stabilize, plan your next move, and rebuild**

[Quick Start](#installation) · [Core Features](#core-features) · [Usage](#usage) · [Contributing](#contributing)

**[English](README.md)** | [中文说明](docs/lang/README_ZH.md)

</div>

---

## Overview

**layoff-skill** is a career transition assistant designed for layoff impact and AI workplace restructuring. Core objectives:

- Help users **stabilize the present** (emotional support, cash flow management, local resource connection)
- Plan **next career steps** (risk diagnosis, transferable skills assessment, transition direction recommendations)
- Gradually **rebuild career and life order** (30-day action plan, community connection, success case library)

## Core Features

### 🎯 Minimal Essential Profile
- Only 4 required fields (job title, industry, region, status)
- Privacy-respecting, no forced collection of sensitive information
- Gender not used as a core routing criterion

### 📊 Dual-Axis Risk Diagnosis
- **Risk Exposure**: Likelihood of job being reshaped by AI
- **Action Urgency**: Unemployment status, cash flow, family burden
- 3×3 matrix for precise positioning, avoiding crude single ratings

### 🔌 Plugin Architecture
- **Industry Plugins**: Tech, retail, customer service, translation, administration, etc.
- **Region Plugins**: China (Tier 1/New Tier 1/Tier 2-3), US, Germany, Singapore
- **Transition Path Plugins**: Adjacent upgrade, skill recombination, new track

### 📝 Tiered Output Modes
- **Light Mode**: When emotionally anxious, 1 path + today's 3 tasks
- **Standard Mode**: 2 path comparison + 30-day action plan
- **Deep Mode**: Complete analysis + budget advice + career narrative template

## Installation

### Claude Code

```bash
# Install to current project (run in git repo root)
mkdir -p .claude/skills
git clone https://github.com/yourusername/layoff-skill .claude/skills/layoff-skill

# Or install globally (available to all projects)
git clone https://github.com/yourusername/layoff-skill ~/.claude/skills/layoff-skill
```

### Kiro

```bash
mkdir -p ~/.kiro/skills
git clone https://github.com/yourusername/layoff-skill ~/.kiro/skills/layoff-skill
```

### Dependencies

```bash
pip3 install -r requirements.txt
```

## Usage

In Claude Code or Kiro, type:

```
/layoff-skill
```

Follow the prompts to answer questions. The system will:
1. Confirm output mode (light/standard/deep)
2. Collect minimal essential profile (≤8 questions)
3. Perform dual-axis risk diagnosis
4. Match transition paths
5. Generate personalized action plan

## Project Structure

```
layoff-skill/
├── SKILL.md                    # Single entry point (YAML frontmatter + Markdown)
├── README.md
├── CHANGELOG.md
├── LICENSE
├── requirements.txt
├── scripts/                    # Deterministic task scripts
│   ├── risk_assessor.py       # Dual-axis risk diagnosis
│   ├── path_ranker.py         # Transition path matching & ranking
│   └── test_system.py         # System test script
├── templates/                  # Conversation/output templates
│   ├── intake_minimal.md      # Minimal essential profile collection
│   ├── action_plan_template.md # Action plan template
│   ├── report_light.md        # Light mode report
│   ├── report_standard.md     # Standard mode report
│   └── report_deep.md         # Deep mode report
├── references/                 # Long documents (load on demand)
│   ├── plugin_schema.md       # Plugin data format specification
│   └── disclaimer_full.md     # Full disclaimer
├── docs/                       # Project documentation
│   ├── lang/                  # Multi-language documentation
│   │   └── README_ZH.md       # Chinese documentation
│   ├── PROJECT_SUMMARY.md     # Project summary
│   ├── QUICKSTART.md          # Quick start guide
│   ├── INDUSTRY_GROUPING_STRATEGY.md  # Industry grouping strategy
│   ├── INDUSTRY_EXPANSION_STATUS.md   # Industry expansion status
│   ├── INDUSTRY_EXPANSION_PLAN.md     # Industry expansion plan
│   ├── INDUSTRY_PLUGINS_COMPLETE.md   # Industry plugins completion status
│   ├── GROUPING_REFACTOR_COMPLETE.md  # Grouping refactor completion report
│   ├── RENAME_COMPLETE.md     # Rename completion report
│   └── VERIFICATION_REPORT.md # Verification report
└── data/                       # Plugin data
    ├── industry_impact.csv    # Industry AI impact data
    ├── industry_plugins/      # Industry plugins (16 total)
    │   ├── accounting_basic.json
    │   ├── content_media.json
    │   ├── customer_service.json
    │   ├── customer_service_sales.json
    │   ├── data_entry.json
    │   ├── default.json
    │   ├── education_training.json
    │   ├── finance_accounting.json
    │   ├── hr_legal.json
    │   ├── information_technology.json
    │   ├── marketing_operations.json
    │   ├── office_administrative.json
    │   ├── product_design.json
    │   ├── retail_ecommerce.json
    │   ├── tech.json
    │   └── translation.json
    ├── region_plugins/        # Region plugins
    │   ├── default.json
    │   └── china_tier1.json
    └── transition_paths/      # Transition path plugins
        ├── customer_service.json
        ├── customer_service_sales.json
        ├── software_dev.json
        └── translator.json
```

## Design Principles

### Product Robustness
- **What we don't do**: Not a substitute for legal/psychological counseling, no core routing based on gender, no forced collection of sensitive information
- **Graceful degradation**: Use default values when plugins are missing, immediately output crisis hotlines when emotional risk is high
- **Clear boundaries**: All recommendations are informational references, users must make independent decisions

### Technical Architecture
- **Progressive loading**: AI first reads `SKILL.md`'s `name` + `description`, loads full content when triggered
- **Plugin convergence**: MVP has only three core plugins (industry, region, transition path), avoiding maintenance explosion
- **Rule modules**: Age, financial, and other dimensions implemented with weight parameters, not split into numerous JSONs

## Contributing

Community contributions of new plugin data are welcome!

### Contribution Process
1. Fork this repository
2. Add or modify files in the corresponding `data/` directory
3. Refer to `references/plugin_schema.md` to ensure correct format
4. Submit a Pull Request

### Plugin Types
- **Industry Plugins**: AI impact analysis and transition recommendations for new industries
- **Region Plugins**: Policy resources and localized information for new countries/regions
- **Transition Path Plugins**: Transition paths and learning resources for new job roles

## Disclaimer

- This Skill **does not replace** legal advice or psychological counseling services
- This Skill **does not make discriminatory recommendations based on gender, age, or other demographic attributes**
- All recommendations are informational and action references; users must make independent decisions based on their own circumstances

## License

MIT License © layoff-skill Team

## Acknowledgments

This project references the architectural design of [colleague-skill](https://github.com/titanwings/colleague-skill) and follows the [AgentSkills](https://agentskills.io) open standard.

---

<div align="center">

**layoff-skill** - When AI reshapes the workplace, when layoffs become reality, we help you start anew

Colleague left? Use [colleague-skill](https://github.com/titanwings/colleague-skill) to preserve their knowledge  
Got laid off? Use **layoff-skill** to start anew

</div>
