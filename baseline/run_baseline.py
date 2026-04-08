from baseline.heuristic_agent import HeuristicAgent
from tasks.easy import grade as easy_grade
from tasks.medium import grade as medium_grade
from tasks.hard import grade as hard_grade


agent = HeuristicAgent(target_inventory=50)

print("Running Heuristic Baseline...\n")

print("Easy:", easy_grade(agent))
print("Medium:", medium_grade(agent))
print("Hard:", hard_grade(agent))