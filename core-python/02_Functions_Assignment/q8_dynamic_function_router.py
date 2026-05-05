# Problem 8: Dynamic Function Router
# Dynamically invoke functions based on command names using a dispatcher dict.

def create(data):
    return f"Record created with data: {data}"

def delete(data):
    return f"Record with ID {data.get('id')} deleted."

def update(data):
    return f"Record with ID {data.get('id')} updated."

def router(task_type, data):
    dispatch = {
        "create": create,
        "delete": delete,
        "update": update,
    }
    func = dispatch.get(task_type)
    if func:
        return func(data)
    return "Unknown task type."

task_type = "delete"
data = {"id": 42}
print(router(task_type, data))  # Expected: Record with ID 42 deleted.
