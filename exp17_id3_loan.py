import math
import collections

# Attributes: Credit History, Income, Employment, Existing Loan | Class label
data = [
    ["Good", "High",   "Salaried",      "No",  "Approved"],
    ["Good", "High",   "Self-employed", "No",  "Approved"],
    ["Good", "Medium", "Salaried",      "No",  "Approved"],
    ["Good", "Low",    "Salaried",      "No",  "Approved"],
    ["Good", "Medium", "Self-employed", "Yes", "Approved"],
    ["Good", "Low",    "Self-employed", "No",  "Approved"],
    ["Poor", "High",   "Salaried",      "No",  "Approved"],
    ["Poor", "Medium", "Salaried",      "No",  "Approved"],
    ["Poor", "Low",    "Salaried",      "No",  "Rejected"],
    ["Poor", "High",   "Self-employed", "Yes", "Rejected"],
    ["Poor", "Medium", "Self-employed", "No",  "Rejected"],
    ["Poor", "Low",    "Self-employed", "Yes", "Rejected"],
    ["Good", "High",   "Salaried",      "Yes", "Rejected"],
    ["Good", "Medium", "Self-employed", "Yes", "Rejected"],
    ["Poor", "High",   "Salaried",      "Yes", "Rejected"],
    ["Poor", "Low",    "Salaried",      "Yes", "Rejected"],
]

features = ["Credit History", "Income", "Employment", "Existing Loan"]


def calculate_entropy(rows):
    labels = [row[-1] for row in rows]
    counts = collections.Counter(labels)
    total = len(labels)
    entropy = 0
    for count in counts.values():
        p = count / total
        entropy -= p * math.log2(p)
    return entropy


def information_gain(rows, feature_index):
    total_entropy = calculate_entropy(rows)
    groups = collections.defaultdict(list)
    for row in rows:
        groups[row[feature_index]].append(row)
    weighted_entropy = sum(
        (len(g) / len(rows)) * calculate_entropy(g) for g in groups.values()
    )
    return total_entropy - weighted_entropy


def build_tree(rows, available_features):
    labels = [row[-1] for row in rows]
    if len(set(labels)) == 1:                      # pure node
        return labels[0]
    if not available_features:                     # no attributes left
        return collections.Counter(labels).most_common(1)[0][0]

    best = max(available_features, key=lambda i: information_gain(rows, i))
    tree = {features[best]: {}}
    remaining = [i for i in available_features if i != best]

    for value in sorted(set(row[best] for row in rows)):
        subset = [row for row in rows if row[best] == value]
        tree[features[best]][value] = build_tree(subset, remaining)
    return tree


def predict(tree, sample):
    while isinstance(tree, dict):
        attribute = next(iter(tree))
        value = sample.get(attribute)
        branches = tree[attribute]
        if value not in branches:
            return "Unknown"
        tree = branches[value]
    return tree


def print_tree(tree, indent=""):
    if not isinstance(tree, dict):
        print(indent + "->", tree)
        return
    attribute = next(iter(tree))
    for value, subtree in tree[attribute].items():
        print(f"{indent}[{attribute} = {value}]")
        print_tree(subtree, indent + "    ")


print("ID3 Decision Tree - Loan Approval")
print("----------------------------------")
print("\nInitial Entropy:", round(calculate_entropy(data), 4))

print("\nInformation Gain:")
for i, f in enumerate(features):
    print(f, ":", round(information_gain(data, i), 4))

tree = build_tree(data, list(range(len(features))))

print("\nDecision Tree Root:")
print(next(iter(tree)))

print("\nFull Decision Tree:")
print_tree(tree)

samples = [
    {"Credit History": "Good", "Income": "High", "Employment": "Salaried", "Existing Loan": "No"},
    {"Credit History": "Poor", "Income": "Low",  "Employment": "Self-employed", "Existing Loan": "Yes"},
    {"Credit History": "Poor", "Income": "High", "Employment": "Salaried", "Existing Loan": "No"},
]

print("\nLoan Application Predictions:")
for i, s in enumerate(samples, 1):
    print("Application", i, ":", predict(tree, s))
