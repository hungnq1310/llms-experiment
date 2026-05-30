"""Simple skill loader for vLLM benchmark skills.

Follows LLM Council format with progressive disclosure.
"""
import os
from pathlib import Path
from typing import Optional
import re


class SkillLoader:
    """Load skills from the skills directory."""

    def __init__(self, skills_dir: Optional[Path] = None):
        self.skills_dir = skills_dir or Path(__file__).parent

    def list_skills(self) -> list[str]:
        """List available skill names."""
        skills = []
        for item in self.skills_dir.iterdir():
            if item.is_dir() and not item.name.startswith('_'):
                if (item / "SKILL.md").exists():
                    skills.append(item.name)
        return sorted(skills)

    def load_metadata(self, skill_name: str) -> dict:
        """Load Level 1: YAML frontmatter only (~150 tokens)."""
        skill_file = self.skills_dir / skill_name / "SKILL.md"
        if not skill_file.exists():
            raise FileNotFoundError(f"Skill not found: {skill_name}")

        content = skill_file.read_text()

        # Extract YAML frontmatter
        match = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
        if not match:
            return {}

        return {"frontmatter": match.group(1)}

    def load_full(self, skill_name: str) -> str:
        """Load Level 2: Full SKILL.md content (~500 tokens)."""
        skill_file = self.skills_dir / skill_name / "SKILL.md"
        if not skill_file.exists():
            raise FileNotFoundError(f"Skill not found: {skill_name}")
        return skill_file.read_text()

    def list_resources(self, skill_name: str) -> list[str]:
        """List Level 3: Available reference resources."""
        refs_dir = self.skills_dir / skill_name / "references"
        if not refs_dir.exists():
            return []
        return [f.name for f in refs_dir.iterdir() if f.is_file()]

    def load_resource(self, skill_name: str, resource_name: str) -> str:
        """Load Level 3: Specific reference resource."""
        resource_file = self.skills_dir / skill_name / "references" / resource_name
        if not resource_file.exists():
            raise FileNotFoundError(f"Resource not found: {resource_name}")
        return resource_file.read_text()


# CLI helper
def main():
    """List available skills."""
    loader = SkillLoader()
    skills = loader.list_skills()
    print(f"Available skills ({len(skills)}):")
    for skill in skills:
        print(f"  - {skill}")

    print("\nUse: load_skill('skill-name') to get full content")


if __name__ == "__main__":
    main()
