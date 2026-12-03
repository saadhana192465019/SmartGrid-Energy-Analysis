
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Smart Grid Energy Analysis",
    page_icon="⚡",
    layout="wide"
)

# Dashboard title
st.title("⚡ Smart Grid Energy Consumption Analysis")

st.subheader(
    "High-Accuracy Evaluation of Energy Consumption Using Romberg Integration"
)

st.write(
    "This dashboard analyses residential smart meter energy data "
    "and compares measured energy with Trapezoidal and Romberg integration."
)

st.divider()

try:
    # Load project datasets
    df = pd.read_csv("results/multiple_interval_comparison.csv")

    energy_df = pd.read_csv("data/romberg_ready_data.csv")
    energy_df["Timestamp"] = pd.to_datetime(energy_df["Timestamp"])

    st.success("Energy comparison and residential data loaded successfully!")

    # Professional sidebar
    st.sidebar.title("⚡ Smart Grid Analysis")
    st.sidebar.write("Project Information")
    st.sidebar.markdown("---")

    st.sidebar.write("**Project Title:**")
    st.sidebar.write(
        "High-Accuracy Evaluation of Energy Consumption "
        "of a Smart Grid Using Romberg Integration"
    )

    st.sidebar.markdown("---")
    st.sidebar.write("**Dataset:** Residential Smart Meter Data")
    st.sidebar.write("**Household:** MAC000714")
    st.sidebar.write("**Numerical Method:** Romberg Integration")
    st.sidebar.write("**Comparison Method:** Trapezoidal Rule")

    st.sidebar.markdown("---")
    st.sidebar.success("Project Dashboard Active")

    # Sidebar Navigation
    st.sidebar.markdown("---")
    st.sidebar.subheader("Dashboard Navigation")

    st.sidebar.markdown(
        """
        - [Dataset Overview](#residential-smart-meter-dataset-overview)
        - [Power Consumption Analysis](#interactive-power-consumption-analysis)
        - [Integration Summary](#overall-integration-summary)
        - [Project Results](#project-results-and-findings)
        - [Interval Comparison](#multiple-interval-comparison)
        - [Individual Interval Analysis](#individual-interval-analysis)
        - [Energy Comparison](#energy-consumption-comparison)
        - [Error Comparison](#integration-error-comparison)
        - [Power Profile](#residential-energy-power-profile)
        - [Romberg Convergence](#romberg-integration-convergence-analysis)
        - [Project Conclusion](#final-project-conclusion)
        """
    )


    # Dataset overview
    st.header("Residential Smart Meter Dataset Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Household ID", "MAC000714")

    with col2:
        st.metric("Total Readings", f"{len(energy_df):,}")

    with col3:
        st.metric(
            "Total Energy",
            f"{energy_df['Energy_kWh'].sum():.2f} kWh"
        )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Average Power",
            f"{energy_df['Power_kW'].mean():.4f} kW"
        )

    with col2:
        st.metric(
            "Start Date",
            energy_df["Timestamp"].min().strftime("%d-%m-%Y")
        )

    with col3:
        st.metric(
            "End Date",
            energy_df["Timestamp"].max().strftime("%d-%m-%Y")
        )

    # Interactive date range filter
    st.divider()
    st.header("Interactive Power Consumption Analysis")

    min_date = energy_df["Timestamp"].min().date()
    max_date = energy_df["Timestamp"].max().date()

    selected_dates = st.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if len(selected_dates) == 2:
        start_date, end_date = selected_dates

        filtered_data = energy_df[
            (energy_df["Timestamp"].dt.date >= start_date) &
            (energy_df["Timestamp"].dt.date <= end_date)
        ]

        if not filtered_data.empty:
            st.subheader("Selected Period Power Consumption")

            power_chart = filtered_data.set_index("Timestamp")[["Power_kW"]]
            st.line_chart(power_chart)

            st.metric(
                "Energy During Selected Period",
                f"{filtered_data['Energy_kWh'].sum():.4f} kWh"
            )
        else:
            st.warning("No readings available for this date range.")

    st.divider()

    # Overall integration summary
    st.header("Overall Integration Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Intervals Analysed", len(df))

    with col2:
        st.metric(
            "Average Trapezoidal Difference",
            f"{df['Trapezoidal_Error_Percent'].mean():.4f}%"
        )

    with col3:
        st.metric(
            "Average Romberg Difference",
            f"{df['Romberg_Error_Percent'].mean():.4f}%"
        )

    # Project results and findings
    st.divider()
    st.header("Project Results and Findings")

    avg_trapezoidal = df["Trapezoidal_Error_Percent"].mean()
    avg_romberg = df["Romberg_Error_Percent"].mean()

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Average Trapezoidal Difference",
            f"{avg_trapezoidal:.4f}%"
        )

    with col2:
        st.metric(
            "Average Romberg Difference",
            f"{avg_romberg:.4f}%"
        )

    st.subheader("Analysis of Results")

    if avg_trapezoidal < avg_romberg:
        st.write(
            "The Trapezoidal method showed a smaller average "
            "percentage difference from measured energy across "
            "the five selected intervals."
        )
    else:
        st.write(
            "The Romberg method showed a smaller average "
            "percentage difference from measured energy across "
            "the five selected intervals."
        )

    st.write(
        "Romberg Integration uses successive numerical estimates "
        "and Richardson extrapolation to evaluate energy consumption."
    )

    st.write(
        "The results show that the performance of numerical "
        "integration methods can vary depending on the selected data interval."
    )

    st.warning(
        "These findings apply to the five selected intervals only. "
        "They do not establish that one method is universally more accurate."
    )

    # Multiple interval comparison
    st.divider()
    st.header("Multiple Interval Comparison")

    st.dataframe(df, width="stretch")

    # CSV download
    st.download_button(
        label="Download CSV Report",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="multiple_interval_comparison.csv",
        mime="text/csv"
    )

    # PDF download
    with open(
        "results/Smart_Grid_Energy_Analysis_Report.pdf", "rb"
    ) as pdf_file:
        st.download_button(
            label="Download PDF Report",
            data=pdf_file,
            file_name="Smart_Grid_Energy_Analysis_Report.pdf",
            mime="application/pdf"
        )

    # Individual interval analysis
    st.divider()
    st.header("Individual Interval Analysis")

    selected_interval = st.selectbox(
        "Select an Interval",
        df["Interval"].tolist()
    )

    selected_data = df[df["Interval"] == selected_interval].iloc[0]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Measured Energy",
            f"{selected_data['Measured_kWh']:.4f} kWh"
        )

    with col2:
        st.metric(
            "Trapezoidal Energy",
            f"{selected_data['Trapezoidal_kWh']:.4f} kWh"
        )

    with col3:
        st.metric(
            "Romberg Energy",
            f"{selected_data['Romberg_kWh']:.4f} kWh"
        )

    # Selected interval error analysis
    st.divider()
    st.subheader("Selected Interval Error Analysis")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Trapezoidal Difference",
            f"{selected_data['Trapezoidal_Error_Percent']:.4f}%"
        )

    with col2:
        st.metric(
            "Romberg Difference",
            f"{selected_data['Romberg_Error_Percent']:.4f}%"
        )

    with col3:
        st.metric(
            "Final Diagonal Difference",
            f"{selected_data['Final_Diagonal_Difference_kWh']:.4f} kWh"
        )

    # Energy comparison chart
    st.divider()
    st.header("Energy Consumption Comparison")

    chart_data = df.set_index("Interval")[
        ["Measured_kWh", "Trapezoidal_kWh", "Romberg_kWh"]
    ]

    st.bar_chart(chart_data)

    # Error comparison chart
    st.divider()
    st.header("Integration Error Comparison")

    error_data = df.set_index("Interval")[
        ["Trapezoidal_Error_Percent", "Romberg_Error_Percent"]
    ]

    st.bar_chart(error_data)

    # Residential power profile
    st.divider()
    st.header("Residential Energy Power Profile")

    st.image(
        "results/32hour_power_profile.png",
        caption="32-Hour Residential Energy Consumption Profile",
        width="stretch"
    )

    # Romberg convergence graph
    st.divider()
    st.header("Romberg Integration Convergence Analysis")

    st.image(
        "results/romberg_convergence.png",
        caption="Romberg Integration Estimates at Different Subinterval Levels",
        width="stretch"
    )

    # Final project conclusion
    st.divider()
    st.header("Final Project Conclusion")

    st.write(
        "This project evaluates residential smart meter energy "
        "consumption using Romberg Integration and the Trapezoidal method."
    )

    st.write(
        "The system includes data preprocessing, power consumption "
        "analysis, numerical integration, multiple interval comparison "
        "and interactive visualization."
    )

    st.write(
        f"Across the five selected intervals, the Trapezoidal method "
        f"showed an average difference of {avg_trapezoidal:.4f}%, "
        f"while Romberg Integration showed an average difference of "
        f"{avg_romberg:.4f}% compared with measured energy."
    )

    st.write(
        "The project demonstrates how numerical methods can be used "
        "to analyse residential energy consumption and compare "
        "different integration techniques."
    )

except FileNotFoundError as e:
    st.error(f"Required project file not found: {e.filename}")
