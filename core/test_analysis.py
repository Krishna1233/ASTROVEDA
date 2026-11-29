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