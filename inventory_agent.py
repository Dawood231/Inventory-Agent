from agents import Agent, Runner, function_tool
from gemini_config import model 
from openai.types.responses import ResponseTextDeltaEvent

inventory:list[dict] = []

@function_tool
def inventory_manage(action:str, item_name: str = None, quantity: int = None) -> dict:
    """
    Manage Inventory : Add, Remove, Update and Show Inventory.

    Args:
    action(str): "add", "remove", "update", "show".
    items_name(str): the item name.
    quantity(int): the quantity of item.

    Return:
    Updated Inventory List
    """

    global inventory

    if action == "add":
        item = {"item_name":item_name, "quantity": quantity}
        inventory.append(item)
        return "Added Successfully Message"

    elif action == "remove":
        if item_name is None:
            return "Item name is required to remove an item."
        inventory = [item for item in inventory if item["item_name"] != item_name]
        return "Removed Successfully Message"
    
    elif action == "update":
        if item_name is None or quantity is None:
            return "Item name and quantity are required to update an item."
        for item in inventory:
            if item["item_name"] == item_name:
                item["quantity"] = quantity
                return "Updated Successfully Message"
            else:
                return "Item not found in inventory."
    
    elif action == "show":
        if not inventory:
            return "Inventory is empty."
        
        return f"Inventory Items: {inventory}"

    else:
        return "Invalid action. Please use 'add', 'remove', 'update', or 'show'."

inventory_agent = Agent(
    name="Inventory Agent",
    instructions="""
    You are an inventory management agent.
    You are able to:
    - Add items to inventory
    - Remove items from inventory
    - Update item quantities from inventory
    - Show the items from inventory
    """,
    model=model,
    tools=[inventory_manage],
)

async def agent_response(input_text):
    response = Runner.run_streamed(
            inventory_agent,
            input=input_text,
    )

    async for event in response.stream_events():
        if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
            yield event.data.delta