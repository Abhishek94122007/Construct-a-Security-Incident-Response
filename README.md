# Security Incident Response WAR Room Simulation

## Scenario
Fictional ShopSphere Online faces a suspected SQL injection attack on its payment portal. This is a tabletop exercise only; it does not connect to a network or production system.

## Contents
- `Security_Incident_Response_WAR_Room_Simulation.docx` – editable report
- `Security_Incident_Response_WAR_Room_Simulation.pdf` – PDF report
- `role_cards/` – four printable role cards
- `facilitator/inject_cards.txt` – 12 timeline injects
- `simulation_logs/` – CSV templates for incident, decision, evidence, communications and action tracking
- `src/facilitator.py` – local interactive facilitator; records decisions
- `templates/situation_report.txt` – SITREP template

## Run
Requires Python 3.8+; no third-party packages:
```bash
python src/facilitator.py
```
At each inject, enter the team decision, owner and evidence/rationale notes. The script saves `simulation_logs/facilitator_decisions.csv`.

## Suggested session
Assign the four roles and one facilitator. Read the scenario. Run the 60-minute timeline. Pause after each inject for decisions and recording. Finish with a hotwash and assign corrective actions.

## Important
All names, events, logs and metrics are fictional. Example metrics are not measured production results. Do not publish the sample customer statement. Legal Counsel must assess actual notification duties using jurisdiction-specific facts and advice.
