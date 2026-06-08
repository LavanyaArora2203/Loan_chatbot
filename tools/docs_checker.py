
# tools/document_checker.py


REQUIRED_DOCUMENTS = {
    "salaried": [
        "PAN Card",
        "Aadhaar Card",
        "Salary Slips",
        "Bank Statement",
        "Passport Size Photo"
    ],

    "self-employed": [
        "PAN Card",
        "Aadhaar Card",
        "ITR",
        "Business Proof",
        "Bank Statement"
    ]
}


def check_documents(employment_type, submitted_documents):
    """
    Check missing loan documents.
    """

    employment_type = employment_type.lower()

    required_docs = REQUIRED_DOCUMENTS.get(
        employment_type,
        []
    )

    missing_docs = [
        doc for doc in required_docs
        if doc not in submitted_documents
    ]

    approved = len(missing_docs) == 0

    return {
        "employment_type": employment_type,
        "approved": approved,
        "missing_documents": missing_docs,
        "submitted_documents": submitted_documents
    }


# Example Usage
if __name__ == "__main__":

    result = check_documents(
        employment_type="salaried",
        submitted_documents=[
            "PAN Card",
            "Aadhaar Card",
            "Salary Slips"
        ]
    )

    print(result)
