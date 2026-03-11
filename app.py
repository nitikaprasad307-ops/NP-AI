import streamlit as st

st.set_page_config(page_title="AI Investment Risk Advisor", layout="centered")

st.title("AI Risk-Based Investment Advisor")

st.write(
"This fintech app analyzes your financial profile and behavioral risk tolerance "
"to recommend suitable investment options."
)

# -------------------------
# USER FINANCIAL DETAILS
# -------------------------

st.header("Basic Financial Information")

age = st.number_input("Age", min_value=18, max_value=70)

income = st.number_input("Monthly Income (₹)", min_value=0)

savings = st.number_input("Monthly Savings (₹)", min_value=0)

# -------------------------
# BEHAVIORAL QUESTIONS
# -------------------------

st.header("Behavioral Risk Assessment")

q1 = st.selectbox(
"If your investment loses 15% in one month, what would you do?",
[
"Sell immediately to avoid further losses",
"Wait and watch the market",
"Invest more because prices are lower"
]
)

q2 = st.selectbox(
"What is your main investment goal?",
[
"Protect my capital",
"Balanced growth",
"Maximize long-term returns"
]
)

q3 = st.selectbox(
"How long can you stay invested without withdrawing money?",
[
"Less than 2 years",
"3–5 years",
"More than 5 years"
]
)

q4 = st.selectbox(
"How do you feel about market volatility?",
[
"I prefer stable investments",
"I can tolerate moderate fluctuations",
"I am comfortable with high volatility"
]
)

q5 = st.selectbox(
"What percentage of your savings are you willing to risk for higher returns?",
[
"Less than 10%",
"10–30%",
"More than 30%"
]
)

# -------------------------
# RISK ANALYSIS
# -------------------------

if st.button("Analyze My Risk Profile"):

    risk_score = 0

    # Question 1
    if q1 == "Sell immediately to avoid further losses":
        risk_score += 1
    elif q1 == "Wait and watch the market":
        risk_score += 2
    else:
        risk_score += 3

    # Question 2
    if q2 == "Protect my capital":
        risk_score += 1
    elif q2 == "Balanced growth":
        risk_score += 2
    else:
        risk_score += 3

    # Question 3
    if q3 == "Less than 2 years":
        risk_score += 1
    elif q3 == "3–5 years":
        risk_score += 2
    else:
        risk_score += 3

    # Question 4
    if q4 == "I prefer stable investments":
        risk_score += 1
    elif q4 == "I can tolerate moderate fluctuations":
        risk_score += 2
    else:
        risk_score += 3

    # Question 5
    if q5 == "Less than 10%":
        risk_score += 1
    elif q5 == "10–30%":
        risk_score += 2
    else:
        risk_score += 3

    # -------------------------
    # INVESTOR TYPE
    # -------------------------

    if risk_score <= 7:

        investor_type = "Low Risk Investor"

        recommendations = [
            "Fixed Deposits",
            "Government Bonds",
            "Public Provident Fund (PPF)",
            "Debt Mutual Funds"
        ]

    elif risk_score <= 11:

        investor_type = "Moderate Risk Investor"

        recommendations = [
            "Index Mutual Funds",
            "Hybrid Mutual Funds",
            "Exchange Traded Funds (ETFs)",
            "Balanced Advantage Funds"
        ]

    else:

        investor_type = "High Risk Investor"

        recommendations = [
            "Stocks",
            "Equity Mutual Funds",
            "Sectoral Funds",
            "Startup / Venture Investments"
        ]

    st.subheader("Your Risk Profile")

    st.success(investor_type)

    st.subheader("Recommended Investment Options")

    for r in recommendations:
        st.write("•", r)

    # -------------------------
    # FUTURE VALUE ESTIMATION
    # -------------------------

    future_value = savings * 12 * 10

    st.subheader("Estimated Investment Value After 10 Years")

    st.write(f"₹ {future_value:,}")
