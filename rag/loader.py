import json
import pandas as pd


def load_loan_products():

    with open(
        "database/loan_products.json",
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def load_policies():

    with open(
        "database/policies.json",
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def load_negotiation_rules():

    with open(
        "database/negotiation_rules.json",
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def load_customer_profiles():

    return pd.read_csv(
        "database/customer_profiles.csv"
    )