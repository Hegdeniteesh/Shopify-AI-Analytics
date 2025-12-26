from intent import detect_intent
from shopifyql import build_query
from shopify import fetch_data
from formatter import explain_result

def process_question(store_id, question):
    intent = detect_intent(question)
    query = build_query(intent)
    data = fetch_data(store_id, query)
    return explain_result(data, intent)g
