skill_mapping = {
    "powerbi": "power bi",
    "ml": "machine learning",
    "py": "python",
    "postgres": "postgresql",
    "aws cloud": "aws"
}


def normalize_skill(skill):

    skill = skill.lower().strip()

    return skill_mapping.get(skill, skill)