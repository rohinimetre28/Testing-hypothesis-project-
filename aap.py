import streamlit as st
import math
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

st.set_page_config(
    page_title="Hypothesis Testing Calculator",
    page_icon="📊",
    layout="centered"
)

st.title("📊 Testing of Hypothesis Calculator")
st.write("A simple website for performing a one-sample Z-test.")

st.info(
    "Use this calculator when the population standard deviation (σ) is known "
    "and the sample is suitable for a Z-test."
)

st.header("Enter Sample Details")

with st.form("z_test_form"):
    sample_mean = st.number_input(
        "Sample mean (x̄)", value=72.0, step=0.5, format="%.4f"
    )
    population_mean = st.number_input(
        "Hypothesized population mean (μ₀)", value=70.0, step=0.5, format="%.4f"
    )
    population_sd = st.number_input(
        "Population standard deviation (σ)", min_value=0.0001,
        value=10.0, step=0.5, format="%.4f"
    )
    sample_size = st.number_input(
        "Sample size (n)", min_value=1, value=36, step=1
    )
    significance = st.selectbox(
        "Level of significance (α)", options=[0.10, 0.05, 0.01], index=1,
        format_func=lambda x: f"{x:.2f} ({x*100:.0f}%)"
    )
    alternative = st.selectbox(
        "Alternative hypothesis",
        options=["Two-tailed: μ ≠ μ₀", "Right-tailed: μ > μ₀", "Left-tailed: μ < μ₀"]
    )
    submitted = st.form_submit_button("Calculate Z-Test", type="primary")

if submitted:
    if sample_size <= 0 or population_sd <= 0:
        st.error("Sample size and population standard deviation must be positive.")
    else:
        standard_error = population_sd / math.sqrt(sample_size)
        z_stat = (sample_mean - population_mean) / standard_error

        if alternative == "Two-tailed: μ ≠ μ₀":
            p_value = 2 * norm.sf(abs(z_stat))
            critical_value = norm.ppf(1 - significance / 2)
            reject = abs(z_stat) > critical_value
            h0 = "H₀: μ = μ₀"
            h1 = "H₁: μ ≠ μ₀"
            decision_rule = f"Reject H₀ if |Z| > {critical_value:.4f}"
        elif alternative == "Right-tailed: μ > μ₀":
            p_value = norm.sf(z_stat)
            critical_value = norm.ppf(1 - significance)
            reject = z_stat > critical_value
            h0 = "H₀: μ ≤ μ₀"
            h1 = "H₁: μ > μ₀"
            decision_rule = f"Reject H₀ if Z > {critical_value:.4f}"
        else:
            p_value = norm.cdf(z_stat)
            critical_value = norm.ppf(significance)
            reject = z_stat < critical_value
            h0 = "H₀: μ ≥ μ₀"
            h1 = "H₁: μ < μ₀"
            decision_rule = f"Reject H₀ if Z < {critical_value:.4f}"

        st.header("Result")
        col1, col2 = st.columns(2)
        col1.metric("Z-test statistic", f"{z_stat:.4f}")
        col2.metric("P-value", f"{p_value:.6f}")

        st.write("**Hypotheses**")
        st.write(h0)
        st.write(h1)

        st.write(f"**Standard error:** {standard_error:.4f}")
        st.write(f"**Critical value:** {critical_value:.4f}")
        st.write(f"**Decision rule:** {decision_rule}")
        st.write(f"**Significance level:** α = {significance:.2f}")

        if reject:
            st.error("Decision: Reject the null hypothesis (H₀).")
            st.write(
                "Conclusion: The sample provides statistically significant evidence "
                "in favor of the alternative hypothesis at the selected significance level."
            )
        else:
            st.success("Decision: Do not reject the null hypothesis (H₀).")
            st.write(
                "Conclusion: The sample does not provide sufficient statistical evidence "
                "for the alternative hypothesis at the selected significance level."
            )

        st.subheader("Normal Distribution Graph")
        x = np.linspace(-4, 4, 500)
        y = norm.pdf(x)
        fig, ax = plt.subplots()
        ax.plot(x, y, label="Standard normal curve")
        ax.axvline(z_stat, linestyle="--", label=f"Calculated Z = {z_stat:.2f}")
        ax.axvline(critical_value, linestyle=":", label=f"Critical value = {critical_value:.2f}")
        if alternative == "Two-tailed: μ ≠ μ₀":
            ax.axvline(-critical_value, linestyle=":", label=f"−Critical value = {-critical_value:.2f}")
        ax.set_xlabel("Z value")
        ax.set_ylabel("Probability density")
        ax.set_title("Z-Test: Standard Normal Distribution")
        ax.legend()
        ax.grid(True, alpha=0.3)
        st.pyplot(fig)
        plt.close(fig)

st.divider()
st.subheader("Formula Used")
st.latex(r"Z = \\frac{\\bar{x} - \\mu_0}{\\sigma / \\sqrt{n}}")
st.write("Where x̄ = sample mean, μ₀ = hypothesized mean, σ = population standard deviation, and n = sample size.")

st.caption("Educational project. Interpret results using the assumptions of the Z-test.")
  
