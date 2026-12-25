
from guardrails import validate_context

source = (
    "https://www.tn.gov.in/scheme_list.php?dep_id=Mg=="
)

test_records = [

    # Valid record
    {
        "scheme_id": "TN-002",
        "name": "Production of Foundation and Certified Seeds",
        "source": source
    },

    # Valid record
    {
        "scheme_id": "TN-004",
        "name": "Distribution of Rhizobium Packets - Oilseeds",
        "source": source
    },

    # Invalid: missing scheme name
    {
        "scheme_id": "TEST-001",
        "source": source
    },

    # Invalid: untrusted source
    {
        "scheme_id": "TEST-002",
        "name": "Synthetic Test Scheme",
        "source": "https://example.com"
    },

    # Invalid: duplicate record
    {
        "scheme_id": "TN-002",
        "name": "Production of Foundation and Certified Seeds",
        "source": source
    }
]

valid, rejected = validate_context(test_records)

print("--- CONTEXT GUARDRAIL ---")
print("Total retrieved:", len(test_records))
print("Accepted records:", len(valid))
print("Rejected records:", len(rejected))

print("\n--- ACCEPTED SCHEMES ---")

for record in valid:
    print(record["scheme_id"], "-", record["name"])

print("\n--- REJECTION REASONS ---")

for reason in rejected:
    print(reason)

print("\n--- EVALUATION ---")

expected_ids = ["TN-002", "TN-004"]

expected_rejections = [
    "Missing or invalid required fields",
    "Untrusted source",
    "Duplicate scheme ID"
]

passed = (
    [record["scheme_id"] for record in valid]
    == expected_ids
    and rejected == expected_rejections
)

print("Result:", "PASS" if passed else "FAIL")
print("Paid API calls: 0")
