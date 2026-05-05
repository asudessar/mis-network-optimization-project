import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt


df = pd.read_csv('data/network_data.csv')

G = nx.Graph()

for index, row in df.iterrows():
    G.add_edge(row['source'], row['target'], weight=row['weight'])


best_matches = nx.min_weight_matching(G)

output_text = "Intern - Department Optimization Results:\n"
output_text += "-"*40 + "\n"
for match in best_matches:
    output_text += f"Match: {match[0]} <---> {match[1]}\n"

print(output_text)

with open('results/solution_output.txt', 'w') as f:
    f.write(output_text)


plt.figure(figsize=(10, 6))
pos = nx.spring_layout(G, seed=42) 


nx.draw(G, pos, with_labels=True, node_color='lightblue', 
        node_size=2000, font_size=10, font_weight='bold', edge_color='gray')


edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

plt.title("Talent Matching Network (Edge = Compatibility Gap Score)")
plt.savefig('results/network_visualization.png')
plt.show()