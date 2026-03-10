import pandas as pd
import os
from utils import load_datasets, convert_dates


def detect_quid_pro_quo():

    # Load datasets
    donations, contracts, policies = load_datasets()

    # Convert date columns
    donations, contracts, policies = convert_dates(
        donations, contracts, policies
    )

    # Merge donations and contracts
    donation_contract = pd.merge(
        donations,
        contracts,
        left_on="donor_company",
        right_on="company",
        how="inner"
    )

    # Calculate time gap
    donation_contract["time_gap_days"] = (
        donation_contract["contract_date"]
        - donation_contract["donation_date"]
    ).dt.days


    # Risk scoring function
    def calculate_risk(row):

        score = 0

        # contract given soon after donation
        if row["time_gap_days"] <= 30:
            score += 40

        # contract value higher than donation
        if row["contract_value_inr"] > row["amount_inr"]:
            score += 30

        # large donation
        if row["amount_inr"] > 50000000:
            score += 30

        return score


    donation_contract["risk_score"] = donation_contract.apply(
        calculate_risk,
        axis=1
    )


    # Risk level classification
    def risk_level(score):

        if score >= 80:
            return "HIGH"

        elif score >= 50:
            return "MEDIUM"

        else:
            return "LOW"


    donation_contract["risk_level"] = donation_contract["risk_score"].apply(
        risk_level
    )


    # Filter suspicious cases
    suspicious_cases = donation_contract[
        donation_contract["risk_score"] >= 50
    ]


    # Clean output columns for dashboard
    result = suspicious_cases[
        [
            "donor_company",
            "party",
            "amount_inr",
            "contract_value_inr",
            "contract_date",
            "risk_score",
            "risk_level"
        ]
    ]


    # Create output folder if not exists
    os.makedirs("output", exist_ok=True)


    # Save result
    result.to_csv(
        "output/suspicious_cases.csv",
        index=False
    )


    print("Detection completed!\n")
    print(result)


if __name__ == "__main__":
    detect_quid_pro_quo()