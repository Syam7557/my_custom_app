import frappe
from frappe import _

@frappe.whitelist(allow_guest=True)
def get_tasks():
    """Get all tasks"""
    tasks = frappe.get_all('Task', 
        fields=['name', 'title', 'description', 'status', 'due_date', 'priority'],
        order_by='creation desc'
    )
    return tasks

@frappe.whitelist()
def create_task(title, description=None, status="Open", due_date=None, priority="Medium"):
    """Create a new task"""
    task = frappe.get_doc({
        'doctype': 'Task',
        'title': title,
        'description': description,
        'status': status,
        'due_date': due_date,
        'priority': priority
    })
    task.insert()
    return task.as_dict()

@frappe.whitelist()
def update_task_status(task_name, status):
    """Update task status"""
    task = frappe.get_doc('Task', task_name)
    task.status = status
    task.save()
    return task.as_dict()