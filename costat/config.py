from dataclasses import dataclass
from pathlib import Path

import yaml


@dataclass(slots=True)
class AppConfig:
    alpha: float = 0.05
    power_target: float = 0.80
    explanation_mode: str = "plain_english"
    output_format: str = "markdown"
    normality_test: str = "shapiro_wilk"
    variance_test: str = "levene"
    posthoc_default: str = "tukey_hsd"
    posthoc_correction: str = "holm"
    effect_sizes: bool = True
    bayesian: bool = False
    openrouter_model: str = "anthropic/claude-3.5-sonnet"
    temperature: float = 0.1


def load_config(path: Path = Path("costat_config.yaml")) -> AppConfig:
    data = yaml.safe_load(path.read_text()) or {}
    defaults = data.get("defaults", {})
    llm = data.get("llm", {})
    return AppConfig(
        alpha=defaults.get("alpha", 0.05),
        power_target=defaults.get("power_target", 0.80),
        explanation_mode=defaults.get("explanation_mode", "plain_english"),
        output_format=defaults.get("output_format", "markdown"),
        normality_test=defaults.get("normality_test", "shapiro_wilk"),
        variance_test=defaults.get("variance_test", "levene"),
        posthoc_default=defaults.get("posthoc_default", "tukey_hsd"),
        posthoc_correction=defaults.get("posthoc_correction", "holm"),
        effect_sizes=defaults.get("effect_sizes", True),
        bayesian=defaults.get("bayesian", False),
        openrouter_model=llm.get("model", "anthropic/claude-3.5-sonnet"),
        temperature=llm.get("temperature", 0.1),
    )