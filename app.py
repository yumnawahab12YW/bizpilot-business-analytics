
import streamlit as st
import pandas as pd
import math

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------

st.set_page_config(
    page_title="BizPilot | Business Analytics",
    page_icon="📊",
    layout="wide"
)

# -----------------------------
# CUSTOM DESIGN
# -----------------------------

st.markdown("""
<style>
    .main {
        background-color: #F7F9FC;
    }

    h1 {
        color: #17365D;
    }

    .subtitle {
        color: #64748B;
        font-size: 17px;
    }

    div[data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #E2E8F0;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------
# HEADER
# -----------------------------

st.title("📊 BizPilot")
st.markdown(
    '<p class="subtitle">Your simple business '
    'intelligence and financial analysis assistant.</p>',
    unsafe_allow_html=True
)

st.divider()

st.subheader("Business Information")

st.write(
    "Enter your monthly business figures below "
    "to generate a financial performance report."
)

# -----------------------------
# INPUT SECTION
# -----------------------------

col1, col2 = st.columns(2)

with col1:
    units_sold = st.number_input(
        "Number of products sold",
        min_value=0,
        value=100,
        step=1
    )

    selling_price = st.number_input(
        "Selling price per product (₹)",
        min_value=0.0,
        value=500.0,
        step=10.0
    )

with col2:
    fixed_costs = st.number_input(
        "Monthly fixed expenses (₹)",
        min_value=0.0,
        value=10000.0,
        step=500.0
    )

    variable_cost = st.number_input(
        "Cost of producing/buying each product (₹)",
        min_value=0.0,
        value=200.0,
        step=10.0
    )

st.divider()

# -----------------------------
# FINANCIAL CALCULATIONS
# -----------------------------

revenue = units_sold * selling_price

total_variable_cost = units_sold * variable_cost

total_expenses = fixed_costs + total_variable_cost

profit = revenue - total_expenses

if revenue > 0:
    profit_margin = (profit / revenue) * 100
else:
    profit_margin = 0

contribution_per_unit = selling_price - variable_cost

# -----------------------------
# BREAK-EVEN CALCULATION
# -----------------------------

if contribution_per_unit > 0:
    break_even_units = math.ceil(
        fixed_costs / contribution_per_unit
    )
else:
    break_even_units = None

# -----------------------------
# FINANCIAL OVERVIEW
# -----------------------------

st.subheader("Your Financial Overview")

c1, c2, c3 = st.columns(3)

c1.metric(
    "Total Revenue",
    f"₹{revenue:,.2f}"
)

c2.metric(
    "Total Expenses",
    f"₹{total_expenses:,.2f}"
)

c3.metric(
    "Net Profit / Loss",
    f"₹{profit:,.2f}",
    delta=f"{profit_margin:.1f}% margin"
)

st.divider()

# -----------------------------
# PROFITABILITY ANALYSIS
# -----------------------------

st.subheader("Profitability Analysis")

c4, c5 = st.columns(2)

c4.metric(
    "Profit Margin",
    f"{profit_margin:.2f}%"
)

if break_even_units is not None:
    c5.metric(
        "Break-even Quantity",
        f"{break_even_units:,} units"
    )
else:
    c5.metric(
        "Break-even Quantity",
        "Not achievable"
    )

# -----------------------------
# BUSINESS INSIGHTS
# -----------------------------

st.divider()

st.subheader("💡 Business Insights")

if profit > 0:
    st.success(
        "Your business is currently generating "
        "a profit based on the figures entered."
    )
elif profit < 0:
    st.warning(
        "Your business is currently showing a loss. "
        "Review your expenses, pricing and sales."
    )
else:
    st.info(
        "Your business is currently at the "
        "break-even point."
    )

if contribution_per_unit <= 0:
    st.error(
        "Your selling price does not exceed the "
        "variable cost per product. Review your pricing."
    )
elif break_even_units is not None:
    if units_sold >= break_even_units:
        st.success(
            "Your sales volume has reached or exceeded "
            "the calculated break-even quantity."
        )
    else:
        st.info(
            f"You need approximately "
            f"{break_even_units - units_sold} more units "
            "to reach break-even."
        )

# -----------------------------
# FINANCIAL CHART
# -----------------------------

st.divider()

st.subheader("Financial Performance Chart")

chart_data = pd.DataFrame({
    "Amount (₹)": {
        "Revenue": revenue,
        "Fixed Expenses": fixed_costs,
        "Variable Expenses": total_variable_cost,
        "Profit / Loss": profit
    }
})

st.bar_chart(chart_data)

# -----------------------------
# BUSINESS SUMMARY
# -----------------------------

st.divider()

st.subheader("Business Summary")

summary = pd.DataFrame({
    "Financial Indicator": [
        "Units Sold",
        "Selling Price per Unit",
        "Revenue",
        "Fixed Expenses",
        "Variable Expenses",
        "Total Expenses",
        "Profit / Loss",
        "Profit Margin"
    ],
    "Value": [
        f"{units_sold:,}",
        f"₹{selling_price:,.2f}",
        f"₹{revenue:,.2f}",
        f"₹{fixed_costs:,.2f}",
        f"₹{total_variable_cost:,.2f}",
        f"₹{total_expenses:,.2f}",
        f"₹{profit:,.2f}",
        f"{profit_margin:.2f}%"
    ]
})

st.dataframe(
    summary,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "BizPilot is an educational financial analysis tool. "
    "Results depend on the accuracy of the figures entered "
    "and do not constitute professional financial advice."
)

st.caption("Developed as an independent technology project.")
