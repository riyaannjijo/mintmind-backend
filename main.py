from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# TEMP DATABASE
users_db = {}
@app.get("/")
def home():
    return {"message": "MintMind API Running"}
# ───────────────
# SCORE LOGIC
# ───────────────
def calculate_score(data):
    score = 0

    # Emergency fund
    months = data["savings"] / data["expenses"] if data["expenses"] else 0
    if months >= 6:
        score += 20
    elif months >= 3:
        score += 15
    elif months >= 1:
        score += 10

    # Debt
    dti = data["debt"] / data["income"] if data["income"] else 0
    if dti < 0.1:
        score += 15
    elif dti < 0.3:
        score += 10
    elif dti < 0.5:
        score += 5

    # Insurance
    if data["insurance"] > 0:
        score += 10

    # Investments
    if data["investments"] > 0:
        score += 10

    # Tax + retirement (basic)
    score += 10

    return {"score": score}

# ───────────────
# SAVE DATA
# ───────────────
@app.post("/save-profile")
def save_profile(data: dict):

    email = data["email"]

    users_db[email] = {
        "profile": data,
        "score": calculate_score(data)
    }

    return {
        "user_id": email,
        "score": users_db[email]["score"]
    }
@app.get("/favicon.ico")
def favicon():
    return {}

# ───────────────
# LOAD DATA
# ───────────────
@app.get("/user/{user_id}")
def get_user(user_id: str):
    return users_db.get(user_id, {})