# BFS CODE
G = nx.Graph({
    "Research": ["Development", "Analytics", "Innovation"],
    "Development": ["Research", "Quality Assurance", "IT Support"],
    "Analytics": ["Research", "Marketing", "Finance"],
    "Innovation": ["Research", "Design", "Strategy"],
    "Quality Assurance": ["Development", "Production"],
    "IT Support": ["Development", "HR", "Logistics"],
    "Finance": ["Analytics", "Procurement"],
    "Marketing": ["Analytics", "Sales", "Design"],
    "Design": ["Innovation", "Marketing"],
    "Strategy": ["Innovation", "Procurement"],
    "Procurement": ["Finance", "Strategy", "Logistics"],
    "Production": ["Quality Assurance", "Logistics"],
    "HR": ["IT Support", "Admin"],
    "Admin": ["HR", "Logistics"],
    "Logistics": ["IT Support", "Procurement", "Production", "Admin"],
    "Sales": ["Marketing", "Customer Support"],
    "Customer Support": ["Sales"]
})
start = "Research"
end = "Customer Support"
path = nx.shortest_path(G, source=start, target=end)
print("Shortest collaboration path:")
print(" -> ".join(path))
pos = nx.spring_layout(G, seed=42)
plt.figure(figsize=(10, 8))
nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=2000, font_weight='bold')
nx.draw_networkx_nodes(G, pos, nodelist=path, node_color='orange')
nx.draw_networkx_edges(G, pos, edgelist=list(zip(path, path[1:])), edge_color='red', width=2)
plt.title("Department Collaboration Network")
plt.show()
























# DFS CODE
import networkx as nx
import matplotlib.pyplot as plt

# (i) Given dataset (Adjacency List Representation)
department_hierarchy_graph = {
    "Director": ["Finance", "Technology", "Operations"],
    "Finance": ["Budgeting", "Accounting"],
    "Technology": ["Software", "Hardware", "Cybersecurity"],
    "Operations": ["Logistics", "Procurement"],
    "Budgeting": ["Planning", "Audit"],
    "Accounting": [],
    "Software": ["AI Lab", "Web Development"],
    "Cybersecurity": [],
    "Hardware": ["R&D"],
    "Logistics": ["Domestic", "International"],
    "Procurement": ["Vendors"],
    "Planning": [],
    "Audit": [],
    "AI Lab": [],
    "Web Development": [],
    "R&D": [],
    "Domestic": [],
    "International": [],
    "Vendors": []
}

# (ii) DFS Function
def dfs_path(graph, start, goal, path=None):
    if path is None:
        path = []
    path = path + [start]
    if start == goal:
        return path
    if start not in graph:
        return None
    for node in graph[start]:
        if node not in path:
            newpath = dfs_path(graph, node, goal, path)
            if newpath:
                return newpath
    return None

# Example usage:
start_dept = "Director"
target_dept = "R&D"

dfs_result = dfs_path(department_hierarchy_graph, start_dept, target_dept)
print("DFS Path from", start_dept, "to", target_dept, ":", dfs_result)

# (iii) Visualize the Graph
G = nx.DiGraph()

for dept, subdepts in department_hierarchy_graph.items():
    for sub in subdepts:
        G.add_edge(dept, sub)

pos = nx.spring_layout(G, seed=42)

# Draw the full hierarchy
plt.figure(figsize=(10, 8))
nx.draw(G, pos, with_labels=True, node_color="lightblue", node_size=2000, font_size=9, font_weight='bold', arrows=True)

# Highlight the DFS path
if dfs_result:
    path_edges = list(zip(dfs_result, dfs_result[1:]))
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=3)
    nx.draw_networkx_nodes(G, pos, nodelist=dfs_result, node_color='orange')

plt.title(f"Department Hierarchy and DFS Path ({start_dept} → {target_dept})", fontsize=12)
plt.show()






# UCS
import networkx as nx
import matplotlib.pyplot as plt

