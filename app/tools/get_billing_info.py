def get_billing_info(user_id: str) -> dict:
    """Mock tool — simulates fetching billing info from payment system"""
    print(f"   🔧 Tool: get_billing_info({user_id})", flush=True)

    # Mocked billing database
    mock_billing = {
        "user_001": {"last_invoice": "$49.00", "due_date": "2025-08-01", "overdue": False,  "charges": 1},
        "user_002": {"last_invoice": "$0.00",  "due_date": "N/A",        "overdue": False,  "charges": 0},
        "user_003": {"last_invoice": "$98.00", "due_date": "2025-07-15", "overdue": True,   "charges": 2},
    }

    billing = mock_billing.get(user_id, {
        "last_invoice": "$49.00",
        "due_date": "2025-08-01",
        "overdue": False,
        "charges": 1
    })

    return {
        "user_id": user_id,
        "last_invoice": billing["last_invoice"],
        "due_date": billing["due_date"],
        "overdue": billing["overdue"],
        "charge_count": billing["charges"],
        "tool": "get_billing_info"
    }


if __name__ == "__main__":
    print("🔧 Testing get_billing_info tool...")
    print(get_billing_info("user_001"))
    print(get_billing_info("user_003"))
    print(get_billing_info("unknown_user"))