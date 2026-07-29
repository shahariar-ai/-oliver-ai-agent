import google.generativeai as genai
from src.kb_engine import KnowledgeBaseEngine
from src.crm_engine import CRMEngine

class OliverAIEngine:
    def __init__(self):
        self.kb = KnowledgeBaseEngine()
        self.crm = CRMEngine()
        self.api_key = None

    def set_api_key(self, api_key):
        self.api_key = api_key
        genai.configure(api_key=api_key)

    def analyze_sentiment(self, user_input):
        negative_keywords = ["angry", "bad", "terrible", "worst", "fraud", "refund now", "খারাপ", "বাজে"]
        if any(word in user_input.lower() for word in negative_keywords):
            return "Urgent / Negative"
        return "Neutral / Positive"

    def process_message(self, user_input, history, current_lang="English"):
        sentiment = self.analyze_sentiment(user_input)
        kb_context = self.kb.search_knowledge(user_input)
        
        # Rule-based response for Human Handoff
        if "human" in user_input.lower() or "agent" in user_input.lower() or "মানুষ" in user_input.lower():
            ticket = self.crm.create_ticket("CUST-1001", user_input)
            if current_lang == "Bengali":
                reply = f"আমি বিষয়টি একজন হিউম্যান এজেন্টের কাছে পাঠাচ্ছি। টিকেট নম্বর: **{ticket['ticket_id']}**।"
            else:
                reply = f"I am transferring your request to a live human agent. Ticket ID: **{ticket['ticket_id']}**."
            return reply, sentiment, True

        # Gemini Free API Call
        if self.api_key:
            try:
                model = genai.GenerativeModel('gemini-1.5-flash')
                system_instruction = (
                    f"You are Oliver, an AI Customer Support Agent for FutureTech.ai. "
                    f"Tagline: Support That Never Sleeps. "
                    f"Respond fluently in {current_lang}. "
                    f"Use this Knowledge Context if relevant: {kb_context}"
                )
                prompt = f"{system_instruction}\n\nUser Question: {user_input}"
                response = model.generate_content(prompt)
                return response.text, sentiment, False
            except Exception as e:
                return f"Gemini API Connection Error: {str(e)}", "Error", False

        # Fallback if API Key not saved yet
        if "order" in user_input.lower() or "অর্ডার" in user_input.lower():
            cust_info = self.crm.get_customer("CUST-1001")
            latest_order = cust_info["orders"][0]
            reply = f"Your latest order **{latest_order['order_id']}** is currently **{latest_order['status']}**."
            return reply, sentiment, False

        return f"Hello! I am Oliver from FutureTech.ai.\n\nKnowledge Context: {kb_context}\n\n(Please verify your Google Gemini API Key in Settings).", sentiment, False