import streamlit as st
from hybrid_model import HybridRegressor
import pickle
import numpy as np
import pandas as pd
import os

# === Load model and artifacts ===
with open(os.path.join(os.path.dirname(__file__), 'Hybrid_model.pkl'), 'rb') as f:
    model = pickle.load(f)

with open(os.path.join(os.path.dirname(__file__), 'label_encoders.pkl'), 'rb') as f:
    encoders = pickle.load(f)

with open(os.path.join(os.path.dirname(__file__), 'top_10_features.pkl'), 'rb') as f:
    top_10_features = pickle.load(f)

# === Identify categorical features (present in encoders) ===
categorical_features = [col for col in top_10_features if col in encoders]

dropdown_options = {
    feature: list(encoders[feature].inverse_transform(range(len(encoders[feature].classes_))))
    for feature in categorical_features
}

# === Mock/sample data for dashboard sections ===
historical_prices = [
    {"year": 2018, "price": 1000},
    {"year": 2019, "price": 1100},
    {"year": 2020, "price": 950},
    {"year": 2021, "price": 1200},
    {"year": 2022, "price": 1300},
    {"year": 2023, "price": 1250},
]

producers = [
    {"country": "Botswana", "production": 23000, "value": 4000},
    {"country": "DR Congo", "production": 18000, "value": 3200},
    {"country": "Angola", "production": 12000, "value": 2500},
    {"country": "South Africa", "production": 9000, "value": 2000},
    {"country": "Zimbabwe", "production": 4000, "value": 900},
    {"country": "Namibia", "production": 2000, "value": 800},
    {"country": "Lesotho", "production": 1200, "value": 500},
    {"country": "Sierra Leone", "production": 700, "value": 300},
    {"country": "Tanzania", "production": 500, "value": 200},
    {"country": "Central African Republic", "production": 400, "value": 150},
]

consumers = [
    {"country": "USA", "consumption": 5000},
    {"country": "China", "consumption": 3000},
    {"country": "India", "consumption": 2500},
    {"country": "Europe", "consumption": 2000},
]

industry_insights = [
    {"industry": "Jewelry", "use": "Luxury goods, engagement rings"},
    {"industry": "Industrial", "use": "Cutting, grinding, drilling"},
    {"industry": "Technology", "use": "Semiconductors, optics"},
]

volatility_causes = [
    "Political instability in producing countries",
    "Global economic downturns",
    "Synthetic diamond competition",
    "Supply chain disruptions",
    "Changing consumer preferences"
]

challenges = [
    "High cost of extraction",
    "Illicit trade and smuggling",
    "Environmental impact",
    "Price manipulation",
    "Authenticity verification"
]

authenticity_methods = [
    "Laser inscription",
    "Certification (GIA, IGI, etc.)",
    "Blockchain tracking",
    "Spectroscopic analysis"
]

ols_summary = '''
Final Linear Regression Model Summary (Using Stepwise Features):
                           OLS Regression Results                            
==============================================================================
Dep. Variable:              log_price   R-squared:                       0.869
Model:                            OLS   Adj. R-squared:                  0.869
Method:                 Least Squares   F-statistic:                 4.467e+04
Date:                Sat, 19 Jul 2025   Prob (F-statistic):               0.00
Time:                        09:56:37   Log-Likelihood:                -22474.
No. Observations:               53919   AIC:                         4.497e+04
Df Residuals:                   53910   BIC:                         4.505e+04
Df Model:                           8                                         
Covariance Type:            nonrobust                                         
==================================================================================
                 coef    std err          t      P>|t|      [0.025      0.975]
----------------------------------------------------------------------------------
const              6.2616      0.078     80.759      0.000       6.110       6.414
carat              1.9931      0.018    113.129      0.000       1.959       2.028
color             -0.0758      0.001    -77.931      0.000      -0.078      -0.074
clarity            0.0499      0.001     52.942      0.000       0.048       0.052
table             -0.0057      0.001     -7.553      0.000      -0.007      -0.004
depth_pct_calc    -0.3294      0.057     -5.792      0.000      -0.441      -0.218
carat_per_mm3     62.4631     10.040      6.221      0.000      42.784      82.142
volume             0.0006      0.000      5.716      0.000       0.000       0.001
cut                0.0047      0.002      3.011      0.003       0.002       0.008
==============================================================================
Omnibus:                    13528.444   Durbin-Watson:                   0.903
Prob(Omnibus):                  0.000   Jarque-Bera (JB):            89395.207
Skew:                          -1.044   Prob(JB):                         0.00
Kurtosis:                       8.952   Cond. No.                     1.01e+06
==============================================================================
'''

