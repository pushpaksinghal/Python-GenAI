# Problem 1: Dynamic Function Dispatcher
# Create a dispatcher that maps operation names to function calls.

def create(data): return f"Record created: {data}"
def delete(data): return f"Record with ID {data['id']} deleted."
def update(data): return f"Record with ID {data['id']} updated."

def dispatcher(task_type, data):
    operations = {"create": create, "delete": delete, "update": update}
    return operations.get(task_type, lambda d: "Unknown operation")(data)

print(dispatcher("delete", {"id": 42}))
