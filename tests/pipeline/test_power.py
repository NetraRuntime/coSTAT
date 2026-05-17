from costat.pipeline.power import posthoc_power_two_sample_t, sample_size_two_sample_t


def test_power_helpers_return_numeric_values() -> None:
    assert sample_size_two_sample_t(effect_size=0.5, alpha=0.05, power=0.8) > 0
    assert posthoc_power_two_sample_t(effect_size=0.5, alpha=0.05, n_per_group=20) > 0