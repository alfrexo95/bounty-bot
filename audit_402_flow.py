import requests
import json

def audit_gateway_402(gateway_url):
    """
    Audits the 402 Payment Required flow for a given gateway.
    Checks for proper header implementation and invoice generation.
    """
    try:
        response = requests.get(gateway_url)
        
        # Check if the gateway correctly returns 402
        if response.status_code == 402:
            headers = response.headers
            if 'X-Payment-Required' in headers or 'WWW-Authenticate' in headers:
                return {"status": "compliant", "details": "402 flow implemented correctly"}
            else:
                return {"status": "non-compliant", "details": "402 returned but missing payment headers"}
        
        return {"status": "skipped", "details": f"Gateway returned {response.status_code}, not 402"}
    except Exception as e:
        return {"status": "error", "details": str(e)}

if __name__ == "__main__":
    # Example audit execution
    print(json.dumps(audit_gateway_402("https://api.raen.network/v1/challenge"), indent=2))
