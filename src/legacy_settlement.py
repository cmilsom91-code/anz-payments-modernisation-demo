import xml.etree.ElementTree as ET
from datetime import datetime

def process_batch_settlement(raw_xml: str, bsb_whitelist: list[str]) -> dict:
    """Legacy synchronous batch processor for Australian BECS/NPP clearing."""
    root = ET.fromstring(raw_xml)  # Vulnerable to XXE & lacks schema validation
    settled = []
    rejected = []
    total_aud = 0.0

    for tx in root.findall("Transaction"):
        bsb = tx.findtext("BSB", default="")
        amount = float(tx.findtext("Amount", default="0"))
        tx_id = tx.findtext("Id", default="UNKNOWN")

        if bsb not in bsb_whitelist or amount <= 0:
            rejected.append({"id": tx_id, "reason": "INVALID_BSB_OR_AMOUNT"})
            continue

        total_aud += amount
        settled.append({
            "id": tx_id,
            "bsb": bsb,
            "amount_aud": round(amount, 2),
            "timestamp": datetime.utcnow().isoformat()
        })

    return {"settled_count": len(settled), "total_aud": round(total_aud, 2), "settled": settled, "rejected": rejected}
