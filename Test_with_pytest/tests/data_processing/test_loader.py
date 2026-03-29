from code.data_processing.loader import load_data


def test_load_data_splits_lines():
    raw = "alpha\n\n beta \n"
    assert load_data(raw) == ["alpha", "beta"]


def test_load_data_empty():
    assert load_data("") == []
