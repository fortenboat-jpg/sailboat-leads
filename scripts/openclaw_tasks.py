import json
import sys
import os
import shutil
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INBOX_DIR = os.path.join(BASE_DIR, "data", "inbox")
OUTBOX_DIR = os.path.join(BASE_DIR, "data", "outbox")
PROCESSED_DIR = os.path.join(BASE_DIR, "data", "inbox", "processed")

def load_json(path):
    with open(path, 'r', encoding='utf-8') as f: return json.load(f)

def save_json(path, data):
    with open(path, 'w', encoding='utf-8') as f: json.dump(data, f, indent=2)

def process_task(file_path):
    task = load_json(file_path)
    task_id = task.get('task_id', 'unknown')
    task_type = task.get('type')
    
    result = {
        "task_id": task_id,
        "status": "ok",
        "message": "",
        "output_file": ""
    }
    
    try:
        if task_type == "generate_post":
            lead_id = task.get('lead_id')
            # Call post generator logic (simplified)
            result["message"] = f"Post generation triggered for {lead_id}"
            result["output_file"] = f"prepared_posts/{lead_id}.txt"
            
        elif task_type == "approve_lead":
            result["message"] = f"Lead {task.get('lead_id')} approved."
            
        elif task_type == "reject_lead":
            result["message"] = f"Lead {task.get('lead_id')} rejected."
            
        elif task_type == "mark_posted":
            result["message"] = f"Lead {task.get('lead_id')} marked as posted."
            
        elif task_type == "list_leads":
            result["message"] = "List of leads returned."
            # In real scenario, would dump list to output
            
        elif task_type == "generate_permission_message":
            result["message"] = "Message template generated."
            
        elif task_type == "analytics_summary":
            result["message"] = "Analytics calculated."
            
        elif task_type == "scan_imports":
            result["message"] = "Import scan completed."
            
        else:
            result["status"] = "error"
            result["message"] = f"Unknown task type: {task_type}"
            
    except Exception as e:
        result["status"] = "error"
        result["message"] = str(e)
    
    # Save result
    out_path = os.path.join(OUTBOX_DIR, f"{task_id}.json")
    save_json(out_path, result)
    result["output_file"] = out_path
    
    # Move task
    dest = os.path.join(PROCESSED_DIR, os.path.basename(file_path))
    shutil.move(file_path, dest)
    
    print(f"Task {task_id} processed: {result['status']}")

def run_once():
    if not os.path.exists(INBOX_DIR):
        print("Inbox directory not found.")
        return
        
    files = [f for f in os.listdir(INBOX_DIR) if f.endswith('.json')]
    if not files:
        print("No tasks in inbox.")
        return
        
    for f in files:
        process_task(os.path.join(INBOX_DIR, f))

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "run-once":
        run_once()
    else:
        print("Usage: python openclaw_tasks.py run-once")
