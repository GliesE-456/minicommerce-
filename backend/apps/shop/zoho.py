import os, requests
ZOHO_API_KEY = os.getenv('ZOHO_API_KEY')

def push_lead_to_zoho(payload: dict):
    """
    Minimal pattern: call Zoho REST endpoint. Keep sensitive keys in env.
    """
    if not ZOHO_API_KEY:
        return None
    url = "https://www.zohoapis.com/crm/v2/Leads"  # example
    headers = {
        "Authorization": f"Zoho-oauthtoken {ZOHO_API_KEY}",
        "Content-Type": "application/json",
    }
    try:
        resp = requests.post(url, json={"data":[payload]}, headers=headers, timeout=6)
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException as e:
        # log it properly in production
        return {"error": str(e)}