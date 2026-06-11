import json
import sys
import os
from datetime import datetime
import uuid

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEADS_FILE = os.path.join(BASE_DIR, "data", "leads.json")

def load_data():
    if not os.path.exists(LEADS_FILE):
        return []
    with open(LEADS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_data(data):
    with open(LEADS_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def add_lead():
    print("=== Add New Lead ===")
    lead_id = str(uuid.uuid4())[:8]
    title = input("Title: ")
    price = input("Price: ")
    city = input("City: ")
    source_url = input("Listing URL: ")
    seller_name = input("Seller Name: ")
    
    lead = {
        "id": lead_id,
        "source": "manual",
        "listing_url": source_url,
        "seller_name": seller_name,
        "title": title,
        "price": price,
        "city": city,
        "state": "FL",
        "boat_type": "sailboat",
        "description": input("Description: "),
        "image_url": "",
        "permission_status": "new",
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat()
    }
    
    data = load_data()
    # Deduplication check
    for item in 
        if item.get("listing_url") == source_url:
            print(f"Error: Lead with this URL already exists (ID: {item['id']})")
            return
    
    data.append(lead)
    save_data(data)
    print(f"Lead added successfully with ID: {lead_id}")

def list_leads():
    data = load_data()
    if not 
        print("No leads found.")
        return
    print(f"{'ID':<10} {'Title':<25} {'Price':<10} {'Status':<15}")
    print("-" * 65)
    for lead in 
        print(f"{lead['id']:<10} {lead['title'][:24]:<25} {lead['price']:<10} {lead['permission_status']:<15}")

def update_status(lead_id, new_status):
    data = load_data()
    found = False
    for lead in data:
        if lead['id'] == lead_id:
            lead['permission_status'] = new_status
            lead['updated_at'] = datetime.now().isoformat()
            found = True
            break
    
    if found:
        save_data(data)
        print(f"Lead {lead_id} status updated to: {new_status}")
    else:
        print(f"Lead {lead_id} not found.")

def main():
    if len(sys.argv) < 2:
        print("Usage: python lead_manager.py [add|list|approve|reject|mark-posted] [id]")
        return

    cmd = sys.argv[1]
    
    if cmd == "add":
        add_lead()
    elif cmd == "list":
        list_leads()
    elif cmd == "approve" and len(sys.argv) > 2:
        update_status(sys.argv[2], "approved")
    elif cmd == "reject" and len(sys.argv) > 2:
        update_status(sys.argv[2], "rejected")
    elif cmd == "mark-posted" and len(sys.argv) > 2:
        update_status(sys.argv[2], "posted")
    else:
        print("Invalid command or missing arguments.")

if __name__ == "__main__":
    main()