# Your original graph definition (unweighted, so cost = 1 for all edges)
G = nx.Graph({
    "Research": ["Development", "Analytics", "Innovation"],
    "Development": ["Research", "Quality Assurance", "IT Support"],
    "Analytics": ["Research", "Marketing", "Finance"],
    "Innovation": ["Research", "Design", "Strategy"],
    "Quality Assurance": ["Development", "Production"],
    "IT Support": ["Development", "HR", "Logistics"],
    "Finance": ["Analytics", "Procurement"],
    "Marketing": ["Analytics", "Sales", "Design"],
    "Design": ["Innovation", "Marketing"],
    "Strategy": ["Innovation", "Procurement"],
    "Procurement": ["Finance", "Strategy", "Logistics"],
    "Production": ["Quality Assurance", "Logistics"],
    "HR": ["IT Support", "Admin"],
    "Admin": ["HR", "Logistics"],
    "Logistics": ["IT Support", "Procurement", "Production", "Admin"],
    "Sales": ["Marketing", "Customer Support"],
    "Customer Support": ["Sales"]
})

start_node = "Research"
goal_node = "Customer Support" # Define a target/goal node for the search

# Find the shortest path (UCS with cost 1 per edge)
try:
    ucs_path = nx.shortest_path(G, source=start_node, target=goal_node)
    ucs_path_length = nx.shortest_path_length(G, source=start_node, target=goal_node)
except nx.NetworkXNoPath:
    ucs_path = []
    ucs_path_length = 0

print(f"Start Node: {start_node}")
print(f"Goal Node: {goal_node}")
print("Uniform Cost Search (Shortest Path) Result:")
print(f"Path: {' -> '.join(ucs_path)}")
print(f"Cost (Length): {ucs_path_length}")

# --- Visualization for UCS/Shortest Path ---
pos = nx.spring_layout(G, seed=42)
plt.figure(figsize=(10, 8))

# Draw the full graph
nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=2000, font_weight='bold', edge_color='gray')

# Highlight the path nodes and edges
if ucs_path:
    # Highlight path nodes in orange
    nx.draw_networkx_nodes(G, pos, nodelist=ucs_path, node_color='orange', node_size=2000)
    
    # Highlight path edges in red
    path_edges = list(zip(ucs_path, ucs_path[1:]))
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=3)

plt.title(f"Uniform Cost Search (Shortest Path) from {start_node} to {goal_node}")
plt.show()








# WUMPUS WORLD IN PYTHON 
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

rows = ["A", "B", "C", "D"]
cols = ["1", "2", "3", "4"]
cells = [r + c for r in rows for c in cols]

start = "A1"
goal = "B2"
wumpus = "B1"
pits = {"C3", "D3"}
obstacles = set(pits) | {wumpus}

G = nx.Graph()
for cell in cells:
    if cell not in obstacles:
        G.add_node(cell)

def neighbors(cell):
    r = rows.index(cell[0])
    c = cols.index(cell[1])
    dirs = [(1,0),(-1,0),(0,1),(0,-1)]
    out = []
    for dr,dc in dirs:
        nr, nc = r+dr, c+dc
        if 0 <= nr < len(rows) and 0 <= nc < len(cols):
            out.append(rows[nr] + cols[nc])
    return out

for cell in cells:
    if cell not in obstacles:
        for nbr in neighbors(cell):
            if nbr not in obstacles:
                G.add_edge(cell, nbr)

pos = {}
for i, r in enumerate(rows):
    for j, c in enumerate(cols):
        pos[r+c] = (j, len(rows)-1 - i)

def dfs_search(graph, start, goal):
    if start in obstacles:
        raise ValueError("Start is an obstacle")
    if goal in obstacles:
        raise ValueError("Goal is an obstacle")

    stack = [start]
    visited = set()
    parent = {start: None}

    yield {'current': None, 'stack': list(stack), 'visited': set(visited), 'parent': dict(parent), 'found': False}

    while stack:
        current = stack.pop()
        if current in visited:
            yield {'current': current, 'stack': list(stack), 'visited': set(visited), 'parent': dict(parent), 'found': False}
            continue

        visited.add(current)
        yield {'current': current, 'stack': list(stack), 'visited': set(visited), 'parent': dict(parent), 'found': False}

        if current == goal:
            path = []
            n = goal
            while n is not None:
                path.append(n)
                n = parent.get(n)
            path.reverse()
            yield {'current': current, 'stack': list(stack), 'visited': set(visited), 'parent': dict(parent), 'found': True, 'path': path}
            return

        nbrs = [n for n in sorted(graph.neighbors(current)) if n not in visited]
        for nbr in reversed(nbrs):
            if nbr not in parent:
                parent[nbr] = current
            stack.append(nbr)
            yield {'current': current, 'stack': list(stack), 'visited': set(visited), 'parent': dict(parent), 'found': False}

    yield {'current': None, 'stack': [], 'visited': set(visited), 'parent': dict(parent), 'found': False, 'path': None}
    return

