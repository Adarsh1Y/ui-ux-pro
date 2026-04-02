#!/usr/bin/env python3
"""
Design System Generator
Generates comprehensive design systems based on industry, style, and preferences
"""

import json
import argparse
import random
from pathlib import Path
from typing import Optional

SKILL_DIR = Path(__file__).parent.parent


def load_json(filename: str) -> dict:
    with open(SKILL_DIR / "data" / filename, "r") as f:
        return json.load(f)


def select_palettes(industry: str, palettes: list) -> list:
    industry_lower = industry.lower()
    matching = [p for p in palettes if industry_lower in p.get("industry", "").lower()]
    if matching:
        return random.sample(matching, min(3, len(matching)))
    return random.sample(palettes, 3)


def select_typography(industry: str, typography: list) -> list:
    industry_lower = industry.lower()
    for t in typography:
        if industry_lower in t.get("industry", "").lower():
            return [t]
    return random.sample(typography, 2)


def select_styles(use_case: str, styles: list) -> list:
    use_lower = use_case.lower()
    matching = []
    for s in styles:
        keywords = s.get("keywords", [])
        if isinstance(keywords, list):
            keywords_str = " ".join(keywords).lower()
        else:
            keywords_str = keywords.lower()
        if use_lower in keywords_str:
            matching.append(s)
    if matching:
        return random.sample(matching, min(2, len(matching)))
    return random.sample(styles, 2)


def select_animations(style_names: list, animations: list) -> list:
    animation_map = {
        "fade-in": ["fade-in", "fade-up", "fade-down"],
        "fade-up": ["fade-up", "stagger-fade-in"],
        "scale-in": ["scale-in", "elastic-scale"],
        "blur-in": ["blur-in", "blur-out"],
        "gradient-flow": ["gradient-flow", "float"],
        "glitch": ["glitch", "color-shift"],
        "glow-pulse": ["glow-pulse", "pulse"],
        "pulse": ["pulse", "breathe"],
        "bounce": ["bounce", "elastic-scale"],
        "float": ["float", "breathe"],
        "button-hover": ["button-hover", "button-click", "ripple"],
        "card-hover-lift": ["card-hover-lift", "scale-in"],
        "stagger-fade-in": ["stagger-fade-in", "scroll-reveal-up"],
        "parallax": ["parallax", "scroll-reveal-up", "sticky-header"],
        "scroll-reveal-up": ["scroll-reveal-up", "stagger-fade-in"],
        "toggle-switch": ["toggle-switch"],
        "ripple": ["ripple", "button-click"],
        "button-click": ["button-click", "ripple"],
        "input-focus": ["input-focus"],
        "typing": ["typing", "dot-pulse"],
        "dot-pulse": ["dot-pulse", "typing"],
        "counter-animate": ["counter-animate", "progress-bar"],
        "progress-bar": ["progress-bar", "counter-animate"],
        "scan-line": ["scan-line", "glitch"],
        "color-shift": ["color-shift", "glitch"],
        "elastic-scale": ["elastic-scale", "bounce"],
        "shake": ["shake", "wiggle"],
        "wiggle": ["wiggle", "check-success"],
        "check-success": ["check-success", "wiggle"],
        "flip": ["flip", "flip-x"],
        "spin": ["spin", "pulse"],
        "skeleton-shimmer": ["skeleton-shimmer", "dot-pulse"],
        "letter-spacing-in": ["letter-spacing-in", "slide-reveal"],
        "slide-reveal": ["slide-reveal", "letter-spacing-in"],
        "slide-in-up": ["slide-in-up", "slide-in-down"],
        "slide-in-right": ["slide-in-right", "slide-in-left"],
        "slide-in-left": ["slide-in-left", "slide-in-right"],
        "accordion-expand": ["accordion-expand", "dropdown-reveal"],
        "dropdown-reveal": ["dropdown-reveal", "accordion-expand"],
        "tab-switch": ["tab-switch"],
        "image-zoom": ["image-zoom", "card-hover-lift"],
        "heartbeat": ["heartbeat", "pulse"],
        "none": ["none"],
        "instant": ["instant"],
        "hard-cut": ["hard-cut"],
        "blink": ["blink", "pulse"],
        "rotate": ["rotate", "spin"]
    }
    
    result = []
    for style_name in style_names:
        style_lower = style_name.lower()
        if "minimal" in style_lower or "swiss" in style_lower:
            result.extend(["fade-in", "fade-up", "stagger-fade-in"])
        elif "glass" in style_lower:
            result.extend(["blur-in", "fade-in", "gradient-flow"])
        elif "cyberpunk" in style_lower or "retro" in style_lower:
            result.extend(["glitch", "glow-pulse", "color-shift"])
        elif "brutal" in style_lower:
            result.extend(["none"])
        elif "3d" in style_lower or "spatial" in style_lower:
            result.extend(["fade-in", "scale-in", "flip"])
        elif "motion" in style_lower or "parallax" in style_lower:
            result.extend(["parallax", "scroll-reveal-up", "stagger-fade-in"])
        elif "micro" in style_lower:
            result.extend(["button-click", "ripple", "toggle-switch", "input-focus"])
        elif "neon" in style_lower:
            result.extend(["glow-pulse", "pulse", "glitch"])
        elif "dashboard" in style_lower or "data" in style_lower:
            result.extend(["counter-animate", "progress-bar", "fade-in"])
        elif "loading" in style_lower or "skeleton" in style_lower:
            result.extend(["skeleton-shimmer", "dot-pulse", "progress-bar"])
        else:
            result.extend(["fade-in", "scale-in"])
    
    unique = []
    for a in result:
        if a not in unique and a in animation_map:
            unique.append(a)
    
    return unique[:5]


