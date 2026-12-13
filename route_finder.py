# Municipality Route Finder: Rosario, Northern Samar
# A simple graph project using BFS and DFS.

from collections import deque

# Each location is a node. Connected locations are represented as edges.
# This is a simplified sample network for school purposes, not an exact road map.

graph = {
    "Municipal Hall (Poblacion)": [
        "Rosario Central School", "Our Lady of the Holy Rosary Church",
        "Poblacion Barangay Center"
    ],
    "Rosario Central School": [
        "Municipal Hall (Poblacion)", "Public Market (sample location)",
        "Commonwealth Barangay Center"
    ],
    "Our Lady of the Holy Rosary Church": [
        "Municipal Hall (Poblacion)", "Public Market (sample location)"
    ],
    "Poblacion Barangay Center": [
        "Municipal Hall (Poblacion)", "Salhag Barangay Center"
    ],
    "Public Market (sample location)": [
        "Rosario Central School", "Our Lady of the Holy Rosary Church",
        "Commonwealth Barangay Center"
    ],
    "Commonwealth Barangay Center": [
        "Rosario Central School", "Public Market (sample location)",
        "Rosario National High School", "Buenavista Barangay Center"
    ],
    "Rosario National High School": [
        "Commonwealth Barangay Center", "Buenavista Barangay Center"
    ],
    "Buenavista Barangay Center": [
        "Commonwealth Barangay Center", "Rosario National High School",
        "Guindaulan Barangay Center"
    ],
    "Guindaulan Barangay Center": [
        "Buenavista Barangay Center", "San Lorenzo Barangay Center"
    ],
    "San Lorenzo Barangay Center": [
        "Guindaulan Barangay Center", "Salhag Barangay Center"
    ],
    "Salhag Barangay Center": [
        "San Lorenzo Barangay Center", "Poblacion Barangay Center",
        "Ligaya Barangay Center"
    ],
    "Ligaya Barangay Center": [
        "Salhag Barangay Center", "Bantolinao Barangay Center"
    ],
    "Bantolinao Barangay Center": [
        "Ligaya Barangay Center", "Jamoog Barangay Center"
    ],
    "Jamoog Barangay Center": [
        "Bantolinao Barangay Center", "Kailingan Barangay Center"
    ],
    "Kailingan Barangay Center": [
        "Jamoog Barangay Center"
    ],
    # Aguada is intentionally isolated to demonstrate an unsuccessful search.
    "Aguada Barangay Center": []
}


def bfs(start, destination):
    queue = deque([[start]])
    visited = [start]

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == destination:
            return path

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.append(neighbor)
                new_path = path + [neighbor]
                queue.append(new_path)

    return None


def dfs(start, destination):
    stack = [[start]]
    visited = []

    while stack:
        path = stack.pop()
        current = path[-1]

        if current == destination:
            return path

        if current not in visited:
            visited.append(current)

            # Reverse keeps the displayed search order easier to follow.
            for neighbor in reversed(graph[current]):
                if neighbor not in visited:
                    new_path = path + [neighbor]
                    stack.append(new_path)

    return None


def show_locations():
    print("\nAVAILABLE LOCATIONS")
    print("-------------------")
    for number, place in enumerate(graph.keys(), start=1):
        print(f"{number}. {place}")


def choose_location(message):
    locations = list(graph.keys())

    while True:
        choice = input(message).strip()

        # The user can enter either the location number or its exact name.
        if choice.isdigit():
            number = int(choice)
            if 1 <= number <= len(locations):
                return locations[number - 1]

        for place in locations:
            if choice.lower() == place.lower():
                return place

        print("Invalid location. Please choose a number from the list or enter the exact name.")


def main():
    print("==============================================")
    print(" MUNICIPALITY ROUTE FINDER")
    print(" Rosario, Northern Samar")
    print("==============================================")

    while True:
        show_locations()
        start = choose_location("\nEnter starting point: ")
        destination = choose_location("Enter destination: ")

        print("\nChoose an algorithm:")
        print("1. Breadth-First Search (BFS)")
        print("2. Depth-First Search (DFS)")

        algorithm = input("Enter your choice (1 or 2): ").strip()

        if algorithm == "1":
            route = bfs(start, destination)
            algorithm_name = "BFS"
        elif algorithm == "2":
            route = dfs(start, destination)
            algorithm_name = "DFS"
        else:
            print("Invalid algorithm choice. Please enter 1 or 2.")
            continue

        print(f"\nSelected algorithm: {algorithm_name}")

        if route:
            print("Route found:")
            print(" -> ".join(route))
            print("Number of connections:", len(route) - 1)
        else:
            print("No route found between the selected locations.")

        again = input("\nDo you want to search again? (y/n): ").strip().lower()
        if again != "y":
            print("\nThank you for using Rosario Municipality Route Finder!")
            break


if __name__ == "__main__":
    main()
