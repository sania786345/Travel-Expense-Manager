
import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
import io

from sklearn.linear_model import LinearRegression

from database import (
    add_expense,
    fetch_expenses,
    update_expense,
    delete_expense,
    get_total_expenses,
    save_monthly_budget,
    get_monthly_budget
)


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Travel Expense Manager",
    page_icon="✈️",
    layout="wide"
)


# =====================================
# APPLICATION TITLE
# =====================================

st.title("✈️ Travel Expense Manager")
st.caption("Manage, Track and Analyze Your Travel Expenses")
st.divider()


# =====================================
# SIDEBAR NAVIGATION
# =====================================

st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Select a Page",
    [
        "Dashboard",
        "Add Expense",
        "View Expenses",
        "Update Expense",
        "Delete Expense",
        "Reports",
        "Budget Prediction",
        "Budget Tracker"
    ]
)


# =====================================
# DASHBOARD
# =====================================

if menu == "Dashboard":

    st.subheader("📊 Expense Dashboard")

    df = fetch_expenses()

    if not df.empty:

        total = df["amount"].sum()
        count = len(df)
        destinations = df["destination"].nunique()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Expenses", f"₹ {total:,.2f}")
        col2.metric("Total Transactions", count)
        col3.metric("Destinations", destinations)

        st.divider()

        st.subheader("Category-wise Expenses")

        category_data = (
            df.groupby("category")["amount"]
            .sum()
            .reset_index()
        )

        st.bar_chart(
            category_data,
            x="category",
            y="amount"
        )

        st.subheader("Recent Expenses")

        st.dataframe(
            df.head(10),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No expenses available. Please add expenses.")


# =====================================
# ADD EXPENSE
# =====================================

elif menu == "Add Expense":

    st.subheader("➕ Add New Travel Expense")

    with st.form("expense_form"):

        travel_date = st.date_input("Travel Date")

        destination = st.text_input("Destination")

        category = st.selectbox(
            "Category",
            [
                "Food",
                "Hotel",
                "Transport",
                "Shopping",
                "Tickets",
                "Other"
            ]
        )

        amount = st.number_input(
            "Amount (₹)",
            min_value=0.01,
            step=100.0
        )

        payment_method = st.selectbox(
            "Payment Method",
            ["Cash", "UPI", "Card", "Net Banking"]
        )

        description = st.text_area("Description")

        submit = st.form_submit_button("Add Expense")

        if submit:

            if not destination.strip():
                st.error("Please enter destination.")

            else:

                result = add_expense(
                    travel_date,
                    destination,
                    category,
                    amount,
                    payment_method,
                    description
                )

                if result:
                    st.success("Expense Added Successfully!")
                    st.rerun()

                else:
                    st.error("Unable to add expense. Check database connection.")


# =====================================
# VIEW AND FILTER EXPENSES
# =====================================

elif menu == "View Expenses":

    st.subheader("📋 View and Filter Expenses")

    df = fetch_expenses()

    if not df.empty:

        df["travel_date"] = pd.to_datetime(df["travel_date"])

        destinations = ["All"] + sorted(
            df["destination"].dropna().unique().tolist()
        )

        selected_destination = st.selectbox(
            "Select Destination",
            destinations
        )

        categories = ["All"] + sorted(
            df["category"].dropna().unique().tolist()
        )

        selected_category = st.selectbox(
            "Select Category",
            categories
        )

        min_date = df["travel_date"].min().date()
        max_date = df["travel_date"].max().date()

        start_date = st.date_input(
            "Start Date",
            value=min_date
        )

        end_date = st.date_input(
            "End Date",
            value=max_date
        )

        filtered_df = df.copy()

        if selected_destination != "All":
            filtered_df = filtered_df[
                filtered_df["destination"] == selected_destination
            ]

        if selected_category != "All":
            filtered_df = filtered_df[
                filtered_df["category"] == selected_category
            ]

        if start_date > end_date:

            st.error("Start date cannot be after end date.")

        else:

            filtered_df = filtered_df[
                (filtered_df["travel_date"].dt.date >= start_date) &
                (filtered_df["travel_date"].dt.date <= end_date)
            ]

            st.metric(
                "Filtered Total Expenses",
                f"₹ {filtered_df['amount'].sum():,.2f}"
            )

            st.dataframe(
                filtered_df,
                use_container_width=True,
                hide_index=True
            )

            st.write("Total Records:", len(filtered_df))

    else:
        st.info("No expense records available.")


# =====================================
# UPDATE EXPENSE
# =====================================

elif menu == "Update Expense":

    st.subheader("✏️ Update Travel Expense")

    df = fetch_expenses()

    if not df.empty:

        expense_id = st.selectbox(
            "Select Expense ID",
            df["expense_id"].tolist()
        )

        selected = df[
            df["expense_id"] == expense_id
        ].iloc[0]

        with st.form("update_expense_form"):

            travel_date = st.date_input(
                "Travel Date",
                value=pd.to_datetime(selected["travel_date"]).date()
            )

            destination = st.text_input(
                "Destination",
                value=str(selected["destination"])
            )

            categories = [
                "Food",
                "Hotel",
                "Transport",
                "Shopping",
                "Tickets",
                "Other"
            ]

            current_category = str(selected["category"])

            if current_category not in categories:
                categories.append(current_category)

            category = st.selectbox(
                "Category",
                categories,
                index=categories.index(current_category)
            )

            amount = st.number_input(
                "Amount (₹)",
                min_value=0.01,
                value=float(selected["amount"]),
                step=100.0
            )

            payment_methods = [
                "Cash",
                "UPI",
                "Card",
                "Net Banking"
            ]

            current_payment = str(selected["payment_method"])

            if current_payment not in payment_methods:
                payment_methods.append(current_payment)

            payment_method = st.selectbox(
                "Payment Method",
                payment_methods,
                index=payment_methods.index(current_payment)
            )

            description = st.text_area(
                "Description",
                value=str(selected["description"])
                if pd.notna(selected["description"]) else ""
            )

            update_button = st.form_submit_button("Update Expense")

            if update_button:

                if not destination.strip():

                    st.error("Please enter destination.")

                else:

                    result = update_expense(
                        expense_id,
                        travel_date,
                        destination,
                        category,
                        amount,
                        payment_method,
                        description
                    )

                    if result:
                        st.success("Expense Updated Successfully!")
                        st.rerun()

                    else:
                        st.error("Unable to update expense.")

    else:
        st.info("No expenses available to update.")


# =====================================
# DELETE EXPENSE
# =====================================

elif menu == "Delete Expense":

    st.subheader("🗑️ Delete Travel Expense")

    df = fetch_expenses()

    if not df.empty:

        expense_id = st.selectbox(
            "Select Expense ID",
            df["expense_id"].tolist()
        )

        selected = df[
            df["expense_id"] == expense_id
        ].iloc[0]

        st.write("Destination:", selected["destination"])
        st.write("Category:", selected["category"])
        st.write("Amount:", f"₹ {selected['amount']:,.2f}")

        confirm = st.checkbox(
            "I confirm that I want to delete this expense."
        )

        if st.button("Delete Expense", type="primary"):

            if confirm:

                result = delete_expense(expense_id)

                if result:
                    st.success("Expense Deleted Successfully!")
                    st.rerun()

                else:
                    st.error("Unable to delete expense.")

            else:
                st.warning("Please confirm before deleting.")

    else:
        st.info("No expenses available.")


# =====================================
# EXPENSE REPORTS
# =====================================

elif menu == "Reports":

    st.subheader("📊 Travel Expense Reports")

    df = fetch_expenses()

    if not df.empty:

        df["travel_date"] = pd.to_datetime(df["travel_date"])

        st.subheader("1. Category-wise Expenses")

        category_data = (
            df.groupby("category")["amount"]
            .sum()
            .reset_index()
        )

        fig1 = px.pie(
            category_data,
            names="category",
            values="amount",
            title="Expenses by Category",
            hole=0.4
        )

        st.plotly_chart(fig1, use_container_width=True)

        st.divider()

        st.subheader("2. Destination-wise Expenses")

        destination_data = (
            df.groupby("destination")["amount"]
            .sum()
            .reset_index()
            .sort_values("amount", ascending=False)
        )

        fig2 = px.bar(
            destination_data,
            x="destination",
            y="amount",
            title="Expenses by Destination",
            text="amount"
        )

        st.plotly_chart(fig2, use_container_width=True)

        st.divider()

        st.subheader("3. Monthly Expense Analysis")

        df["month"] = (
            df["travel_date"].dt.to_period("M").astype(str)
        )

        monthly_data = (
            df.groupby("month")["amount"]
            .sum()
            .reset_index()
        )

        fig3 = px.line(
            monthly_data,
            x="month",
            y="amount",
            markers=True,
            title="Monthly Travel Expenses"
        )

        st.plotly_chart(fig3, use_container_width=True)

        st.divider()

        st.subheader("4. Expense Summary")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Expenses",
            f"₹ {df['amount'].sum():,.2f}"
        )

        col2.metric(
            "Average Expense",
            f"₹ {df['amount'].mean():,.2f}"
        )

        col3.metric(
            "Highest Expense",
            f"₹ {df['amount'].max():,.2f}"
        )

        st.divider()

        st.subheader("5. Download CSV Report")

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download CSV Report",
            data=csv,
            file_name="Travel_Expense_Report.csv",
            mime="text/csv"
        )

        st.divider()

        st.subheader("6. Download Excel Report")

        output = io.BytesIO()

        with pd.ExcelWriter(output, engine="openpyxl") as writer:

            df.to_excel(
                writer,
                index=False,
                sheet_name="Expenses"
            )

        st.download_button(
            label="📊 Download Excel Report",
            data=output.getvalue(),
            file_name="Travel_Expense_Report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    else:
        st.info("No expense records available.")


# =====================================
# BUDGET PREDICTION USING ML
# =====================================

elif menu == "Budget Prediction":

    st.subheader("🤖 Travel Budget Prediction")

    df = fetch_expenses()

    if not df.empty:

        df["travel_date"] = pd.to_datetime(df["travel_date"])
        df["month"] = df["travel_date"].dt.to_period("M")

        monthly_data = (
            df.groupby("month")["amount"]
            .sum()
            .reset_index()
            .sort_values("month")
        )

        monthly_data["month_name"] = monthly_data["month"].astype(str)

        st.write("### Historical Monthly Expenses")

        st.dataframe(
            monthly_data[["month_name", "amount"]],
            use_container_width=True,
            hide_index=True
        )

        if len(monthly_data) >= 2:

            X = np.arange(len(monthly_data)).reshape(-1, 1)
            y = monthly_data["amount"].values

            model = LinearRegression()
            model.fit(X, y)

            next_month_index = np.array([[len(monthly_data)]])

            prediction = model.predict(next_month_index)[0]
            predicted_budget = max(0, prediction)

            next_month = monthly_data["month"].iloc[-1] + 1

            st.divider()

            st.write("### 🎯 Next Month Budget Prediction")

            st.metric(
                label=f"Predicted Budget for {next_month}",
                value=f"₹ {predicted_budget:,.2f}"
            )

            col1, col2 = st.columns(2)

            col1.metric(
                "Average Monthly Expense",
                f"₹ {y.mean():,.2f}"
            )

            col2.metric(
                "Historical Months",
                len(monthly_data)
            )

            chart_data = monthly_data[
                ["month_name", "amount"]
            ].copy()

            chart_data = chart_data.rename(
                columns={
                    "month_name": "Month",
                    "amount": "Expense"
                }
            )

            predicted_row = pd.DataFrame({
                "Month": [str(next_month)],
                "Expense": [predicted_budget]
            })

            chart_data = pd.concat(
                [chart_data, predicted_row],
                ignore_index=True
            )

            st.line_chart(chart_data.set_index("Month"))

            st.success(
                f"Estimated travel budget for {next_month}: "
                f"₹ {predicted_budget:,.2f}"
            )

            st.caption(
                "This is an estimated prediction based on "
                "historical monthly spending. More historical "
                "data may improve prediction quality."
            )

        else:

            st.warning(
                "At least 2 different months of expense "
                "data are required for prediction."
            )

    else:
        st.info("Please add travel expenses first.")


# =====================================
# MONTHLY BUDGET TRACKER WITH MYSQL
# =====================================

elif menu == "Budget Tracker":

    st.subheader("💰 Monthly Budget Tracker")

    df = fetch_expenses()

    if not df.empty:

        df["travel_date"] = pd.to_datetime(df["travel_date"])

        df["month"] = (
            df["travel_date"].dt.to_period("M").astype(str)
        )

        month_options = sorted(df["month"].unique().tolist())

        selected_month = st.selectbox(
            "Select Month",
            month_options,
            index=len(month_options) - 1
        )

        monthly_expenses = df[
            df["month"] == selected_month
        ]

        total_spent = float(
            monthly_expenses["amount"].sum()
        )

        # Get saved budget from MySQL
        saved_budget = get_monthly_budget(selected_month)

        if saved_budget is None:
            default_budget = 10000.0
        else:
            default_budget = saved_budget

        st.write("### Set Your Monthly Budget")

        budget = st.number_input(
            "Monthly Budget (₹)",
            min_value=1.0,
            value=float(default_budget),
            step=500.0,
            key=f"budget_input_{selected_month}"
        )

        if st.button("💾 Save Monthly Budget"):

            result = save_monthly_budget(
                selected_month,
                budget
            )

            if result:
                st.success(
                    f"Budget for {selected_month} saved successfully!"
                )
                st.rerun()

            else:
                st.error(
                    "Unable to save budget. Please check MySQL connection."
                )

        st.divider()

        # Budget calculations
        remaining = budget - total_spent

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Monthly Budget",
            f"₹ {budget:,.2f}"
        )

        col2.metric(
            "Total Spent",
            f"₹ {total_spent:,.2f}"
        )

        col3.metric(
            "Remaining Budget",
            f"₹ {remaining:,.2f}"
        )

        st.divider()

        # Budget usage
        percentage = (total_spent / budget) * 100

        st.write("### Budget Usage")

        st.progress(min(percentage / 100, 1.0))

        st.write(f"{percentage:.1f}% of your budget used")

        if total_spent > budget:

            st.error(
                f"Budget exceeded by ₹ {total_spent - budget:,.2f}!"
            )

        elif total_spent == budget:

            st.warning(
                "You have used your complete monthly budget."
            )

        else:

            st.success(
                f"You have ₹ {remaining:,.2f} remaining."
            )

        st.subheader("Monthly Expense Details")

        st.dataframe(
            monthly_expenses.drop(columns=["month"]),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No expense records available.")
