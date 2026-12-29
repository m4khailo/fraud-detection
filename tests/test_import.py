def test_package_import():
    import fraud_detection

    assert fraud_detection.__name__ == "fraud_detection"
