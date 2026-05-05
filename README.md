# Project Title: HR Talent Matching Optimization

## 1. Real-World Problem Context
Large corporate companies often struggle to place interns into the correct departments during talent acquisition processes. Random assignments made without considering the candidates' analytical skills, career goals, and personality profiles lead to both a loss of productivity and high employee turnover rates.

## 2. Problem Definition
We have 4 different intern candidates and 4 different departments (IT, Marketing, Finance, Project Management). The problem is to assign each candidate to the department where they will be most productive and experience the least communication friction, using the "Compatibility Gap Scores" obtained from detailed interviews and analytical insight tests. Our goal is to minimize the total "mismatch/gap" score within the system.

## 3. Network Model
The model is designed as an Undirected, Weighted Graph. It is formulated as an "Assignment Problem".

## 4. Nodes and Edges
*   **Nodes (8 Total):** Candidates (Candidate_A, Candidate_Z, Candidate_R, Candidate_E) and Departments (IT, Marketing, Finance, Project Management)
*   **Edges (10 Total):** Possible matches between a candidate and the departments they are qualified for.
*   **Weights:** "Compatibility Gap Score" (Range: 1-10). A lower score indicates that the candidate is a strong fit for the career and analytical profile of that department.

## 5. Selected Algorithm
The **Minimum Weight Matching** algorithm was selected. This algorithm pairs nodes in a graph such that the sum of the edge weights between the matched pairs is minimized (optimized).

## 6. Python Implementation
* **Libraries:** We use `pandas` to read the dataset, `networkx` to build the network model and run the optimization, and `matplotlib` to plot the final graph.
* **Graph Structure:** An undirected graph is initialized using `nx.Graph()`.
* **Nodes and Edges:** The code iterates through the dataset to build the network. In this model, **nodes represent** the intern candidates and the various company departments. The **edges represent** the potential placements between a candidate and a department. The **capacity/weight value on each edge represents** the "Compatibility Gap Score" (a lower score indicates a higher analytical and professional fit).
* **Optimization Algorithm:** We apply the `nx.min_weight_matching(G)` algorithm. This algorithm calculates the most optimal 1-to-1 pairings by finding the exact combination of edges that minimizes the total sum of weights (i.e., minimizing the overall mismatch across the company).
* **Output Generation:** The script extracts the best pairings and exports them as a readable report into `solution_output.txt`. 
* **Visualization:** Using `nx.spring_layout`, the network is mapped out visually. Nodes are plotted, and the compatibility scores are explicitly drawn on the edges. The final topology is saved as `network_visualization.png` in the results folder.

## 7. Results
The algorithm found the following ideal career placements to minimize the total mismatch cost in the system:
* Candidate_R <---> Marketing
* Candidate_Z <---> Finance
* Candidate_A <---> IT_Department
* Candidate_E <---> Project_Management

## 8. Managerial Interpretation
If a random assignment had been made, candidates would have had to work in areas where they are weak or that do not align with their career goals. Thanks to our model, our company's intern-department matches have been mathematically optimized in light of detailed analytical insights. This minimizes the time cost departments spend on training and adaptation, while increasing the likelihood of interns joining our company as highly productive, full-time employees in the future.

## 9. How to Run the Code
1. Install the required libraries using `pip install -r requirements.txt`.
2. Navigate to the `src/` directory.
3. Run the command `python solution.py`.
4. You can review the results as a text file and a PNG image in the `results/` folder.

## 10. References
* NetworkX Documentation: https://networkx.org/documentation/stable/
* Python Data Science Handbook - Network Analysis