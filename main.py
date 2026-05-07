import pandas as pd
from jinja2 import Template
import os
from datetime import datetime

# 1. Load Data
def run_automation():
    print(f"--- Email Automation System started at {datetime.now()} ---")
    
    try:
        contacts = pd.read_csv('data/contacts.csv')
        reminders = pd.read_csv('data/reminders.csv')
        
        #  To Read HTML Template
        with open('templates/reminder_email.html', 'r') as f:
            template_content = f.read()
        
        jinja_template = Template(template_content)

        # 2. Process each reminder
        for _, reminder in reminders.iterrows():
            if reminder['active'] == 1:
                contact = contacts[contacts['id'] == reminder['contact_id']].iloc[0]
                
                rendered_html = jinja_template.render(
                    name=contact['name'],
                    title=reminder['title']
                )

                # 3. Final Output Preview (Dry Run)
                print(f"\n[SENDING TO]: {contact['email']}")
                print(f"[SUBJECT]: Reminder for {reminder['title']}")
                print("-" * 30)
                print(rendered_html)
                print("-" * 30)
                print("Status: Success (Dry Run Mode)")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    run_automation()