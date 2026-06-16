import streamlit as st
import pandas as pd
import numpy as np
import joblib

st.set_page_config(page_title="Network IDS", page_icon="🔒", layout="wide")

# Load saved model, scaler, and encoders
model    = joblib.load(r'E:\main project\models\ids_model.pkl')
scaler   = joblib.load(r'E:\main project\models\scaler.pkl')
le_dict  = joblib.load(r'E:\main project\models\label_encoders.pkl')

columns = [
    'duration','protocol_type','service','flag','src_bytes','dst_bytes',
    'land','wrong_fragment','urgent','hot','num_failed_logins','logged_in',
    'num_compromised','root_shell','su_attempted','num_root','num_file_creations',
    'num_shells','num_access_files','num_outbound_cmds','is_host_login',
    'is_guest_login','count','srv_count','serror_rate','srv_serror_rate',
    'rerror_rate','srv_rerror_rate','same_srv_rate','diff_srv_rate',
    'srv_diff_host_rate','dst_host_count','dst_host_srv_count',
    'dst_host_same_srv_rate','dst_host_diff_srv_rate','dst_host_same_src_port_rate',
    'dst_host_srv_diff_host_rate','dst_host_serror_rate','dst_host_srv_serror_rate',
    'dst_host_rerror_rate','dst_host_srv_rerror_rate','label','difficulty'
]

st.title("Network Intrusion Detection System")
st.write("Upload NSL-KDD formatted network traffic data to detect attacks in real time.")

uploaded = st.file_uploader("Upload CSV or TXT file", type=["csv", "txt"])

if uploaded:
    df_raw = pd.read_csv(uploaded, names=columns)
    st.subheader("Data Preview")
    st.dataframe(df_raw.head())

    df = df_raw.copy()
    true_labels = None
    if 'label' in df.columns:
        true_labels = df['label'].apply(lambda x: 0 if x == 'normal' else 1)
        df = df.drop('label', axis=1)
    if 'difficulty' in df.columns:
        df = df.drop('difficulty', axis=1)

    cat_cols = ['protocol_type', 'service', 'flag']
    for col in cat_cols:
        le = le_dict[col]
        df[col] = df[col].map(lambda x: x if x in le.classes_ else 'unknown')
        df[col] = le.transform(df[col])

    X_scaled = scaler.transform(df)
    preds = model.predict(X_scaled)
    probs = model.predict_proba(X_scaled)[:, 1]

    df_raw['Prediction'] = ['ATTACK' if p == 1 else 'Normal' for p in preds]
    df_raw['Confidence'] = [f"{p*100:.1f}%" for p in probs]

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Records", len(preds))
    col2.metric("Attacks Detected", int(preds.sum()))
    col3.metric("Normal Traffic", int(len(preds) - preds.sum()))

    if true_labels is not None:
        from sklearn.metrics import accuracy_score
        acc = accuracy_score(true_labels, preds)
        st.success(f"Model Accuracy on this data: {acc*100:.2f}%")

    st.subheader("Results")
    st.dataframe(df_raw[['Prediction', 'Confidence']].join(df_raw.drop(['Prediction','Confidence'], axis=1)))

    st.subheader("Attack Distribution")
    st.bar_chart(df_raw['Prediction'].value_counts())
else:
    st.info("Upload a file to get started. You can use a portion of your KDDTest+.txt file.")