from config import FEATURE_FLAGS
from action_plan_engine import generate_action_plan
from explainability_engine import generate_explainability
from triage_engine import evaluate_risk
from market_engine import get_market_signal

def process_advisory(query_id, context, advisory_text):

    response = {}

    if FEATURE_FLAGS["action_plan"]:
        response["action_plan"] = generate_action_plan(advisory_text)

    if FEATURE_FLAGS["explainability"]:
        response["explainability"] = generate_explainability(context)

    if FEATURE_FLAGS["triage"]:
        response["triage"] = evaluate_risk(context)

    if FEATURE_FLAGS["market"]:
        response["market"] = get_market_signal(context["crop"])

    return response
