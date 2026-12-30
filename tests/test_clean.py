
from app.processing.clean import clean_text


def test_clean_text():

    sample_text = """
    
    
       Refund     Policy


    Customers    may request a refund.
    
    within 14 days of delivery.


    """

    cleaned = clean_text(sample_text)

    print("Original text:")
    print(repr(sample_text))

    print("\nCleaned text:")
    print(repr(cleaned))

    print("\nReadable output:")
    print(cleaned)

    # Verify cleaning behaviour.
    assert "Refund Policy" in cleaned
    assert "Customers may request a refund." in cleaned
    assert "\x00" not in cleaned
    assert "\n\n\n" not in cleaned

    print("\nText cleaning test passed!")


if __name__ == "__main__":
    test_clean_text()