def visualize_steps(graph, pos, states, obstacles, goal, pause_time=0.6, node_size=1200):
    plt.ion()
    fig, ax = plt.subplots(figsize=(6,6))
    ax.set_xticks([])
    ax.set_yticks([])
    step_count = 0

    for s in states:
        step_count += 1
        ax.clear()
        ax.set_title(f"DFS Step {step_count}  |  current: {s.get('current')}", fontsize=12)
        ax.set_xticks([])
        ax.set_yticks([])

        stack = list(s.get('stack', []))
        visited = set(s.get('visited', []))
        parent = s.get('parent', {})
        found = s.get('found', False)
        path = s.get('path', None)

        safe_cells = [c for c in cells if c not in obstacles]
        remaining = [c for c in safe_cells if c not in visited and c not in stack and c != s.get('current') and c != goal]
        if remaining:
            nx.draw_networkx_nodes(graph, pos, nodelist=remaining, node_color="lightgray", node_size=node_size, ax=ax)

        if obstacles:
            nx.draw_networkx_nodes(graph, pos, nodelist=list(obstacles), node_color="black", node_size=node_size, node_shape="s", ax=ax)

        if stack:
            frontier_nodes = [n for n in stack if n in graph.nodes()]
            nx.draw_networkx_nodes(graph, pos, nodelist=frontier_nodes, node_color="gold", node_size=node_size, ax=ax)

        if visited:
            visited_nodes = [n for n in visited if n in graph.nodes()]
            nx.draw_networkx_nodes(graph, pos, nodelist=visited_nodes, node_color="skyblue", node_size=node_size, ax=ax)

        current = s.get('current')
        if current and current in graph.nodes():
            nx.draw_networkx_nodes(graph, pos, nodelist=[current], node_color="orange", node_size=node_size, ax=ax)

        if goal not in obstacles:
            nx.draw_networkx_nodes(graph, pos, nodelist=[goal], node_color="green", node_size=node_size, ax=ax)

        nx.draw_networkx_edges(graph, pos, ax=ax)
        labels = {c: c for c in cells}
        nx.draw_networkx_labels(graph, pos, labels=labels, font_size=10, font_weight="bold", ax=ax)

        if found and path:
            path_edges = list(zip(path, path[1:]))
            nx.draw_networkx_edges(graph, pos, edgelist=path_edges, edge_color="red", width=4, ax=ax)
            nx.draw_networkx_nodes(graph, pos, nodelist=path, node_color="red", node_size=node_size*0.8, ax=ax)

        ax.text(0.5, -0.06,
                "green=goal  orange=current  gold=stack  skyblue=visited  black=obstacle  red=path",
                transform=ax.transAxes, ha='center', fontsize=8)

        plt.pause(pause_time)

    plt.ioff()
    plt.show()

states = dfs_search(G, start, goal)
visualize_steps(G, pos, states, obstacles=obstacles, goal=goal, pause_time=0.6)





