def lookup_account_status(user_id: str) -> dict:
    """Mock tool — simulates looking up account in database"""
    print(f"   🔧 Tool: lookup_account_status({user_id})", flush=True)

    # Mocked database response
    mock_accounts = {
        "user_001": {"status": "active",  "plan": "Pro",   "since": "2024-01-15"},
        "user_002": {"status": "locked",  "plan": "Free",  "since": "2023-06-10"},
        "user_003": {"status": "active",  "plan": "Enterprise", "since": "2022-03-01"},
    }

    account = mock_accounts.get(user_id, {
        "status": "active",
        "plan": "Pro",
        "since": "2024-01-01"
    })

    return {
        "user_id": user_id,
        "status": account["status"],
        "plan": account["plan"],
        "member_since": account["since"],
        "tool": "lookup_account_status"
    }


if __name__ == "__main__":
    print("🔧 Testing lookup_account_status tool...")
    print(lookup_account_status("user_001"))
    print(lookup_account_status("user_002"))
    print(lookup_account_status("unknown_user"))