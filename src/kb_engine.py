import os

class KnowledgeBaseEngine:
    def __init__(self):
        self.docs = [
            "Return Policy: Products can be returned within 30 days of receipt in original condition.",
            "SaaS SLA: We guarantee 99.99% uptime for Enterprise subscribers.",
            "Shipping Details: Worldwide express shipping takes 3-5 business days.",
            "Warranty: All hardware purchases come with a standard 2-year limited warranty."
        ]

    def search_knowledge(self, query):
        results = [doc for doc in self.docs if any(word.lower() in doc.lower() for word in query.split())]
        if results:
            return "\n".join(results)
        return "Standard policy applies. Please consult live support if details are missing."