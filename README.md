# MUNICIPALITY ROUTE FINDER
## Rosario, Northern Samar

### 1. Project Description

The Municipality Route Finder is a simple Python console application that finds a route between two selected locations in Rosario, Northern Samar.

This project uses a graph to represent different locations and their connections. It implements two graph traversal algorithms: Breadth-First Search (BFS) and Depth-First Search (DFS).

The user can choose a starting point, destination, and algorithm. The program will then display a possible route if a connection exists.

### 2. Project Objectives

- To create a route finder based on Rosario, Northern Samar.
- To represent locations using a graph.
- To implement BFS and DFS algorithms.
- To allow users to select their starting point and destination.
- To display a valid route between locations.
- To handle searches where no route exists.

### 3. Municipality and Locations

The project models selected locations in Rosario, Northern Samar.

The graph contains 16 locations:

1. Municipal Hall (Poblacion)
2. Rosario Central School
3. Our Lady of the Holy Rosary Church
4. Poblacion Barangay Center
5. Public Market (sample location)
6. Commonwealth Barangay Center
7. Rosario National High School
8. Buenavista Barangay Center
9. Guindaulan Barangay Center
10. San Lorenzo Barangay Center
11. Salhag Barangay Center
12. Ligaya Barangay Center
13. Bantolinao Barangay Center
14. Jamoog Barangay Center
15. Kailingan Barangay Center
16. Aguada Barangay Center

**Note:** The graph uses simplified sample connections for educational purposes. These connections are not verified actual roads in Rosario. Aguada is intentionally isolated to test unsuccessful searches.

### 4. Graph Representation

The project uses an undirected graph represented by a Python dictionary.

- Nodes represent locations.
- Edges represent connections between locations.
- An adjacency list stores the connected locations.

Each connection is treated as a two-way connection.

### 5. Algorithms Used

**A. Breadth-First Search (BFS)**

BFS explores nearby locations first before moving to the next level. It uses a queue to store locations that need to be visited.

It can find a route with the fewest connections in an unweighted graph.

**B. Depth-First Search (DFS)**

DFS follows one path as far as possible before going back and exploring another path. It uses a stack to store locations.

It can find a valid route, but it does not guarantee the shortest route.

### 6. Technologies Used

- Programming Language: Python
- Data Structure: Graph
- Graph Representation: Adjacency List
- Algorithms: BFS and DFS
- Code Editor: Visual Studio Code
- Version Control: Git and GitHub

### 7. How to Run the Program

1. Install Python 3.
2. Download or clone the repository.
3. Open the project folder in Visual Studio Code.
4. Open the terminal.
5. Run the following command:

```bash
python route_finder.py
```

6. Select your starting location.
7. Enter your destination.
8. Choose an algorithm:

   - Enter `1` for BFS.
   - Enter `2` for DFS.

9. The program will display the route if one exists.

### 8. Sample Program Outputs

**Example 1: BFS Successful Route**

Starting Point: Municipal Hall (Poblacion)

Destination: Rosario National High School

Algorithm: BFS

```text
Selected algorithm: BFS

Route found:
Municipal Hall (Poblacion) ->
Rosario Central School ->
Commonwealth Barangay Center ->
Rosario National High School

Number of connections: 3
```

**Example 2: DFS Successful Route**

Starting Point: Municipal Hall (Poblacion)

Destination: Ligaya Barangay Center

Algorithm: DFS

```text
Selected algorithm: DFS

Route found:
Municipal Hall (Poblacion) ->
Rosario Central School ->
Public Market (sample location) ->
Commonwealth Barangay Center ->
Rosario National High School ->
Buenavista Barangay Center ->
Guindaulan Barangay Center ->
San Lorenzo Barangay Center ->
Salhag Barangay Center ->
Ligaya Barangay Center

Number of connections: 9
```

**Example 3: No Route Available**

Starting Point: Municipal Hall (Poblacion)

Destination: Aguada Barangay Center

Algorithm: BFS

```text
Selected algorithm: BFS

No route found between the selected locations.
```

### 9. Testing and Validation

| Test | Description | Expected Result |
|------|-------------|-----------------|
| Test 1 | BFS: Municipal Hall to Rosario National High School | Successful route |
| Test 2 | DFS: Municipal Hall to Ligaya | Successful route |
| Test 3 | Municipal Hall to Aguada | No route found |
| Test 4 | Enter invalid location | Invalid location message |
| Test 5 | Enter invalid algorithm | Invalid choice message |

The routes are checked using the connections stored in the graph.

### 10. Team Members and Contributions

| Team Member | Contribution |
|-------------|--------------|
| Shara F. Ada | Prepared the municipality locations and graph connections. |
| Raiza C. Cascano | Implemented the BFS algorithm. |
| Andrea Paula C. Mopas | Implemented the DFS algorithm and user interaction. |
| Aljhen L. Nabus | Tested the program and prepared the documentation. |


### 11. Project Files

```text
Rosario-Route-Finder/
│
├── route_finder.py
├── README.md
└── TESTING.txt
```

- `route_finder.py` - Contains the Python source code, graph data, BFS, DFS, and user interaction.
- `README.md` - Contains the project description, instructions, algorithms, and testing information.
- `TESTING.txt` - Contains the testing checklist.

### 12. Conclusion

The Municipality Route Finder helped us understand how graph data structures and traversal algorithms work.

By using BFS and DFS, we learned how to find possible routes between different locations. We also learned how to handle situations where no route is available.

This project gave us practical experience in Python programming, graph representation, and pathfinding algorithms.

### 13. References

- Department of Education, Schools Division of Northern Samar.
- The Old Churches - Our Lady of the Holy Rosary Church.
- Scene.ph - Rosario, Northern Samar municipality information.

---

**Project Name:** Municipality Route Finder

**Municipality:** Rosario, Northern Samar

**Language:** Python

**Algorithms:** Breadth-First Search (BFS) and Depth-First Search (DFS)
