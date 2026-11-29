import analysis


def test_analysis_functions_exist():
    assert callable(
        analysis.get_numerology_analysis
    )

    assert callable(
        analysis.get_lo_shu_analysis
    )

    assert callable(
        analysis.get_remedies_analysis
    )

    assert callable(
        analysis.get_compatibility_analysis
    )

    assert callable(
        analysis.get_name_numerology_analysis
    )

    assert callable(
        analysis.generate_complete_client_analysis
    )