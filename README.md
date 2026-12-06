
# Cyber-Physical Infrastructure Security Analytics Dashboard

## Project Overview

This project analyzes simulated cyber and physical security incidents
in critical industrial infrastructure.

It demonstrates data analytics, statistical testing, machine learning,
and an interactive Streamlit dashboard.

## Objectives

- Analyze simulated industrial security incidents.
- Study cyber and physical security risks.
- Identify patterns in attack types and threat levels.
- Apply statistical analysis.
- Predict threat categories using Random Forest.
- Display results through an interactive dashboard.

## Technologies

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- SciPy
- Scikit-learn
- Streamlit
- Plotly

## Dataset

The dataset contains 1,000 simulated records covering:
- Industry type
- Attack type
- Network traffic anomalies
- Failed login attempts
- System vulnerability
- Physical security breaches
- Response time
- System availability
- Threat level

The dataset is synthetic and does not represent actual industrial incidents.

## Machine Learning

A Random Forest Classifier is trained to predict Low, Medium, and High
threat categories.

## Run the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Generate the dataset:

```bash
python dataset/generate_dataset.py
```

Explore the data:

```bash
python code/data_explore.py
```

Preprocess the data:

```bash
python code/data_preprocess.py
```

Transform the data:

```bash
python code/data_transform.py
```

Generate visualizations:

```bash
python code/data_visualize.py
```

Run statistical analysis:

```bash
python code/statistical_analysis.py
```

Train the model:

```bash
python code/model_training.py
```

Start the dashboard:

```bash
python -m streamlit run dashboard/app.py
```

## Disclaimer

This is an academic demonstration based on synthetic data.
Its predictions are not validated for real-world security operations.
