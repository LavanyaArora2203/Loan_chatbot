from rag.loader import (
    load_loan_products,
    load_policies,
    load_negotiation_rules,
    load_customer_profiles
)

# Load all data
loan_products = load_loan_products()
policies = load_policies()
negotiation_rules = load_negotiation_rules()
customers = load_customer_profiles()


def retrieve(query):

    query = query.lower()

    results = []

    # Search loan products
    for product in loan_products:

        searchable_text = str(product).lower()

        if any(word in searchable_text for word in query.split()):

            results.append({
                "type": "loan_product",
                "data": product
            })

    # Search policies
    for policy in policies:

        searchable_text = str(policy).lower()

        if any(word in searchable_text for word in query.split()):

            results.append({
                "type": "policy",
                "data": policy
            })

    # Search negotiation rules
    for rule in negotiation_rules:

        searchable_text = str(rule).lower()

        if any(word in searchable_text for word in query.split()):

            results.append({
                "type": "negotiation_rule",
                "data": rule
            })

    # Search customer profiles
    for _, row in customers.iterrows():

        searchable_text = str(row).lower()

        if any(word in searchable_text for word in query.split()):

            results.append({
                "type": "customer_profile",
                "data": row.to_dict()
            })

    return results[:10]