features_list = [
    {"name": "carat", "desc": "Carat weight is the most direct measure of a diamond's size and a primary driver of price. Larger diamonds are rarer and command higher prices."},
    {"name": "color", "desc": "Diamond color (graded D-Z) affects value, with colorless stones being more valuable. Color is a key quality attribute in pricing."},
    {"name": "clarity", "desc": "Clarity measures internal and external flaws. Higher clarity increases value, as flawless diamonds are rare."},
    {"name": "table", "desc": "The table is the largest facet. Its size impacts brilliance and market value, with optimal proportions preferred by buyers."},
    {"name": "depth_pct_calc", "desc": "Depth percentage affects how light travels through the diamond, influencing sparkle and thus price."},
    {"name": "carat_per_mm3", "desc": "Carat per cubic millimeter reflects density and cut quality, impacting perceived value and price."},
    {"name": "volume", "desc": "Volume relates to the diamond's physical size, which, along with carat, influences price."},
    {"name": "cut", "desc": "Cut quality determines brilliance and fire, making it a major economic factor in diamond pricing."},
]

# === Sidebar navigation ===
pages = [
    "Home",
    "Price Prediction",
    "Producers",
    "Industry",
    "Volatility",
    "Authenticity",
    "Features",
    "Results"
]

st.sidebar.title("Diamond Price Dashboard")
page = st.sidebar.radio("Go to", pages)

if page == "Home":
    st.markdown("# Diamond Price Dashboard")
    logo_path = os.path.join(os.path.dirname(__file__), "static", "Logo.jpg")
    if os.path.exists(logo_path):
        st.image(logo_path, width=200)
    else:
        st.warning("Logo image not found.")
    st.markdown("---")
    st.markdown("Welcome to the Diamond Price Dashboard! Use the sidebar to navigate through the app.")

elif page == "Price Prediction":
    st.markdown("# Diamond Price Prediction")
    st.markdown("Enter the diamond features below to predict its price:")
    with st.form("prediction_form"):
        input_data = {}
        for feature in top_10_features:
            if feature in categorical_features:
                value = st.selectbox(f"{feature.capitalize()}", dropdown_options[feature], key=feature)
            else:
                value = st.number_input(f"{feature.capitalize()}", min_value=0.0, format="%f", key=feature)
            input_data[feature] = value
        submitted = st.form_submit_button("Predict Price")
    prediction = None
    if submitted:
        processed = {}
        for feature in top_10_features:
            value = input_data[feature]
            if feature in categorical_features:
                value = encoders[feature].transform([value])[0]
            else:
                value = float(value)
            processed[feature] = value
        input_df = pd.DataFrame([processed])
        log_price = model.predict(input_df)[0]
        price = np.expm1(log_price)
        prediction = round(price, 2)
        st.success(f"Predicted Diamond Price: ${prediction}")

elif page == "Producers":
    st.markdown("# Top African Diamond Producers")
    st.markdown("### Producers Table")
    if producers:
        st.dataframe(pd.DataFrame(producers))
    else:
        st.warning("No producer data available.")
    st.markdown("### Top Consumers Table")
    if consumers:
        st.dataframe(pd.DataFrame(consumers))
    else:
        st.warning("No consumer data available.")

elif page == "Industry":
    st.markdown("# Diamond Industry Insights")
    st.markdown("### Industry Insights")
    if industry_insights:
        for item in industry_insights:
            st.markdown(f"- **{item['industry']}**: {item['use']}")
    else:
        st.warning("No industry insights available.")
    st.markdown("### Key Challenges")
    if challenges:
        for ch in challenges:
            st.markdown(f"- {ch}")
    else:
        st.warning("No challenges data available.")

elif page == "Volatility":
    st.markdown("# Diamond Price Volatility")
    st.markdown("### Causes of Volatility")
    if volatility_causes:
        for cause in volatility_causes:
            st.markdown(f"- {cause}")
    else:
        st.warning("No volatility causes available.")
    st.markdown("### Historical Diamond Prices")
    if historical_prices:
        df_hist = pd.DataFrame(historical_prices)
        st.line_chart(df_hist.set_index('year'))
    else:
        st.warning("No historical price data available.")

elif page == "Authenticity":
    st.markdown("# Diamond Authenticity Methods")
    st.markdown("### Methods to Verify Authenticity")
    if authenticity_methods:
        for method in authenticity_methods:
            st.markdown(f"- {method}")
    else:
        st.warning("No authenticity methods available.")

elif page == "Features":
    st.markdown("# Top Features and OLS Summary")
    st.markdown("### OLS Regression Model Summary")
    st.code(ols_summary)
    st.markdown("### Feature Economic Importance")
    if features_list:
        for feat in features_list:
            st.markdown(f"- **{feat['name']}**: {feat['desc']}")
    else:
        st.warning("No feature list available.")

elif page == "Results":
    st.markdown("# Results")
    st.info("(Results page placeholder)") 