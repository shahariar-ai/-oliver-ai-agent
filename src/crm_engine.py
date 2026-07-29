import datetime

class CRMEngine:
    def __init__(self):
        self.customers = {
            "CUST-1001": {
                "name": "Alex Johnson",
                "email": "alex@example.com",
                "tier": "VIP Gold",
                "orders": [
                    {"order_id": "ORD-8821", "status": "In Transit", "item": "SaaS Enterprise License", "date": "2026-07-20"},
                    {"order_id": "ORD-7710", "status": "Delivered", "item": "Wireless Ergonomic Mouse", "date": "2026-06-12"}
                ]
            }
        }
        self.tickets = []

    def get_customer(self, cust_id="CUST-1001"):
        return self.customers.get(cust_id, None)

    def create_ticket(self, cust_id, issue_summary, priority="High"):
        ticket_id = f"TCK-{len(self.tickets) + 5001}"
        ticket = {
            "ticket_id": ticket_id,
            "cust_id": cust_id,
            "issue": issue_summary,
            "status": "Open",
            "priority": priority,
            "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        self.tickets.append(ticket)
        return ticket