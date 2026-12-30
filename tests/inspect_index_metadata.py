from app.vector_store.store import load_vector_store


def inspect_refund_metadata():

    index, metadata = load_vector_store()

    print("\nREFUND POLICY METADATA")
    print("=" * 60)

    for item in metadata:

        if item.get("policy_code") == "POL-REF-002":

            print("\nDocument:", item["file_name"])
            print("Policy code:", item.get("policy_code"))
            print("Version:", item.get("version"))
            print("Effective date:", item.get("effective_date"))
            print("Chunk index:", item.get("chunk_index"))

    print("\nTotal vectors:", index.ntotal)


if __name__ == "__main__":
    inspect_refund_metadata()