from pathlib import Path

from costat.config import load_config


def test_load_config_reads_defaults(tmp_path: Path) -> None:
    config_path = tmp_path / "costat_config.yaml"
    config_path.write_text(
        """
defaults:
  alpha: 0.01
  power_target: 0.9
llm:
  model: openai/gpt-4.1-mini
""".strip()
    )

    config = load_config(config_path)

    assert config.alpha == 0.01
    assert config.power_target == 0.9
    assert config.openrouter_model == "openai/gpt-4.1-mini"