# prolog graph type question 
'''
% ---------------------------------------------------
% FACTS
% ---------------------------------------------------

person(alice).
person(bob).
person(charlie).
person(diana).
person(eve).
person(frank).

likes(alice, swimming).
likes(bob, tennis).
likes(charlie, swimming).
likes(diana, tennis).
likes(eve, guitar).
likes(frank, swimming).

works_at(alice, alphatech).
works_at(bob, alphatech).
works_at(charlie, betacorp).
works_at(diana, alphatech).
works_at(eve, betacorp).
works_at(frank, alphatech).

parent(alice, bob).
parent(charlie, diana).

knows(alice, bob).
knows(bob, charlie).
knows(charlie, diana).
knows(diana, eve).
knows(eve, frank).
knows(bob, eve).
knows(alice, diana).

mentors(charlie, eve).
mentors(bob, frank).

manages(alice, bob).
manages(diana, frank).

% ---------------------------------------------------
% RULES
% ---------------------------------------------------

hobby(Person, Activity) :- likes(Person, Activity).

employee(Person, Company) :- works_at(Person, Company).

knows_person(X, Y) :- knows(X, Y).

plays(Person, Sport) :- likes(Person, Sport).

child(X, Y) :- parent(Y, X).

professional_mentor(X, Y) :-
    works_at(X, C),
    works_at(Y, C),
    mentors(X, Y).

team_manager(P, C) :-
    manages(P, _),
    works_at(P, C).

% ---------------------------------------------------
% QUERIES (copy these into the Prolog console)
% ---------------------------------------------------

% (a) Who likes swimming and works at AlphaTech?
% ?- likes(Person, swimming), works_at(Person, alphatech).

% (b) Who works at the same company as Alice and plays tennis?
% ?- works_at(Person, C), works_at(alice, C), likes(Person, tennis).

% (c) Who are parent/child related to Alice or Bob?
% ?- parent(alice, X) ; parent(bob, X).
% ?- parent(X, alice) ; parent(X, bob).

% (d) Who likes the same hobby as Bob?
% ?- likes(Person, Activity), likes(bob, Activity).

% (e) Who knows both Alice and Charlie?
% ?- knows(X, alice), knows(X, charlie).
'''









''' prolog question wumpus inference

------------------------------------------------------------
(i) PROPOSITIONAL LOGIC REPRESENTATION
------------------------------------------------------------

Atoms:
P(x,y)  : Pit in (x,y)
W(x,y)  : Wumpus in (x,y)
B(x,y)  : Breeze in (x,y)
S(x,y)  : Stench in (x,y)
G(x,y)  : Gold in (x,y)

Percepts:
¬B(1,1)
¬S(1,1)
B(1,2)
B(2,1)
S(2,2)


------------------------------------------------------------
(ii) RULES ENCODED IN PROPOSITIONAL LOGIC
------------------------------------------------------------

B(x,y) ↔ (P(x-1,y) ∨ P(x+1,y) ∨ P(x,y-1) ∨ P(x,y+1))

S(x,y) ↔ (W(x-1,y) ∨ W(x+1,y) ∨ W(x,y-1) ∨ W(x,y+1))


------------------------------------------------------------
(iii) INFERENCE BY RESOLUTION → SAFE CELLS
------------------------------------------------------------

From ¬B(1,1):
¬P(1,2)
¬P(2,1)

From ¬S(1,1):
¬W(1,2)
¬W(2,1)

From B(1,2):
P(1,3) ∨ P(2,2)

From B(2,1):
P(2,2) ∨ P(3,1)

From S(2,2):
W(2,3) ∨ W(3,2)

SAFE CELLS:
(1,1), (1,2), (2,1)


------------------------------------------------------------
(iv) PREDICATE LOGIC FORM
------------------------------------------------------------

B(x,y) ↔ ( P(x-1,y) ∨ P(x+1,y) ∨ P(x,y-1) ∨ P(x,y+1) ).

S(x,y) ↔ ( W(x-1,y) ∨ W(x+1,y) ∨ W(x,y-1) ∨ W(x,y+1) ).

Adjacent(x,y,u,v) :- |x-u| + |y-v| = 1.

Safe(x,y) :- ¬P(x,y) ∧ ¬W(x,y).


------------------------------------------------------------
(v) PROLOG KNOWLEDGE BASE + QUERY
------------------------------------------------------------

% percepts
breeze(1,2).
breeze(2,1).
stench(2,2).

% cells known safe from (1,1)
pit(1,1) :- false.
pit(1,2) :- false.
pit(2,1) :- false.
wumpus(1,1) :- false.
wumpus(1,2) :- false.
wumpus(2,1) :- false.

% pit inference
pit(1,3) :- breeze(1,2), \+ pit(1,1), \+ pit(2,2).
pit(2,2) :- breeze(1,2); breeze(2,1).
pit(3,1) :- breeze(2,1), \+ pit(1,1), \+ pit(2,2).

% wumpus inference
wumpus(2,3) :- stench(2,2), \+ wumpus(1,2), \+ wumpus(2,1).
wumpus(3,2) :- stench(2,2), \+ wumpus(1,2), \+ wumpus(2,1).

% unsafe definition
unsafe(X,Y) :- pit(X,Y).
unsafe(X,Y) :- wumpus(X,Y).

% safe definition
safe(X,Y) :- \+ unsafe(X,Y).

% query:
% ?- safe(X,Y).


------------------------------------------------------------
OUTPUT (SAFE CELLS)
------------------------------------------------------------

X = 1, Y = 1 ;
X = 1, Y = 2 ;
X = 2, Y = 1.


'''




















