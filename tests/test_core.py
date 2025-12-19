from main import parse_num, format_brl


def test_parse_num_virgula():
    assert parse_num(\"1,5\") == 1.5


def test_parse_num_ponto():
    assert parse_num(\"1.5\") == 1.5


def test_parse_num_milhar_br():
    assert parse_num(\"1.234,56\") == 1234.56


def test_format_brl():
    assert format_brl(10).startswith(\"R$ \")
