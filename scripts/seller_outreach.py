import json
import sys
import os
from datetime import datetime
import uuid

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SELLERS_FILE = os.path.join(BASE_DIR, "data", "sellers.json")
TEMPLATE_FILE = os.path.join(BASE_DIR, "templates", "seller_permission_message.txt")

def load_data():
    if not os.path.exists(SELLERS_FILE):
        return []
    with open(SELLERS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_data(data):
    with open(SELLERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def load_template():
    if os.path.exists(TEMPLATE_FILE):
        with open(TEMPLATE_FILE, 'r', encoding='utf-8') as f:
            return f.read()
    return "Default message template not found."

def add_seller():
    print("=== Add New Seller ===")
    seller_id = str(uuid.uuid4())[:8]
    name = input("Seller Name: ")
    url = input("Marketplace URL: ")
    
    seller = {
        "seller_id": seller_id,
        "name": name,
        "marketplace_url": url,
        "contact_method": "facebook",
        "status": "new",
        "first_contact_at": None,
        "last_contact_at": None,
        "notes": ""
    }
    
    data = load_data()
    data.append(seller)
    save_data(data)
    print(f"Seller added with ID: {seller_id}")

def list_sellers():
    data = load_data()
    if not 
        print("No sellers found.")
        return
    print(f"{'ID':<10} {'Name':<20} {'Status':<15} {'Last Contact':<20}")
    print("-" * 70)
    for s in 
        last_c = s.get('last_contact_at', 'Never')[:10] if s.get('last_contact_at') else 'Never'
        print(f"{s['seller_id']:<10} {s['name'][:19]:<20} {s['status']:<15} {last_c:<20}")

def update_status(seller_id, new_status):
    data = load_data()
    found = False
    now = datetime.now().isoformat()
    for s in 
        if s['seller_id'] == seller_id:
            s['status'] = new_status
            s['last_contact_at'] = now
            if new_status == "contacted" and not s['first_contact_at']:
                s['first_contact_at'] = now
            found = True
            break
    
    if found:
        save_data(data)
        print(f"Seller {seller_id} updated to: {new_status}")
    else:
        print(f"Seller {seller_id} not found.")

def generate_message(seller_id=None):
    template = load_template()
    if seller_id:
        data = load_data()
        for s in data:
            if s['seller_id'] == seller_id:
                print(f"Message for {s['name']}:")
                print("-" * 30)
                print(template)
                return
        print("Seller not found.")
    else:
        print("Generic Message Template:")
        print("-" * 30)
        print(template)

def main():
    if len(sys.argv) < 2:
        print("Usage: python seller_outreach.py [add|list|approve|reject|message] [id]")
        return

    cmd = sys.argv[1]
    
    if cmd == "add":
        add_seller()
    elif cmd == "list":
        list_sellers()
    elif cmd == "approve" and len(sys.argv) > 2:
        update_status(sys.argv[2], "approved")
    elif cmd == "reject" and len(sys.argv) > 2:
        update_status(sys.argv[2], "rejected")
    elif cmd == "message":
        sid = sys.argv[2] if len(sys.argv) > 2 else None
        generate_message(sid)
    else:
        print("Invalid command.")

if __name__ == "__main__":
    main()
