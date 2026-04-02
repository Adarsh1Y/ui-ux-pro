# UI/UX Pro

AI-powered design intelligence for building professional interfaces.

## Overview

UI/UX Pro provides comprehensive design knowledge including:
- **67 UI Styles** - From minimalist to maximalist, find the perfect style
- **161 Color Palettes** - Industry-specific color schemes
- **57 Font Pairings** - Curated typography combinations
- **45 Industry Guidelines** - Reasoning rules for different sectors
- **50 Animation Presets** - CSS, React, and Framer Motion animations
- **22 AI Design Tools** - Recommendations for AI-powered design tools

## Installation

```bash
cd ~/.opencode/skills
git clone https://github.com/Adarsh1Y/ui-ux-pro.git
```

## Usage

### Design System Generator

Generate a complete design system for your project:

```bash
python scripts/design_system.py --industry "saas" --project "MyApp" --output design-system.json
```

Options:
- `--industry` - Industry name (e.g., "saas", "healthcare", "fintech")
- `--project` - Project name
- `--style` - Specific style preference
- `--use-case` - Use case description
- `--output` - Output file path

### API Usage

```python
from scripts.design_system import generate_design_system

system = generate_design_system(
    industry="fintech",
    project_name="BankingApp",
    use_case="mobile banking"
)
```

## Data Files

- `data/styles.json` - UI styles with keywords and use cases
- `data/palettes.json` - Color palettes by industry
- `data/typography.json` - Font pairings with Google Fonts links
- `data/industries.json` - Industry-specific design guidelines
- `data/tools.json` - AI design tool & animation library recommendations
- `data/trends.json` - Current design trends
- `data/animations.json` - Animation presets with CSS/React/Framer code

## For AI Assistants

The skill auto-activates for:
- UI/UX design tasks
- Frontend development
- Design system creation
- Color/typography selection

Trigger keywords: "design", "ui", "ux", "interface", "frontend", "color", "typography", "style", "animation", "animate", "transition", "micro-interaction"