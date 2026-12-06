
import streamlit as st
import pandas as pd
import plotly.express as px
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Cyber-Physical Security Analytics",
    page_icon="🔐",
    layout="wide"
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data_path = os.path.join(
    BASE_DIR, "dataset", "industrial_security_cleaned.csv"
)

model_path = os.path.join(
    BASE_DIR, "models", "threat_severity_model.pkl"
)

df = pd.read_csv(data_path)
model = joblib.load(model_path)

# --------------------------------------------------
# MODEL PERFORMANCE CALCULATION
# --------------------------------------------------

features = [
    "Network_Traffic_Anomaly",
    "Failed_Login_Attempts",
    "System_Vulnerability_Score",
    "Physical_Security_Breach",
    "Response_Time_Minutes",
    "System_Availability"
]

X = df[features]
y = df["Threat_Level"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred) * 100
precision = precision_score(
    y_test, y_pred, average="weighted"
) * 100
recall = recall_score(
    y_test, y_pred, average="weighted"
) * 100
f1 = f1_score(
    y_test, y_pred, average="weighted"
) * 100

# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("🔐 Security Analytics")

st.sidebar.caption("Cyber-Physical Infrastructure")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Visualizations",
        "AI Threat Prediction",
        "Model Performance",
        "Incident Records"
    ]
)

st.sidebar.divider()

st.sidebar.subheader("Dashboard Filters")

industry = st.sidebar.multiselect(
    "Select Industry",
    options=sorted(df["Industry_Type"].unique()),
    default=sorted(df["Industry_Type"].unique())
)

attack = st.sidebar.multiselect(
    "Select Attack Type",
    options=sorted(df["Attack_Type"].unique()),
    default=sorted(df["Attack_Type"].unique())
)

threat = st.sidebar.multiselect(
    "Select Threat Level",
    options=["Low", "Medium", "High"],
    default=["Low", "Medium", "High"]
)

filtered_df = df[
    df["Industry_Type"].isin(industry) &
    df["Attack_Type"].isin(attack) &
    df["Threat_Level"].isin(threat)
]

st.sidebar.divider()
st.sidebar.caption("Academic project | Synthetic dataset")

# --------------------------------------------------
# PAGE 1: OVERVIEW
# --------------------------------------------------

