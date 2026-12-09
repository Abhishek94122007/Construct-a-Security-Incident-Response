#!/usr/bin/env python3
"""Local facilitator for a fictional incident-response tabletop. No network access."""
from datetime import datetime
from pathlib import Path
import csv

EVENTS = [
    (0, 'WAF alert: suspicious input on /api/checkout/confirm; database syntax errors rise.', 'Declare incident, open bridge, appoint IC, preserve initial logs, set provisional severity.'),
    (5, 'Two customers report unexpected order-history results; checkout remains online.', 'Correlate request IDs, freeze routine deployments, brief Legal/Privacy.'),
    (10, 'Repeated anomalous requests and unusual SELECT patterns are confirmed in the scenario.', 'Set working SQLi hypothesis; scope endpoint, time window, app build, DB account and data classes.'),
    (15, 'A narrow WAF rule is available; a broad rule may disrupt checkout.', 'Choose proportionate containment; document approval, monitoring and rollback.'),
    (20, 'Database audit logs show unusual reads from order/customer tables; export status is unknown.', 'Consider SEV-1 escalation; preserve logs; restrict DB privileges/egress; consult Legal/Privacy.'),
    (25, 'PSP reports no known PSP-side compromise; tokenisation architecture needs validation.', 'Verify data flow with PSP; do not assume card data is safe.'),
    (30, 'A second route uses the same unsafe query helper.', 'Expand scope; assess checkout degradation; identify dependent services.'),
    (35, 'A service credential shows activity outside its normal pattern.', 'Preserve identity evidence; plan controlled revocation/rotation and session invalidation.'),
    (40, 'A code fix is prepared but tests are incomplete.', 'Require peer review, regression/security tests and rollback before deployment.'),
    (45, 'Support asks whether to notify all customers; social media questions appear.', 'Prepare approved holding statement; Legal assesses notification duties.'),
    (50, 'Clean build passes initial staging tests; monitoring and rollback are ready.', 'Set recovery gates, canary plan, metrics and sign-offs.'),
    (55, 'Containment appears effective; investigation remains open.', 'Issue situation report with facts, unknowns, owners, decisions and next update.'),
]

def main():
    root = Path(__file__).resolve().parents[1]
    out = root / "simulation_logs" / "facilitator_decisions.csv"
    print("\\nSHOPSPHERE WAR ROOM TABLETOP – FICTIONAL EXERCISE")
    print("No systems are scanned or modified by this program.")
    with out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["recorded_at", "simulated_minute", "inject", "decision", "owner", "notes"])
        for minute, inject, prompt in EVENTS:
            input(f"\\nPress Enter for T+{minute:02d} minute inject...")
            print(f"\\nINJECT: {inject}\\nPROMPT: {prompt}")
            decision = input("Team decision: ").strip()
            owner = input("Owner: ").strip()
            notes = input("Evidence / rationale / escalation notes: ").strip()
            writer.writerow([datetime.now().astimezone().isoformat(timespec="seconds"),
                             minute, inject, decision, owner, notes])
    print(f"\\nDecision log saved to {out}")

if __name__ == "__main__":
    main()
