
import streamlit as st

# RENTAL REAL ESTATE CALCULATOR
# MAXD 5213 - Special Topics in Applied Data Science

# Application title
st.set_page_config(page_title="Rental Real Estate Calculator",
                   layout="wide")

st.title("Rental Real Estate Calculator")

# INPUT SECTION

# Create two columns for inputs and outputs
col1, col2 = st.columns(2)

with col1:
    st.subheader("Property Information")

    # House price
    house_price = st.slider(
        "House Price ($)",
        min_value=200000,
        max_value=2000000,
        value=500000,
        step=10000
    )

    # Monthly rental income
    monthly_rent = st.slider(
        "Monthly Rent ($)",
        min_value=1000,
        max_value=10000,
        value=3000,
        step=100
    )

    # Down payment cannot exceed house price
    down_payment = st.slider(
        "Down Payment ($)",
        min_value=40000,
        max_value=min(400000, house_price),
        value=min(100000, house_price),
        step=10000
    )

    # Loan duration
    loan_term = st.slider(
        "Loan Term in Years",
        min_value=1,
        max_value=30,
        value=30
    )

    # Annual bank interest rate
    annual_interest = st.slider(
        "Annual Interest (%)",
        min_value=0.0,
        max_value=10.0,
        value=5.0,
        step=0.1
    )

    # Monthly property taxes
    monthly_taxes = st.slider(
        "Monthly Taxes ($)",
        min_value=0,
        max_value=1000,
        value=250,
        step=10
    )

# CALCULATION SECTION

# Calculate the loan principal
principal = house_price - down_payment

# Calculate down payment percentage
down_payment_percentage = (
    down_payment / house_price
) * 100

# Calculate monthly rent-to-value ratio
monthly_rent_to_value = (
    monthly_rent / house_price
) * 100

# Calculate annual gross rental income
annual_gross_rental = monthly_rent * 12

# Calculate monthly mortgage payment
monthly_rate = (annual_interest / 100) / 12
number_of_payments = loan_term * 12

if monthly_rate == 0:
    monthly_mortgage = principal / number_of_payments
else:
    monthly_mortgage = (
        principal * monthly_rate
        / (1 - (1 + monthly_rate) ** (-number_of_payments))
    )

# Calculate annual profit after mortgage and taxes
annual_profit = annual_gross_rental - (
    (monthly_mortgage + monthly_taxes) * 12
)

# OUTPUT SECTION

with col2:
    st.subheader("Rental Property Results")

    st.write(f"**House Price:** ${house_price:,.2f}")

    st.write(
        f"**Down Payment:** "
        f"({down_payment_percentage:.2f}%) "
        f"${down_payment:,.2f}"
    )

    st.write(
        f"**Principle:** "
        f"${principal:,.2f} "
        f"({100 - down_payment_percentage:.2f}%)"
    )

    st.write(
        f"**Monthly Mortgage:** "
        f"${monthly_mortgage:,.2f}"
    )

    st.write(
        f"**Monthly Rent-to-Value:** "
        f"{monthly_rent_to_value:.2f}%"
    )

    st.write(
        f"**Annual Gross Rental:** "
        f"${annual_gross_rental:,.2f}"
    )

    st.write(
        f"**Annual Profit:** "
        f"${annual_profit:,.2f}"
    )

