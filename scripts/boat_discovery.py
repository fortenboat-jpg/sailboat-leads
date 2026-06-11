import json
import sys
import os
import csv
from datetime import datetime
import uuid

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEADS_FILE = os.path.join(BASE_DIR, "data", "leads.json")
SOURCES_FILE = os.path.join(BASE_DIR, "data", "boat_sources.json")

def load_json(path):
    if not os.path.exists(path): return []
    with open(path, 'r', encoding='utf-8') as f: return json.load(f)

def save_json(path, data):
    with open(path, 'w', encoding='utf-8') as f: json.dump(data, f, indent=2, ensure_ascii=False)

def import_csv(filepath):
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return
    
    leads = load_json(LEADS_FILE)
    existing_urls = {l['listing_url'] for l in leads}
    count = 0
    dups = 0
    
    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            url = row.get('source_url', '')
            if url in existing_urls:
                dups += 1
                continue
            
            lead = {
                "id": str(uuid.uuid4())[:8],
                "source": "csv_import",
                "listing_url": url,
                "seller_name": row.get('seller_name', 'Unknown'),
                "title": row.get('title', 'No Title'),
                "price": row.get('price', '$0'),
                "city": row.get('location', 'Unknown'),
                "state": "FL",
                "boat_type": row.get('boat_type', 'sailboat'),
                "description": row.get('description', ''),
                "image_url": row.get('image_url', ''),
                "permission_status": "new",
                "created_at": datetime.now().isoformat(),
                "updated_at": datetime.now().isoformat()
            }
            leads.append(lead)
            existing_urls.add(url)
            count += 1
    
    save_json(LEADS_FILE, leads)
    print(f"Imported: {count}, Duplicates skipped: {dups}")

def import_json(filepath):
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return
    
    with open(filepath, 'r', encoding='utf-8') as f:
        new_leads = json.load(f)
    
    leads = load_json(LEADS_FILE)
    existing_urls = {l['listing_url'] for l in leads}
    count = 0
    dups = 0
    
    for item in new_leads:
        url = item.get('source_url', '')
        if url in existing_urls:
            dups += 1
            continue
        
        item['id'] = str(uuid.uuid4())[:8]
        item['permission_status'] = item.get('permission_status', 'new')
        item['created_at'] = datetime.now().isoformat()
        item['updated_at'] = datetime.now().isoformat()
        leads.append(item)
        existing_urls.add(url)
        count += 1
    
    save_json(LEADS_FILE, leads)
    print(f"Imported: {count}, Duplicates skipped: {dups}")

def list_new():
    leads = load_json(LEADS_FILE)
    new_leads = [l for l in leads if l['permission_status'] == 'new']
    if not new_leads:
        print("No new leads.")
        return
    for l in new_leads:
        print(f"[{l['id']}] {l['title']} - {l['price']} ({l['city']})")

def send_to_leads():
    print("All imported items are already in leads.json.")
    print("Use 'lead_manager.py approve' to process them.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python boat_discovery.py [import-csv|import-json|list-new|send-to-leads] [file]")
    elif sys.argv[1] == "import-csv" and len(sys.argv) > 2:
        import_csv(sys.argv[2])
    elif sys.argv[1] == "import-json" and len(sys.argv) > 2:
        import_json(sys.argv[2])
    elif sys.argv[1] == "list-new":
        list_new()
    elif sys.argv[1] == "send-to-leads":
        send_to_leads()
