
from app.processing.document_metadata import extract_document_metadata


sample_text = """
Nimbus Retail - Internal

Refund Policy

Document control
Policy code POL-REF-002.
Version 2.0.
Effective 1 April 2026.

Refund window
Customers may request a refund within 14 days of delivery.
"""

result = extract_document_metadata(sample_text)

print("Extracted metadata:")
print(result)

assert result["version"] == "2.0"
assert result["effective_date"] == "2026-04-01"
assert result["policy_code"] == "POL-REF-002"

print("\nAll tests passed!")
