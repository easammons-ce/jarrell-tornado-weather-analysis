import matplotlib.pyplot as plt

# Create a simple star map with clusters and their planets
fig, ax = plt.subplots(figsize=(10, 8))

# Cluster positions (approximate)
clusters = {
    'Cluster A': {'center': (5, 5), 'color': 'cyan'},
    'Cluster B': {'center': (20, 5), 'color': 'orange'},
    'Cluster C': {'center': (10, 15), 'color': 'purple'}
}

# Plot each cluster and label
for name, data in clusters.items():
    x, y = data['center']
    ax.scatter(x, y, s=300, c=data['color'], alpha=0.4, label=name)
    ax.text(x, y + 0.8, name, ha='center', fontsize=12, weight='bold')

# Plot planets in each cluster
planets = {
    'Cluster A': {'MAIN': [(4.5, 5.5), (5.5, 4.5)], 'main': [(5.5, 5.5), (4.5, 4.5)]},
    'Cluster B': {'MAIN': [(20, 6)], 'main': [(19.5, 4.5), (20.5, 5.5), (20, 4)]},
    'Cluster C': {'MAIN': [(10, 16)], 'main': [(9.5, 14.5), (10.5, 14)]}
}

for cluster, types in planets.items():
    for t, coords in types.items():
        for (x, y) in coords:
            marker = 'o' if t == 'main' else 's'
            size = 100 if t == 'main' else 150
            color = clusters[cluster]['color']
            ax.scatter(x, y, c=color, s=size, marker=marker, edgecolors='black')
            ax.text(x + 0.1, y + 0.1, t, fontsize=8)

# Draw connections (approximate travel relevance)
connections = [
    ((5, 5), (10, 15)),  # A to C
    ((10, 15), (20, 5)),  # C to B
    ((5, 5), (20, 5))     # A to B
]

for (x1, y1), (x2, y2) in connections:
    ax.plot([x1, x2], [y1, y2], linestyle='--', color='gray', alpha=0.5)

# Formatting
ax.set_xlim(0, 25)
ax.set_ylim(0, 20)
ax.set_aspect('equal')
ax.set_title("Simple Star Map: Clusters A, B, and C", fontsize=14)
ax.axis('off')
plt.legend()
plt.tight_layout()
plt.show()