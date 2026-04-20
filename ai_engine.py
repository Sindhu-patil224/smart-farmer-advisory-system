import ollama
import time


# -----------------------------
# RESPONSE EXTRACTOR
# -----------------------------
def extract_response(response):
    try:
        if hasattr(response, "message") and hasattr(response.message, "content"):
            return response.message.content.strip()

        if isinstance(response, dict):
            message = response.get("message", {})
            if isinstance(message, dict):
                content = message.get("content")
                if content:
                    return content.strip()

            if "response" in response:
                return response["response"].strip()

        return ""

    except:
        return ""


# -----------------------------
# CLEAN OUTPUT
# -----------------------------
def clean_output(text):
    try:
        return text.strip()
    except:
        return text


# -----------------------------
# FORCE MINIMUM LINES
# -----------------------------
def ensure_min_lines(text, min_lines=6):
    lines = [l.strip() for l in text.split("\n") if l.strip()]

    if len(lines) < min_lines:
        extra_lines = [
            "Maintain proper irrigation and drainage for healthy crop growth.",
            "Use recommended fertilizers and pesticides carefully.",
            "Regular field monitoring helps in early detection of problems.",
            "Avoid overuse of chemicals to protect soil health.",
            "Consult local agricultural experts if the issue continues."
        ]

        for line in extra_lines:
            if len(lines) >= min_lines:
                break
            lines.append(line)

    return "\n".join(lines[:min_lines])


# -----------------------------
# CLEAN VALUE
# -----------------------------
def clean_value(line):
    value = line.split(":")[-1].strip()
    value = value.replace("*", "").replace("(", "").replace(")", "")
    return value if value else "Not available"


# -----------------------------
# PARSE MARKET DATA (🔥 FIXED)
# -----------------------------
def parse_market_data(text, location):
    data = {
        "mandi": location + " Market",   # ✅ always correct fallback
        "price": "₹2000 / Quintal",
        "trend": "Stable",
        "suggestion": "Check market before selling",
        "activity": "Crop monitoring",
        "focus": "General care",
        "cost": "₹1000"
    }

    lines = text.split("\n")

    for line in lines:
        line = line.strip()
        value = clean_value(line)

        if "MANDI" in line.upper():
            # ❌ skip if number (wrong mandi)
            if any(char.isdigit() for char in value):
                continue
            data["mandi"] = value

        elif "PRICE" in line.upper():
            data["price"] = value

        elif "TREND" in line.upper():
            data["trend"] = value

        elif "SUGGESTION" in line.upper():
            data["suggestion"] = value

        elif "ACTIVITY" in line.upper():
            data["activity"] = value

        elif "FOCUS" in line.upper():
            data["focus"] = value

        elif "COST" in line.upper():
            data["cost"] = value

    return data


# -----------------------------
# MAIN AI ADVISORY
# -----------------------------
def get_farmer_answer(question, language, crop, category, season, location):

    lang_map = {
        "en": "English",
        "kn": "Kannada",
        "hi": "Hindi",
        "mr": "Marathi",
        "te": "Telugu",
        "ta": "Tamil",
        "ml": "Malayalam",
        "gu": "Gujarati",
        "pa": "Punjabi",
        "bn": "Bengali",
        "or": "Odia",
        "ur": "Urdu"
    }

    lang = lang_map.get(language, "English")

    prompt = f"""
You are a farming expert.

STRICT RULES:
- Answer in {lang}
- Give exactly 6 lines
- Each line must be separate
- No headings
- Must include pest, solution, dosage, prevention

Crop: {crop}
Problem: {category}
Season: {season}
Location: {location}

Farmer Question: {question}
"""

    for _ in range(2):
        try:
            response = ollama.chat(
                model="llama3:latest",
                messages=[{"role": "user", "content": prompt}],
                options={
                    "temperature": 0.2,
                    "num_predict": 150
                }
            )

            output = clean_output(extract_response(response))
            return ensure_min_lines(output)

        except Exception as e:
            print("🔥 ERROR:", e)
            time.sleep(2)

    return "⚠ AI server busy. Please try again."


# -----------------------------
# AI MARKET + DIARY
# -----------------------------
def get_market_and_diary(crop, location):

    prompt = f"""
You are an agriculture expert.

STRICT RULES:
- MANDI must be a place name (NOT numbers)
- PRICE must be in ₹
- Do NOT mix values
- Fill ALL fields properly

FORMAT:

MANDI: <market name only>
PRICE: <price value>
TREND: <Increasing/Decreasing/Stable>
SUGGESTION: <selling advice>

DIARY ACTIVITY: <activity>
FOCUS: <focus area>
COST: <cost value>

Crop: {crop}
Location: {location}
"""

    try:
        response = ollama.chat(
            model="llama3:latest",
            messages=[{"role": "user", "content": prompt}],
            options={
                "temperature": 0.3,
                "num_predict": 120
            }
        )

        return extract_response(response)

    except Exception as e:
        print("🔥 MARKET ERROR:", e)
        return ""