from my_agent.database import search_account, get_account_by_id, update_balance

def get_balance(account_id: str) -> dict:
    """Returns the balance for a given account."""
    account = get_account_by_id(account_id)
    if "error" in account:
        return account
    return {"account": account_id, "owner": account["owner"], "balance": account["balance"]}

def transfer_funds(from_account: str, to_account: str, amount: float) -> dict:
    """Transfer funds between two accounts."""
    source = get_account_by_id(from_account)
    dest   = get_account_by_id(to_account)

    if "error" in source:
        return source
    if "error" in dest:
        return dest
    if float(source["balance"]) < amount:
        return {"error": "Insufficient funds"}

    update_balance(from_account, float(source["balance"]) - amount)
    update_balance(to_account,   float(dest["balance"])   + amount)
    return {"success": True, "transferred": amount, "from": from_account, "to": to_account}

def find_account(query: str) -> dict:
    """Find an account by name or description."""
    return search_account(query)

def get_account_info(account_id: str) -> dict:
    """Get full account information."""
    return get_account_by_id(account_id)