import google.generativeai as genai

genai.configure(api_key="AIzaSyBOiD032lhLLHB5A7h7mRmUrQYLPJzVlkg")

models = genai.list_models()

for m in models:
    print(m.name, "→ supports generateContent:", "generateContent" in m.supported_generation_methods)