if page == "Overview":

    st.title("🔐 Cyber-Physical Security Dashboard")

    st.write(
        "Monitor simulated cyber and physical security incidents "
        "across critical industrial infrastructure."
    )

    st.divider()

    st.subheader("Security Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Incidents", len(filtered_df))

    high_count = len(
        filtered_df[filtered_df["Threat_Level"] == "High"]
    )

    col2.metric("High Threat Incidents", high_count)

    breach_count = int(
        filtered_df["Physical_Security_Breach"].sum()
    )

    col3.metric("Physical Breaches", breach_count)

    avg_response = (
        filtered_df["Response_Time_Minutes"].mean()
        if len(filtered_df) else 0
    )

    col4.metric(
        "Average Response Time",
        f"{avg_response:.2f} min" if len(filtered_df) else "N/A"
    )

    st.divider()

    st.subheader("Threat Level Summary")

    if len(filtered_df):

        threat_counts = (
            filtered_df["Threat_Level"]
            .value_counts()
            .reindex(["Low", "Medium", "High"], fill_value=0)
            .reset_index()
        )

        threat_counts.columns = ["Threat Level", "Incidents"]

        fig = px.pie(
            threat_counts,
            names="Threat Level",
            values="Incidents",
            hole=0.45,
            title="Distribution of Threat Levels"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Recent Incident Records")
        st.dataframe(
            filtered_df.head(10),
            use_container_width=True
        )

    else:
        st.warning("No records match the selected filters.")

# --------------------------------------------------
# PAGE 2: VISUALIZATIONS
# --------------------------------------------------

elif page == "Visualizations":

    st.title("📊 Security Data Visualizations")
    st.write("Explore patterns in cyber and physical security incidents.")

    if len(filtered_df):

        col1, col2 = st.columns(2)

        with col1:
            fig = px.histogram(
                filtered_df,
                x="Threat_Level",
                color="Threat_Level",
                title="Threat Level Distribution"
            )
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            attack_counts = (
                filtered_df["Attack_Type"]
                .value_counts()
                .reset_index()
            )
            attack_counts.columns = ["Attack Type", "Incidents"]

            fig = px.bar(
                attack_counts,
                x="Attack Type",
                y="Incidents",
                title="Incidents by Attack Type"
            )
            st.plotly_chart(fig, use_container_width=True)

        col1, col2 = st.columns(2)

        with col1:
            industry_counts = (
                filtered_df["Industry_Type"]
                .value_counts()
                .reset_index()
            )
            industry_counts.columns = ["Industry", "Incidents"]

            fig = px.bar(
                industry_counts,
                x="Industry",
                y="Incidents",
                color="Industry",
                title="Industry-wise Security Incidents"
            )
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            fig = px.scatter(
                filtered_df,
                x="Network_Traffic_Anomaly",
                y="System_Vulnerability_Score",
                color="Threat_Level",
                title="Network Anomaly vs System Vulnerability"
            )
            st.plotly_chart(fig, use_container_width=True)

        col1, col2 = st.columns(2)

        with col1:
            fig = px.box(
                filtered_df,
                x="Threat_Level",
                y="Response_Time_Minutes",
                color="Threat_Level",
                title="Response Time by Threat Level"
            )
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            fig = px.histogram(
                filtered_df,
                x="System_Availability",
                color="Threat_Level",
                title="System Availability Distribution"
            )
            st.plotly_chart(fig, use_container_width=True)

        fig = px.histogram(
            filtered_df,
            x="Physical_Security_Breach",
            color="Threat_Level",
            barmode="group",
            title="Physical Security Breaches"
        )
        st.plotly_chart(fig, use_container_width=True)

        # Correlation heatmap
        st.subheader("Correlation Heatmap")

        numeric_df = filtered_df.select_dtypes(
            include=["number"]
        )

        fig = px.imshow(
            numeric_df.corr(),
            text_auto=".2f",
            aspect="auto",
            color_continuous_scale="RdBu_r",
            title="Feature Correlation"
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.warning("No records match the selected filters.")

# --------------------------------------------------
# PAGE 3: AI THREAT PREDICTION
# --------------------------------------------------

elif page == "AI Threat Prediction":

    st.title("🤖 AI Threat Level Prediction")

    st.write(
        "Enter simulated security conditions to predict "
        "the possible threat category."
    )

    st.info(
        "This prediction is generated by the trained "
        "Random Forest classification model."
    )

    with st.form("prediction_form"):

        col1, col2 = st.columns(2)

        with col1:
            network = st.slider(
                "Network Traffic Anomaly", 0, 100, 50
            )

            failed = st.number_input(
                "Failed Login Attempts",
                min_value=0,
                max_value=100,
                value=5
            )

            vulnerability = st.slider(
                "System Vulnerability Score", 1, 100, 50
            )

        with col2:
            breach = st.selectbox(
                "Physical Security Breach",
                [0, 1],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )

            response = st.slider(
                "Response Time (Minutes)", 1, 60, 20
            )

            availability = st.slider(
                "System Availability (%)", 60, 100, 90
            )

        submitted = st.form_submit_button(
            "Predict Threat Level",
            use_container_width=True
        )

    if submitted:

        input_data = pd.DataFrame([{
            "Network_Traffic_Anomaly": network,
            "Failed_Login_Attempts": failed,
            "System_Vulnerability_Score": vulnerability,
            "Physical_Security_Breach": breach,
            "Response_Time_Minutes": response,
            "System_Availability": availability
        }])

        prediction = model.predict(input_data)[0]

        st.divider()

        st.subheader("Prediction Result")

        st.success(
            f"Predicted Threat Level: {str(prediction).upper()}"
        )

        probabilities = model.predict_proba(input_data)[0]

        probability_df = pd.DataFrame({
            "Threat Level": model.classes_,
            "Probability (%)": probabilities * 100
        })

        fig = px.bar(
            probability_df,
            x="Threat Level",
            y="Probability (%)",
            color="Threat Level",
            title="Prediction Probability"
        )

        st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# PAGE 4: MODEL PERFORMANCE
# --------------------------------------------------

elif page == "Model Performance":

    st.title("📈 Machine Learning Model Performance")

    st.write(
        "Evaluation results of the Random Forest model "
        "on the held-out test dataset."
    )

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Accuracy", f"{accuracy:.2f}%")
    col2.metric("Precision", f"{precision:.2f}%")
    col3.metric("Recall", f"{recall:.2f}%")
    col4.metric("F1 Score", f"{f1:.2f}%")

    st.divider()

    st.subheader("Confusion Matrix")

    cm = confusion_matrix(
        y_test,
        y_pred,
        labels=model.classes_
    )

    cm_df = pd.DataFrame(
        cm,
        index=model.classes_,
        columns=model.classes_
    )

    fig = px.imshow(
        cm_df,
        text_auto=True,
        aspect="auto",
        color_continuous_scale="Blues",
        labels={
            "x": "Predicted",
            "y": "Actual",
            "color": "Records"
        },
        title="Random Forest Confusion Matrix"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Classification Report")

    report = classification_report(
        y_test,
        y_pred,
        output_dict=True
    )

    report_df = pd.DataFrame(report).transpose()

    st.dataframe(
        report_df.round(3),
        use_container_width=True
    )

    st.subheader("Feature Importance")

    importance = pd.DataFrame({
        "Feature": features,
        "Importance": model.feature_importances_
    }).sort_values(
        by="Importance",
        ascending=True
    )

    fig = px.bar(
        importance,
        x="Importance",
        y="Feature",
        orientation="h",
        title="Random Forest Feature Importance"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# PAGE 5: INCIDENT RECORDS
# --------------------------------------------------

elif page == "Incident Records":

    st.title("📁 Industrial Security Incident Records")

    st.write(
        "View and download the incident records "
        "based on your selected filters."
    )

    st.subheader("Filtered Dataset")

    st.write("Total Records:", len(filtered_df))

    st.dataframe(
        filtered_df,
        use_container_width=True,
        height=500
    )

    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Dataset",
        data=csv,
        file_name="filtered_industrial_security.csv",
        mime="text/csv"
    )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Cyber-Physical Infrastructure Security Analytics | "
    "Academic Project | Synthetic Data Only"
)
