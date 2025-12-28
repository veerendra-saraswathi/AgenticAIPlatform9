def vendor_knowledge_retriever(state: dict) -> dict:
    """
    Mock enterprise knowledge base lookup.
    """

    vendor = state.get("vendor_name", "UNKNOWN")

    documents = [
        f"{vendor} is listed as a regulated payment processor in APAC.",
        f"{vendor} was involved in a compliance audit in 2022.",
        f"{vendor} operates under ISO 27001 controls."
    ]

    return {
        "documents": documents,
        "source": "enterprise_knowledge_base"
    }