##
'''
% ----- Rules ----- prolog something 

hobby(Person, Activity) :- likes(Person, Activity), leisure(Activity).
works(Person, Company) :- employed(Person, Company), has_skill(Person, Skill), requires(Company, Skill).
knows(Person1, Person2) :- interacted_professionally(Person1, Person2).
knows(Person1, Person2) :- interacted_socially(Person1, Person2).
plays(Person, Sport) :- participates(Person, Sport).
parent(Person1, Person2) :- biological_parent(Person1, Person2).
parent(Person1, Person2) :- legal_parent(Person1, Person2).
mentors(Person1, Person2) :- works(Person1, Company), works(Person2, Company), professional_relation(Person1, Person2).
manages(Person, Team) :- works(Person, Company), leadership_role(Person, Team).

% ----- Facts -----

employed(alice, alphatech).
employed(bob, alphatech).
employed(charlie, betatech).
employed(dana, betatech).

has_skill(alice, programming).
has_skill(bob, management).
has_skill(charlie, research).
has_skill(dana, swimming).

requires(alphatech, programming).
requires(alphatech, management).
requires(betatech, research).
requires(betatech, swimming).

leisure(swimming).
leisure(painting).
leisure(tennis).
leisure(football).

likes(alice, tennis).
likes(bob, painting).
likes(charlie, swimming).
likes(dana, swimming).

participates(alice, tennis).
participates(charlie, football).

biological_parent(alice, charlie).
biological_parent(bob, charlie).

interacted_professionally(alice, bob).
interacted_socially(alice, charlie).
interacted_professionally(bob, dana).

% ----- Example Queries -----

% (a)
% ?- likes(Person, swimming), works(Person, alphatech).

% (b)
% ?- works(Person, Company), works(alice, Company), plays(Person, tennis).

% (c)
% ?- parent(AliceOrBob, Child), (AliceOrBob = alice; AliceOrBob = bob).

% (d)
% ?- likes(bob, Hobby), likes(Person, Hobby), Person \= bob.

% (e)
% ?- knows(Person, alice), knows(Person, charlie).
'''





