# Sailboat Leads MVP

Semi-automated system for finding sailboat listings in Florida, getting permission, and posting to social media.

## Structure
- `scripts/`: Python CLI tools
- `data/`: JSON databases and file exchange folders
- `templates/`: Message templates

## Commands

### Lead Management
python scripts\lead_manager.py add
python scripts\lead_manager.py list
python scripts\lead_manager.py approve <id>

### Seller Outreach
python scripts\seller_outreach.py add
python scripts\seller_outreach.py message <id>

### Boat Discovery
python scripts\boat_discovery.py import-csv file.csv
python scripts\boat_discovery.py list-new

### Analytics
python scripts\analytics.py summary

### OpenClaw Integration
python scripts\openclaw_tasks.py run-once

## How OpenClaw Uses This System
1. Create a JSON task in `data\inbox\`.
2. Run `python scripts\openclaw_tasks.py run-once`.
3. Read result from `data\outbox\<task_id>.json`.
