import json
from agents import NavigationAgent as NavLogic

with open("campus.json") as f:
    campus = json.load(f)
def normalize_input(user_input):
    return user_input.strip().upper().replace("-", "").replace(" ", "")
class Message:
    def __init__(self, sender, receiver, content):
        self.sender = sender
        self.receiver = receiver
        self.content = content
class RouteAgent:
    def receive(self, message):
        print(f"\n[RouteAgent] Received from {message.sender}: {message.content}")

        start, end = message.content.split(",")

        nav = NavLogic(campus)
        cost, path = nav.find_route(start, end)

        if cost == float("inf"):
            reply_content = " No path found"
        else:
            
            steps = "\n".join([f"{i+1}. {loc}" for i, loc in enumerate(path)])
            reply_content = f" Route:\n{steps}\n\n⏱ Total Time: {cost} minutes"

        return Message("RouteAgent", message.sender, reply_content)
class NavigationAgent:
    def __init__(self, route_agent):
        self.route_agent = route_agent

    def request_route(self, start, end):
        msg = Message("NavigationAgent", "RouteAgent", f"{start},{end}")

        print("\n[NavigationAgent] Sending request...")

        reply = self.route_agent.receive(msg)

        print("\n[NavigationAgent] Received reply:")
        print(reply.content)
def run_system():
    print("\n--- Intelligent Campus Navigation (Agent-Based) ---\n")

    print("Available Locations:")
    print(", ".join(campus.keys()))

    start = normalize_input(input("\nEnter Start Location: "))
    end = normalize_input(input("Enter Destination: "))

    if start not in campus or end not in campus:
        print(" Invalid location!")
        return

    route_agent = RouteAgent()
    nav_agent = NavigationAgent(route_agent)

    nav_agent.request_route(start, end)


if __name__ == "__main__":
    run_system()