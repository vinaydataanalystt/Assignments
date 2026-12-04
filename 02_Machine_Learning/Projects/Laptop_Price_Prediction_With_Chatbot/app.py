"""
Laptop Price Prediction with Chatbot (Old & New Laptops)
Features:
- Custom dark-navy & cyan Streamlit UI (.streamlit/config.toml)
- Login & Registration page backed by SQLite (auth.py) with banner image
- Sidebar navigation (Home / Predictor / Data & Model Insights / AI Chatbot)
- Linear Regression model (auto-trains if .pkl is missing) with expected price range
- Interactive Laptop Advisor Chatbot
Run with: streamlit run app.py
"""

import json
import os
import pickle
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from auth import init_db, register_user, verify_user
from chatbot import get_laptop_bot_reply
from train_model import DATA_PATH, METRICS_PATH, MODEL_PATH, train_and_save

st.set_page_config(page_title="Laptop Price AI + Chatbot", page_icon="💻", layout="wide")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BANNER_PATH = os.path.join(BASE_DIR, "assets", "banner.png")

init_db()


@st.cache_resource
def load_model_and_metrics():
    if not os.path.isfile(MODEL_PATH):
        model, metrics = train_and_save()
        return model, metrics
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
    with open(METRICS_PATH, "r", encoding="utf-8") as f:
        metrics = json.load(f)
    return model, metrics


@st.cache_data
def load_dataset():
    return pd.read_csv(DATA_PATH)


def render_login_page():
    col_l, col_c, col_r = st.columns([1, 2, 1])
    with col_c:
        if os.path.isfile(BANNER_PATH):
            st.image(BANNER_PATH, use_container_width=True)
        st.title("💻 Laptop Price AI Predictor")
        st.caption("Old & New Laptop Valuation • Linear Regression • Built-in AI Chatbot")

        tab_login, tab_register = st.tabs(["Login", "Register"])
        with tab_login:
            st.info("Demo account: username `demo` | password `demo123`")
            u = st.text_input("Username", key="login_user")
            p = st.text_input("Password", type="password", key="login_pass")
            if st.button("Login", type="primary", use_container_width=True):
                ok, full_name = verify_user(u, p)
                if ok:
                    st.session_state["logged_in"] = True
                    st.session_state["user_name"] = full_name
                    st.rerun()
                else:
                    st.error("Invalid username or password.")

        with tab_register:
            new_name = st.text_input("Full Name", key="reg_name")
            new_user = st.text_input("Choose Username", key="reg_user")
            new_pass = st.text_input("Choose Password", type="password", key="reg_pass")
            if st.button("Create Account", use_container_width=True):
                ok, msg = register_user(new_user, new_name, new_pass)
                if ok:
                    st.success(msg)
                else:
                    st.error(msg)


if not st.session_state.get("logged_in"):
    render_login_page()
    st.stop()

# Logged-in Main App
df = load_dataset()
model, metrics = load_model_and_metrics()

with st.sidebar:
    st.title("💻 Laptop Price AI")
    st.caption(f"Signed in as **{st.session_state.get('user_name', 'User')}**")
    page = st.radio(
        "Navigation",
        ["Home", "Price Predictor", "EDA & Model Accuracy", "AI Chatbot"],
    )
    st.divider()
    st.metric("Model R² Score", f"{metrics['r2_score']:.2%}")
    st.metric("Mean Abs Error", f"₹{metrics['mae_inr']:,.0f}")
    if st.button("Logout", use_container_width=True):
        st.session_state["logged_in"] = False
        st.rerun()

if page == "Home":
    if os.path.isfile(BANNER_PATH):
        st.image(BANNER_PATH, use_container_width=True)
    st.title("Welcome to Laptop Price Prediction AI")
    st.write(
        "Predict fair market prices for **both New and Old (used) laptops** using a Linear Regression model, "
        "explore dataset trends, and chat with the built-in Laptop Advisor Chatbot."
    )
    c1, c2, c3 = st.columns(3)
    c1.metric("Dataset Size", f"{len(df)} Laptops")
    c2.metric("New Laptops", int((df["Condition"] == "New").sum()))
    c3.metric("Old Laptops", int((df["Condition"] == "Old").sum()))