''' WUMPUS PROBlEM
# wumpus code
grid_size(4,4).

pit(3, 3).
pit(1, 3).
pit(4, 4).
wumpus(1, 3).
gold(2, 3).

agent(1, 1).

:- dynamic(agent/2).
:- dynamic(wumpus/2).
:- dynamic(gold/2).


% ===================================================================
% PART 2: SENSE RULES (How the Agent Perceives the World)
% ===================================================================

% A square (X,Y) has a breeze if a pit (A,B) is adjacent to it.
breeze(X,Y) :-
    pit(A,B),
    adjacent((A,B), (X,Y)).

% A square (X,Y) has a stench if a wumpus (A,B) is adjacent to it.
stench(X,Y) :-
    wumpus(A,B),
    adjacent((A,B), (X,Y)).

% A square (X,Y) has a glitter if the gold is on that same square.
glitter(X,Y) :-
    gold(X,Y).


% ===================================================================
% PART 3: HELPER RULE (Adjacency Logic)
% ===================================================================

% Defines what it means for two squares to be adjacent (no diagonals).
% (X2,Y2) is adjacent to (X1,Y1) if:
adjacent((X1,Y1), (X2,Y2)) :-
    (X2 is X1 + 1, Y2 is Y1);  % One step right
    (X2 is X1 - 1, Y2 is Y1);  % One step left
    (X2 is X1, Y2 is Y1 + 1);  % One step up
    (X2 is X1, Y2 is Y1 - 1).  % One step down


% ===================================================================
% PART 4: ACTION RULES (How the Agent Interacts with the World)
% ===================================================================

% move(X,Y): Moves the agent to a new, adjacent, safe square.
move(X,Y) :-
    agent(A,B),             % 1. Get current agent location (A,B)
    adjacent((A,B),(X,Y)),  % 2. Check if new location (X,Y) is adjacent
    \+ pit(X,Y),            % 3. Check if there is NOT a pit at (X,Y)
    \+ wumpus(X,Y),         % 4. Check if there is NOT a wumpus at (X,Y)
    
    % If all checks pass, update the agent's position:
    retract(agent(A,B)),    % 5. Remove the old fact
    assert(agent(X,Y)),     % 6. Add the new fact
    
    write('Agent moved to '), write((X,Y)), nl. % 7. Print confirmation

% grab_gold: Picks up the gold if on the same square.
grab_gold :-
    agent(X,Y),             % 1. Get current agent location
    gold(X,Y),              
    write('*** Gold grabbed at '), write((X,Y)), write('! ***'), nl,
    retract(gold(X,Y)).    

% shoot: Kills the wumpus if it is in an adjacent square.
% (Note: This simple version assumes only one wumpus)
shoot :-
    agent(X,Y),                                 % 1. Get current agent location
    adjacent((X,Y),(WumpusX,WumpusY)),          % 2. Find an adjacent square (WumpusX, WumpusY)
    wumpus(WumpusX,WumpusY),                    % 3. Check if the wumpus is actually there
    write('>>> Wumpus shot at '), write((WumpusX,WumpusY)), write('! <<<'), nl,
    retract(wumpus(WumpusX,WumpusY)).            % 4. Remove the wumpus from the world

'''




''' classic bfs 
import networkx as nx
import matplotlib.pyplot as plt
import queue
import time


# -----------------------------
# Part 1: BFS Algorithm (Logic)
# -----------------------------
def bfs(graph, start):
    visited = set()
    q = queue.Queue()
    q.put(start)
    bfs_order = []
    edges_traversed = []

    while not q.empty():
        node = q.get()
        if node not in visited:
            visited.add(node)
            bfs_order.append(node)
            for neighbor in graph.neighbors(node):
                if neighbor not in visited:
                    q.put(neighbor)
                    edges_traversed.append((node, neighbor))
    return bfs_order, edges_traversed


# --------------------------------------
# Part 2: Visualization (Separate Logic)
# --------------------------------------
def visualize_bfs(graph, bfs_order, edges_traversed):
    pos = nx.spring_layout(graph, seed=42)
    node_colors = {node: 'red' for node in graph.nodes()}  # initially all red

    plt.ion()
    for node in bfs_order:
        # mark node as visited
        node_colors[node] = 'green'

        plt.clf()
        nx.draw(
            graph,
            pos,
            with_labels=True,
            node_color=[node_colors[n] for n in graph.nodes()],
            node_size=800,
            font_size=14,
            font_weight='bold'
        )
        plt.title(f"Visited: {node}")
        plt.draw()
        plt.pause(0.1)
        time.sleep(0.8)

        # highlight edges as explored
        for edge in edges_traversed:
            if edge[0] == node:
                plt.clf()
                nx.draw(
                    graph,
                    pos,
                    with_labels=True,
                    node_color=[node_colors[n] for n in graph.nodes()],
                    edgelist=[edge],
                    edge_color='blue',
                    width=3,
                    node_size=800,
                    font_size=14,
                    font_weight='bold'
                )
                plt.title(f"Exploring edge: {edge[0]} → {edge[1]}")
                plt.draw()
                plt.pause(0.1)
                time.sleep(0.8)

    plt.ioff()
    plt.show()


# -----------------------------
# Run BFS + Visualization
# -----------------------------
G = nx.Graph()
edges = [
    ('A', 'B'), ('A', 'C'),
    ('B', 'D'), ('B', 'E'),
    ('C', 'F'), ('E', 'F'),
    ('F', 'G')
]
G.add_edges_from(edges)

start_node = 'A'
bfs_order, edges_traversed = bfs(G, start_node)

print("\n✅ BFS Traversal Path:", " → ".join(bfs_order))

visualize_bfs(G, bfs_order, edges_traversed)


'''
