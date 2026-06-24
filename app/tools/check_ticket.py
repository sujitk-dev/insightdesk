def check_existing_ticket(ticket_id: str) -> dict:
    """Mock tool — simulates checking ticket status in helpdesk"""
    print(f"   🔧 Tool: check_existing_ticket({ticket_id})", flush=True)

    # Mocked ticket database
    mock_tickets = {
        "TKT-001": {"status": "resolved",    "assigned_to": "auto-support"},
        "TKT-011": {"status": "escalated",   "assigned_to": "senior-team"},
        "TKT-012": {"status": "escalated",   "assigned_to": "billing-team"},
        "TKT-013": {"status": "resolved",    "assigned_to": "incident-team"},
    }

    ticket = mock_tickets.get(ticket_id, {
        "status": "open",
        "assigned_to": "support-team-1"
    })

    return {
        "ticket_id": ticket_id,
        "status": ticket["status"],
        "assigned_to": ticket["assigned_to"],
        "tool": "check_existing_ticket"
    }


if __name__ == "__main__":
    print("🔧 Testing check_existing_ticket tool...")
    print(check_existing_ticket("TKT-001"))
    print(check_existing_ticket("TKT-011"))
    print(check_existing_ticket("TKT-999"))