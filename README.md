# PageRank Simulator

An interactive web-based tool for simulating and visualizing PageRank and HITS algorithms on web graphs.

## Features

- **Interactive Graph Manipulation:**

  - Add and remove edges dynamically
  - Visualize the web graph structure
  - Real-time updates of rankings

- **Multiple Ranking Algorithms:**

  - PageRank with configurable damping factor
  - HITS (Hub and Authority scores)
  - Support for Personalized PageRank

- **Visualization:**
  - Force-directed graph layout using D3.js
  - Convergence plots using Plotly
  - Real-time score updates

## Setup

1. Create a virtual environment (recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:

   ```bash
   python app.py
   ```

4. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

## Usage

1. **Graph Manipulation:**

   - Enter source and target node names
   - Click "Add Edge" to create new connections
   - Click "Remove Edge" to delete connections

2. **Algorithm Selection:**

   - Choose between PageRank and HITS
   - For PageRank, optionally enter personalization values

3. **Computation:**
   - Click "Compute" to run the selected algorithm
   - View results in the Results panel
   - Monitor convergence in the plot

## Implementation Details

### PageRank Algorithm

- Uses power iteration method
- Configurable damping factor (default: 0.85)
- Supports personalized PageRank
- Tracks convergence history

### HITS Algorithm

- Computes both hub and authority scores
- Uses power iteration with normalization
- Tracks convergence of both scores

### Visualization

- D3.js for graph visualization
- Plotly for convergence plots
- Real-time updates using JavaScript

## Project Structure

```
pagerank_simulator/
├── app.py                 # Flask application
├── pagerank.py           # Core algorithm implementation
├── requirements.txt      # Project dependencies
├── templates/
│   └── index.html       # Web interface template
└── README.md            # Project documentation
```

## Future Enhancements

1. Add support for:

   - Graph import/export
   - Different graph layouts
   - More graph algorithms

2. Improve visualization:

   - Node size based on scores
   - Edge weights
   - Multiple graph views

3. Add analysis features:
   - Compare algorithms
   - Statistical analysis
   - Performance metrics

## Contributing

Feel free to submit issues and enhancement requests!
