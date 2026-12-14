# Custom Exception
class MaxOrdersExceeded(Exception):
    pass
# Parent Class
class DeliveryAgent:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
        self.orders = []
    # Assign Order Method
    def assign_order(self, order_id):
        if len(self.orders) >= 5:
            raise MaxOrdersExceeded("Maximum 5 orders allowed!")
        self.orders.append(order_id)
        print("Order assigned successfully:", order_id)
# Child Class
class SeniorAgent(DeliveryAgent):
    def __init__(self, name, phone, performance_score):
        super().__init__(name, phone)
        self.performance_score = float(performance_score)
    # Method Overriding
    def assign_order(self, order_id):
        print("Agent Performance Score:", self.performance_score)
        super().assign_order(order_id)
# Create Agent Objects
agent1 = DeliveryAgent("Rahul", "9876543210")
agent2 = SeniorAgent("Amit", "9876543211", 9.5)
# Function to Assign Order and Log Details
def process_order(agent, order_id):
    file = None
    try:
        # Open File in Append Mode
        file = open("agents_log.txt", "a")
        # Assign Order
        agent.assign_order(order_id)
        # Write Assignment Details
        file.write(
            f"Agent: {agent.name}, "
            f"Phone: {agent.phone}, "
            f"Order ID: {order_id}, "
            f"Status: Assigned\n"
        )
    except MaxOrdersExceeded as e:
        print("Error:", e)
        file = open("agents_log.txt", "a")
        file.write(
            f"Agent: {agent.name}, "
            f"Order ID: {order_id}, "
            f"Error: {e}\n"
        )
    except Exception as e:
        print("Something went wrong:", e)
    finally:
        if file is not None:
            file.close()
        print("File closed.")
# Assign Orders
print("\n========== DELIVERY AGENT MANAGER ==========")
process_order(agent1, "ORD101")
process_order(agent1, "ORD102")
process_order(agent1, "ORD103")
process_order(agent1, "ORD104")
process_order(agent1, "ORD105")
process_order(agent1, "ORD106")
print("\n========== SENIOR AGENT ==========")
process_order(agent2, "ORD201")
process_order(agent2, "ORD202")
