import frappe

def get_context(context):
    context.tasks = frappe.get_all('Task', 
        fields=['name', 'title', 'status', 'due_date', 'priority'],
        order_by='creation desc'
    )
    return context