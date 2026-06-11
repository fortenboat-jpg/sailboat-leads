import json
import sys
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEADS_FILE = os.path.join(BASE_DIR, "data", "leads.json")
SELLERS_FILE = os.path.join(BASE_DIR, "data", "sellers.json")
HISTORY_FILE = os.path.join(BASE_DIR, "data", "import_history.json")
ANALYTICS_FILE = os.path.join(BASE_DIR, "data", "analytics.json")

def load_json(path):
    if not os.path.exists(path): return []
    with open(path, 'r', encoding='utf-8') as f: return json.load(f)

def calculate():
    leads = load_json(LEADS_FILE)
    sellers = load_json(SELLERS_FILE)
    history = load_json(HISTORY_FILE)
    
    total_leads = len(leads)
    total_sellers = len(sellers)
    
    status_counts = {}
    for l in leads:
        s = l.get('permission_status', 'unknown')
        status_counts[s] = status_counts.get(s, 0) + 1
    
    contacted = status_counts.get('message_sent', 0) + status_counts.get('approved', 0) + status_counts.get('rejected', 0)
    approved = status_counts.get('approved', 0)
    rejected = status_counts.get('rejected', 0)
    posted = status_counts.get('posted', 0)
    
    approval_rate = (approved / contacted * 100) if contacted > 0 else 0
    posted_rate = (posted / approved * 100) if approved > 0 else 0
    
    stats = {
        "total_leads": total_leads,
        "total_sellers": total_sellers,
        "contacted": contacted,
        "approved": approved,
        "rejected": rejected,
        "posted": posted,
        "approval_rate": round(approval_rate, 2),
        "posted_rate": round(posted_rate, 2),
        "generated_at": datetime.now().isoformat()
    }
    
    with open(ANALYTICS_FILE, 'w', encoding='utf-8') as f:
        json.dump(stats, f, indent=2)
        
    return stats

def show_summary():
    stats = calculate()
    print("=== ANALYTICS DASHBOARD ===")
    print(f"Total Leads Found:      {stats['total_leads']}")
    print(f"Total Sellers:          {stats['total_sellers']}")
    print(f"Requests Sent:          {stats['contacted']}")
    print(f"Approved:               {stats['approved']}")
    print(f"Rejected:               {stats['rejected']}")
    print(f"Published:              {stats['posted']}")
    print(f"Approval Rate:          {stats['approval_rate']}%")
    print(f"Posted Rate:            {stats['posted_rate']}%")

if __name__ == "__main__":
    show_summary()
