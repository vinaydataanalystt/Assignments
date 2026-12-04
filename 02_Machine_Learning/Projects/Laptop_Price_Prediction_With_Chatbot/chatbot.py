"""
Laptop Price Advisor Chatbot Module
Answers user questions about laptop pricing, old vs. new depreciation, RAM/GPU impact,
and interprets the latest predicted price from the Linear Regression model.
"""


def get_laptop_bot_reply(message: str, last_prediction: float = None, last_specs: dict = None) -> str:
    msg = message.lower().strip()
    if not msg:
        return "Ask me anything about laptop specs, old vs. new pricing, or your predicted estimate!"

    if any(w in msg for w in ["hi", "hello", "hey"]):
        return "Hello! I'm your Laptop Price AI Assistant. Ask about RAM, GPU, Old vs. New depreciation, or your predicted price."

    if any(w in msg for w in ["old", "used", "second hand", "depreciation", "age"]):
        return (
            "In our dataset, used ('Old') laptops typically depreciate by roughly 10-12% per year of age "
            "(up to ~55% off original value at 5 years). Checking battery health and SSD wear is always recommended."
        )

    if any(w in msg for w in ["ram", "memory"]):
        return (
            "8 GB RAM is fine for browsing and office tasks, 16 GB is the sweet spot for Python/SQL/Power BI "
            "and ML notebooks, and 32 GB is ideal for heavy datasets or local LLMs."
        )

    if any(w in msg for w in ["gpu", "graphics", "gaming", "rtx", "gtx"]):
        return (
            "Dedicated NVIDIA GPUs (GTX 1650 / RTX 3050 / RTX 4060) add Rs. 14,000 to Rs. 42,000+ to a laptop's price "
            "and are most useful for Deep Learning, 3D rendering, or gaming."
        )

    if any(w in msg for w in ["model", "accuracy", "linear regression", "algorithm"]):
        return (
            "This app uses a scikit-learn Linear Regression pipeline with OneHotEncoder for categorical features "
            "(Brand, Condition, Processor, GPU) and StandardScaler for numerical specs."
        )

    if any(w in msg for w in ["price", "prediction", "estimate", "budget", "deal"]):
        if last_prediction is not None and last_specs:
            low = int(last_prediction * 0.93)
            high = int(last_prediction * 1.07)
            return (
                f"Your latest estimate for the {last_specs.get('Condition')} {last_specs.get('Brand')} "
                f"({last_specs.get('Processor')}, {last_specs.get('RAM_GB')}GB RAM) is **Rs. {last_prediction:,.0f}** "
                f"(expected market range: Rs. {low:,.0f} - Rs. {high:,.0f})."
            )
        return "Run a prediction in the 'Price Predictor' tab first, and I can help you evaluate whether a listing is a fair deal!"

    return (
        "Good question! I can help with: (1) Old vs. New laptop depreciation, (2) RAM & GPU buying advice, "
        "(3) How our Linear Regression model works, or (4) Explaining your predicted price range."
    )
