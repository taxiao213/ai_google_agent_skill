import pathlib
import yaml
from google.adk.skills import Skill, Frontmatter, Resources, Script

def load_skill_from_dir(skill_dir: pathlib.Path) -> Skill:
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.exists():
        raise FileNotFoundError(f"SKILL.md not found in {skill_dir}")

    with open(skill_file, "r", encoding="utf-8") as f:
        content = f.read()

    # Parse frontmatter
    if content.startswith("---"):
        parts = content.split("---", 2)
        if len(parts) >= 3:
            frontmatter_yaml = parts[1]
            instructions = parts[2].strip()
        else:
            raise ValueError("Invalid SKILL.md format: missing frontmatter")
    else:
        raise ValueError("Invalid SKILL.md format: must start with ---")

    frontmatter_dict = yaml.safe_load(frontmatter_yaml)
    # Ensure required fields are present; pydantic will validate
    frontmatter = Frontmatter(**frontmatter_dict)

    resources = Resources()
    
    # Load references
    references_dir = skill_dir / "references"
    if references_dir.exists():
        for file_path in references_dir.glob("*"):
            if file_path.is_file():
                # Store relative path or filename as key? 
                # LoadSkillResourceTool expects path relative to assets/references
                # Resources model uses dict[str, str].
                # Usually keys are just filenames if flattened, or relative paths.
                # Let's use filename for now as simple implementation
                resources.references[file_path.name] = file_path.read_text(encoding="utf-8")

    # Load assets
    assets_dir = skill_dir / "assets"
    if assets_dir.exists():
        for file_path in assets_dir.glob("*"):
            if file_path.is_file():
                resources.assets[file_path.name] = file_path.read_text(encoding="utf-8")
    
    # Load scripts 
    scripts_dir = skill_dir / "scripts"
    if scripts_dir.exists():
        for file_path in scripts_dir.glob("*"):
            if file_path.is_file():
                resources.scripts[file_path.name] = Script(src=file_path.read_text(encoding="utf-8"))

    return Skill(
        frontmatter=frontmatter,
        instructions=instructions,
        resources=resources
    )