def generate_design_system(
    industry: str,
    project_name: str,
    style: Optional[str] = None,
    use_case: Optional[str] = None
) -> dict:
    data = {
        "styles": load_json("styles.json")["styles"],
        "palettes": load_json("palettes.json")["palettes"],
        "typography": load_json("typography.json")["fonts"],
        "industries": load_json("industries.json")["industries"],
        "tools": load_json("tools.json")["tools"],
        "trends": load_json("trends.json")["trends"],
        "animations": load_json("animations.json")["animations"]
    }

    selected_palettes = select_palettes(industry, data["palettes"])
    selected_typography = select_typography(industry, data["typography"])
    selected_styles = select_styles(use_case or industry, data["styles"])
    
    style_names = [s.get("name", "") for s in selected_styles]
    animation_ids = select_animations(style_names, data["animations"])
    selected_animations = [a for a in data["animations"] if a["id"] in animation_ids]

    industry_data = next(
        (i for i in data["industries"] if industry.lower() in i.get("id", "").lower() or industry.lower() in i.get("name", "").lower()),
        data["industries"][0]
    )

    design_system = {
        "meta": {
            "project_name": project_name,
            "industry": industry,
            "generated_at": "2026-04-03"
        },
        "colors": {
            "primary": selected_palettes[0] if selected_palettes else {},
            "secondary": selected_palettes[1] if len(selected_palettes) > 1 else {},
            "accent": selected_palettes[2] if len(selected_palettes) > 2 else {}
        },
        "typography": {
            "heading": selected_typography[0] if selected_typography else {},
            "body": selected_typography[1] if len(selected_typography) > 1 else {}
        },
        "styles": selected_styles,
        "animations": selected_animations,
        "industry_reasoning": industry_data,
        "recommended_tools": random.sample(data["tools"], 3),
        "trends": [t for t in data["trends"] if t["timeline"] == "now"][:3]
    }

    return design_system


def main():
    parser = argparse.ArgumentParser(description="Generate design systems")
    parser.add_argument("--industry", required=True, help="Industry name")
    parser.add_argument("--project", required=True, help="Project name")
    parser.add_argument("--style", help="Specific style preference")
    parser.add_argument("--use-case", help="Use case description")
    parser.add_argument("--output", "-o", help="Output JSON file")

    args = parser.parse_args()

    ds = generate_design_system(args.industry, args.project, args.style, args.use_case)

    if args.output:
        with open(args.output, "w") as f:
            json.dump(ds, f, indent=2)
        print(f"Design system saved to {args.output}")
    else:
        print(json.dumps(ds, indent=2))


if __name__ == "__main__":
    main()