import json
import sys
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEADS_FILE = os.path.join(BASE_DIR, "data", "leads.json")
OUTPUT_DIR = os.path.join(BASE_DIR, "output", "prepared_posts")
TG_TEMPLATE = os.path.join(BASE_DIR, "templates", "telegram_post.txt")
IG_TEMPLATE = os.path.join(BASE_DIR, "templates", "instagram_caption.txt")

def load_leads():
    with open(LEADS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def load_template(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def render_template(template, lead):
    result = template
    for key, value in lead.items():
        result = result.replace(f"{{{{{key}}}}}", str(value))
    return result

def generate_post(lead_id):
    leads = load_leads()
    lead = None
    for l in leads:
        if l['id'] == lead_id:
            lead = l
            break
    
    if not lead:
        print(f"Lead {lead_id} not found.")
        return

    tg_temp = load_template(TG_TEMPLATE)
    ig_temp = load_template(IG_TEMPLATE)
    
    tg_content = render_template(tg_temp, lead)
    ig_content = render_template(ig_temp, lead)
    
    output_text = f"=== TELEGRAM POST ===\n{tg_content}\n\n=== INSTAGRAM CAPTION ===\n{ig_content}\n"
    
    filename = f"{lead_id}.txt"
    filepath = os.path.join(OUTPUT_DIR, filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(output_text)
    
    print(f"Post generated successfully: {filepath}")
    print("\n--- Preview (Telegram) ---")
    print(tg_content)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python post_generator.py <lead_id>")
    else:
        generate_post(sys.argv[1])
