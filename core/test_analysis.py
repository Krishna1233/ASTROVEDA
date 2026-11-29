import analysis


def test_analysis_functions_exist():

    required_functions = [
        "get_numerology_analysis",
        "get_lo_shu_analysis",
        "get_remedies_analysis",
        "get_compatibility_analysis",
        "get_name_numerology_analysis",
        "generate_complete_client_analysis"
    ]

    for function_name in required_functions:
        assert hasattr(analysis, function_name), (
            f"Function missing: {function_name}"
        )

        assert callable(
            getattr(analysis, function_name)
        )


def test_analysis_imports_successfully():
    assert analysis is not None

def test_mulank_calculation():
    result = analysis.calculate_mulank(15)
    assert result == 6


def test_bhagyank_calculation():
    result = analysis.calculate_bhagyank(15, 8, 1990)
    assert result in (6, 33)


def test_lo_shu_calculation():
    result = analysis.get_lo_shu_analysis(
        15, 8, 1990
    )

    assert "analysis" in result
    assert "report" in result
    assert "summary" in result

    assert result["analysis"]["birth_date"] == "15-08-1990"


def test_lo_shu_missing_numbers():
    result = analysis.get_lo_shu_analysis(
        15, 8, 1990
    )

    missing = result["summary"]["missing_numbers"]

    assert missing == [2, 3, 4, 6, 7]