import pandas as pd


def load_datasets():

    donations = pd.read_csv("data/political_donations.csv")
    contracts = pd.read_csv("data/government_contracts.csv")
    policies = pd.read_csv("data/policy_changes.csv")

    return donations, contracts, policies


def convert_dates(donations, contracts, policies):

    donations["donation_date"] = pd.to_datetime(donations["donation_date"])
    contracts["contract_date"] = pd.to_datetime(contracts["contract_date"])
    policies["policy_date"] = pd.to_datetime(policies["policy_date"])

    return donations, contracts, policies