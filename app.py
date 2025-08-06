from flask import Flask, render_template, request, jsonify
from pagerank import PageRankSimulator

app = Flask(__name__)
simulator = PageRankSimulator()

# Sample graph for initial visualization
SAMPLE_EDGES = [
    ("A", "B"), ("B", "C"), ("C", "A"),  # Triangle
    ("D", "A"), ("D", "B"),  # Additional node with multiple outlinks
    ("E", "D"), ("C", "E")   # More complex structure
]

# Initialize with sample graph
for source, target in SAMPLE_EDGES:
    simulator.add_edge(source, target)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/compute_pagerank', methods=['POST'])
def compute_pagerank():
    data = request.get_json()
    personalization = data.get('personalization', None)
    
    # Compute PageRank
    scores = simulator.compute_pagerank(personalization)
    history = simulator.get_convergence_history()
    nodes, edges = simulator.get_graph_data()
    
    return jsonify({
        'scores': scores,
        'history': history,
        'nodes': nodes,
        'edges': edges
    })

@app.route('/compute_hits', methods=['POST'])
def compute_hits():
    hub_scores, auth_scores = simulator.compute_hits()
    history = simulator.get_hits_convergence_history()
    nodes, edges = simulator.get_graph_data()
    
    return jsonify({
        'hub_scores': hub_scores,
        'auth_scores': auth_scores,
        'history': history,
        'nodes': nodes,
        'edges': edges
    })

@app.route('/update_graph', methods=['POST'])
def update_graph():
    data = request.get_json()
    action = data.get('action')
    source = data.get('source')
    target = data.get('target')
    
    try:
        if action == 'add':
            simulator.add_edge(source, target)
        elif action == 'remove':
            simulator.remove_edge(source, target)
            
        nodes, edges = simulator.get_graph_data()
        return jsonify({
            'success': True,
            'nodes': nodes,
            'edges': edges
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

if __name__ == '__main__':
    app.run(debug=True) 