import logging
from audit_402_flow import audit_gateway_402

# Existing logic preserved...
logging.basicConfig(level=logging.INFO)

def run_bounty_audit():
    logging.info("Starting 402 flow audit for registered gateways...")
    # Integration point for the audit module
    result = audit_gateway_402("https://api.raen.network/v1/challenge")
    logging.info(f"Audit Result: {result}")

if __name__ == "__main__":
    run_bounty_audit()
