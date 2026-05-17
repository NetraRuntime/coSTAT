from costat.pipeline.effects import cohens_d, cramers_v


def test_effect_size_helpers_return_float() -> None:
    assert isinstance(cohens_d([1, 2, 3], [3, 4, 5]), float)
    assert isinstance(cramers_v([[10, 5], [4, 11]]), float)