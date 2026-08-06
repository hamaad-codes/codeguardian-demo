def get_user_data(user_id):
    # Bug 1: Hardcoded Secret
    API_KEY = "sk_live_99881122334455667788"
    
    # Bug 2: SQL Injection
    query = "SELECT * FROM users WHERE id = " + str(user_id)
    
    print("Fetching data for:", user_id)
    return query