elif page == "Price Predictor":
    st.title("🔮 Predict Laptop Price (Old & New)")
    col1, col2 = st.columns(2)
    with col1:
        brand = st.selectbox("Brand", sorted(df["Brand"].unique()))
        condition = st.radio("Condition", ["New", "Old"], horizontal=True)
        processor = st.selectbox("Processor", sorted(df["Processor"].unique()))
        gpu = st.selectbox("GPU", sorted(df["GPU"].unique()))
    with col2:
        ram_gb = st.selectbox("RAM (GB)", [8, 16, 32], index=1)
        storage_gb = st.selectbox("Storage (GB SSD)", [256, 512, 1024], index=1)
        screen_size = st.selectbox("Screen Size (inches)", [13.3, 14.0, 15.6, 16.0], index=2)
        age_years = 0 if condition == "New" else st.slider("Laptop Age (Years)", 1, 5, 2)

    if st.button("Predict Price", type="primary"):
        specs = {
            "Brand": brand,
            "Condition": condition,
            "Processor": processor,
            "RAM_GB": ram_gb,
            "Storage_GB": storage_gb,
            "GPU": gpu,
            "Screen_Size": screen_size,
            "Age_Years": age_years,
        }
        input_df = pd.DataFrame([specs])
        pred = float(model.predict(input_df)[0])
        low_range = int(pred * 0.93)
        high_range = int(pred * 1.07)

        st.session_state["last_prediction"] = pred
        st.session_state["last_specs"] = specs

        st.success(f"### Estimated Market Price: ₹{pred:,.0f}")
        st.info(f"Expected Fair Price Range (±7%): **₹{low_range:,.0f} – ₹{high_range:,.0f}**")

elif page == "EDA & Model Accuracy":
    st.title("📊 Dataset EDA & Linear Regression Performance")
    c1, c2, c3 = st.columns(3)
    c1.metric("R² Score", f"{metrics['r2_score']:.4f}")
    c2.metric("MAE", f"₹{metrics['mae_inr']:,.0f}")
    c3.metric("RMSE", f"₹{metrics['rmse_inr']:,.0f}")

    st.subheader("Average Price by Brand (New vs. Old)")
    pivot = df.pivot_table(index="Brand", columns="Condition", values="Price_INR", aggfunc="mean").round(0)
    st.bar_chart(pivot)

    st.subheader("Actual vs. Predicted Price (Full Dataset Check)")
    preds_all = model.predict(df.drop(columns=["Price_INR"]))
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.scatter(df["Price_INR"], preds_all, alpha=0.6, color="#06b6d4")
    ax.plot([df["Price_INR"].min(), df["Price_INR"].max()], [df["Price_INR"].min(), df["Price_INR"].max()], "r--")
    ax.set_xlabel("Actual Price (INR)")
    ax.set_ylabel("Predicted Price (INR)")
    ax.set_title("Actual vs. Predicted Laptop Prices")
    st.pyplot(fig)

elif page == "AI Chatbot":
    st.title("🤖 Laptop Advisor Chatbot")
    if "chat_history" not in st.session_state:
        st.session_state["chat_history"] = [
            {"role": "assistant", "content": "Hi! Ask me about Old vs. New laptop depreciation, RAM/GPU choices, or your predicted price."}
        ]

    for msg in st.session_state["chat_history"]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_prompt = st.chat_input("Type your question about laptop specs or pricing...")
    if user_prompt:
        st.session_state["chat_history"].append({"role": "user", "content": user_prompt})
        reply = get_laptop_bot_reply(
            user_prompt,
            last_prediction=st.session_state.get("last_prediction"),
            last_specs=st.session_state.get("last_specs"),
        )
        st.session_state["chat_history"].append({"role": "assistant", "content": reply})
        st.rerun()
