import streamlit as st
import pandas as pd
import numpy as np

# --------------------------------------------------
# Page Config
# --------------------------------------------------
st.set_page_config(page_title="Smart Budget & Expense Tracker", page_icon="💰", layout="centered")

st.title("💰 Smart Budget & Expense Tracker")
st.caption("Developed by Prof.Shalini Velappan, IIM Trichy")

st.divider()

# --------------------------------------------------
# Monthly / Yearly Toggle
# --------------------------------------------------
period = st.radio("Select Budget Period", ["Monthly", "Yearly"], horizontal=True)
multiplier = 1 if period == "Monthly" else 12

# --------------------------------------------------
# Income & Savings Goal
# --------------------------------------------------
income = st.number_input(f"{period} Income (₹)", min_value=0, step=1000)
savings_goal = st.number_input(f"{period} Savings Goal (₹)", min_value=0, step=1000)

st.divider()

# --------------------------------------------------
# Expense Inputs
# --------------------------------------------------
st.subheader("📊 Expenses")

categories = {
    "Housing (Rent / EMI)": 0,
    "Food": 0,
    "Transport": 0,
    "Utilities": 0,
    "Lifestyle & Entertainment": 0,
    "Others": 0
}

for cat in categories:
    categories[cat] = st.number_input(f"{cat} (₹)", min_value=0, step=500)

df = pd.DataFrame({
    "Category": categories.keys(),
    "Amount (₹)": categories.values()
})

total_expenses = df["Amount (₹)"].sum()
savings = income - total_expenses
savings_rate = (savings / income * 100) if income > 0 else 0
expense_ratio = (total_expenses / income * 100) if income > 0 else 0

# --------------------------------------------------
# Summary Metrics
# --------------------------------------------------
st.divider()
st.subheader("📈 Budget Summary")

c1, c2, c3 = st.columns(3)
c1.metric("Income", f"₹{income:,.0f}")
c2.metric("Expenses", f"₹{total_expenses:,.0f}")
c3.metric("Savings", f"₹{savings:,.0f}")

# --------------------------------------------------
# Expense-to-Income Ratio Gauge (Progress Bar)
# --------------------------------------------------
st.subheader("📉 Expense-to-Income Ratio")
st.progress(min(int(expense_ratio), 100))
st.caption(f"You are spending **{expense_ratio:.1f}%** of your income")

# --------------------------------------------------
# Savings Goal Tracker
# --------------------------------------------------
st.subheader("🎯 Savings Goal Tracker")

if savings_goal > 0:
    goal_progress = max(min(savings / savings_goal, 1.0), 0.0)
    st.progress(goal_progress)
    st.caption(f"Progress: ₹{savings:,.0f} / ₹{savings_goal:,.0f}")
else:
    st.info("Set a savings goal to track progress.")

# --------------------------------------------------
# Expense Breakdown
# --------------------------------------------------
st.divider()
st.subheader("🧾 Expense Breakdown")

st.dataframe(df, use_container_width=True)
st.bar_chart(df.set_index("Category"))

# --------------------------------------------------
# AI-like Explanations (Rule-Based)
# --------------------------------------------------
st.divider()
st.subheader("🧠 Smart Budget Insights")

if income == 0:
    st.warning("Enter income to activate insights.")
else:
    # Overall insight
    if savings < 0:
        st.error("⚠️ You are spending more than you earn. This is financially risky.")
    elif savings_rate < 20:
        st.warning("⚠️ Savings are below the recommended level.")
    else:
        st.success("✅ Your savings behavior looks healthy.")

    # Category-level explanations
    st.markdown("**Category Insights:**")
    for _, row in df.iterrows():
        share = (row["Amount (₹)"] / income * 100) if income > 0 else 0

        if row["Category"].startswith("Housing") and share > 30:
            st.write(f"🏠 **{row['Category']}** is high ({share:.1f}%). Ideally, housing should stay within **30%**.")
        elif row["Category"] == "Lifestyle & Entertainment" and share > 20:
            st.write(f"🎉 **{row['Category']}** is consuming a large share ({share:.1f}%). Small cuts here improve savings fast.")
        elif share > 25:
            st.write(f"📌 **{row['Category']}** is relatively high at {share:.1f}% of income.")

# --------------------------------------------------
# 🇮🇳 India-Specific 30–30–20 Benchmark
# --------------------------------------------------
st.divider()
st.subheader("🇮🇳 30–30–20 Rule Check (India)")

needs = df.loc[df["Category"].isin(["Housing (Rent / EMI)", "Food", "Utilities"]), "Amount (₹)"].sum()
wants = df.loc[df["Category"] == "Lifestyle & Entertainment", "Amount (₹)"].sum()
savings_amt = savings

needs_pct = (needs / income * 100) if income > 0 else 0
wants_pct = (wants / income * 100) if income > 0 else 0
savings_pct = savings_rate

st.write(f"**Needs:** {needs_pct:.1f}% (Target ≤ 30%)")
st.write(f"**Wants:** {wants_pct:.1f}% (Target ≤ 30%)")
st.write(f"**Savings:** {savings_pct:.1f}% (Target ≥ 20%)")

# --------------------------------------------------
# CSV Download
# --------------------------------------------------
st.divider()
st.subheader("📤 Download Your Budget")

csv = df.copy()
csv["Period"] = period
csv["Income (₹)"] = income
csv["Savings (₹)"] = savings

st.download_button(
    label="📥 Download Budget as CSV",
    data=csv.to_csv(index=False),
    file_name="budget_summary.csv",
    mime="text/csv"
)

st.caption("Built for learning personal finance | Google Colab + Streamlit")
