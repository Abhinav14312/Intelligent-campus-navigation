from navigation import dijkstra

class ScheduleAgent:
    def __init__(self, time_left):
        self.time_left = time_left

    def is_urgent(self):
        return self.time_left < 5

class NavigationAgent:
    def __init__(self, graph):
        self.graph = graph

    def find_route(self, start, end):
        return dijkstra(self.graph, start, end)