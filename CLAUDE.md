# CLAUDE.md - Development Guidelines

## Project: UI/UX Pro Skill

This is an OpenCode skill for AI-assisted UI/UX design.

## Data Structure

All data files are in `data/` directory:
- `styles.json` - 67 UI styles with keywords, best_for, recommended_animations
- `palettes.json` - 161 color palettes with hex codes
- `typography.json` - 57 font pairings
- `industries.json` - 45 industry categories with reasoning
- `tools.json` - 22 AI design & animation tools
- `trends.json` - 12 design trends
- `animations.json` - 50 animation presets (CSS/React/Framer Motion)

## Animation Entry Schema

Each animation includes:
- `id` - Unique identifier
- `name` - Display name
- `type` - "transition", "keyframe", "micro-interaction"
- `category` - "enter", "exit", "loop", "loading", "feedback", etc.
- `css` - Raw CSS code
- `react` - React useTransition props
- `framer` - Framer Motion code
- `duration` - Recommended timing
- `ease` - Easing function
- `best_for` - Use cases
- `properties` - Animated properties
- `loop` - Whether it's a looping animation

## Adding New Data

When adding new entries:
- Follow existing JSON schema
- Include all required fields
- Test with `scripts/design_system.py`

## Running Tests

```bash
# Test design system generator (includes animations)
python scripts/design_system.py --industry "saas" --project "Test" --output test.json

# Validate JSON files
python -m json.tool data/*.json > /dev/null
```

## Code Style

- Python: Black formatting, type hints
- JSON: 2-space indent, trailing commas allowed