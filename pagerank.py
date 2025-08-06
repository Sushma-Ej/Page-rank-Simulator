import numpy as np
from typing import Dict, List, Tuple, Set
import networkx as nx

class PageRankSimulator:
    def __init__(self, damping_factor: float = 0.85, epsilon: float = 1e-8):
        self.damping_factor = damping_factor
        self.epsilon = epsilon
        self.graph = nx.DiGraph()
        self.pagerank_history = []
        self.hits_history = []

    def add_edge(self, source: str, target: str):
        """Add an edge to the web graph."""
        self.graph.add_edge(source, target)
        
    def remove_edge(self, source: str, target: str):
        """Remove an edge from the web graph."""
        self.graph.remove_edge(source, target)
        
    def compute_pagerank(self, personalization: Dict[str, float] = None) -> Dict[str, float]:
        """
        Compute PageRank scores for all nodes using power iteration method.
        Optionally supports personalized PageRank.
        """
        self.pagerank_history = []
        nodes = list(self.graph.nodes())
        n = len(nodes)
        
        if n == 0:
            return {}
            
        # Initialize scores
        scores = {node: 1.0 / n for node in nodes}
        
        # Normalize personalization vector if provided
        if personalization:
            total = sum(personalization.values())
            personalization = {k: v/total for k, v in personalization.items()}
        else:
            personalization = {node: 1.0 / n for node in nodes}
            
        while True:
            self.pagerank_history.append(scores.copy())
            new_scores = {}
            
            # Initialize with random jump probability
            for node in nodes:
                new_scores[node] = (1 - self.damping_factor) * personalization[node]
            
            # Add contribution from neighbors
            for node in nodes:
                out_neighbors = list(self.graph.neighbors(node))
                if out_neighbors:
                    score_share = scores[node] / len(out_neighbors)
                    for neighbor in out_neighbors:
                        new_scores[neighbor] += self.damping_factor * score_share
                        
            # Check convergence
            diff = sum(abs(new_scores[node] - scores[node]) for node in nodes)
            if diff < self.epsilon:
                break
                
            scores = new_scores
            
        return scores
        
    def compute_hits(self, max_iterations: int = 100) -> Tuple[Dict[str, float], Dict[str, float]]:
        """
        Compute HITS algorithm scores (hub and authority) for all nodes.
        Returns a tuple of (hub_scores, authority_scores).
        """
        self.hits_history = []
        nodes = list(self.graph.nodes())
        n = len(nodes)
        
        if n == 0:
            return {}, {}
            
        # Initialize scores
        hub_scores = {node: 1.0 / n for node in nodes}
        auth_scores = {node: 1.0 / n for node in nodes}
        
        for _ in range(max_iterations):
            self.hits_history.append((hub_scores.copy(), auth_scores.copy()))
            
            # Update authority scores
            new_auth = {node: 0.0 for node in nodes}
            for node in nodes:
                for predecessor in self.graph.predecessors(node):
                    new_auth[node] += hub_scores[predecessor]
                    
            # Normalize authority scores
            auth_sum = sum(score * score for score in new_auth.values()) ** 0.5
            if auth_sum > 0:
                auth_scores = {node: score/auth_sum for node, score in new_auth.items()}
            
            # Update hub scores
            new_hub = {node: 0.0 for node in nodes}
            for node in nodes:
                for successor in self.graph.neighbors(node):
                    new_hub[node] += auth_scores[successor]
                    
            # Normalize hub scores
            hub_sum = sum(score * score for score in new_hub.values()) ** 0.5
            if hub_sum > 0:
                hub_scores = {node: score/hub_sum for node, score in new_hub.items()}
            
            # Check convergence
            if len(self.hits_history) >= 2:
                prev_hub, prev_auth = self.hits_history[-2]
                hub_diff = sum(abs(hub_scores[node] - prev_hub[node]) for node in nodes)
                auth_diff = sum(abs(auth_scores[node] - prev_auth[node]) for node in nodes)
                if hub_diff < self.epsilon and auth_diff < self.epsilon:
                    break
                    
        return hub_scores, auth_scores
        
    def get_convergence_history(self) -> List[Dict[str, float]]:
        """Get the history of PageRank scores for visualization."""
        return self.pagerank_history
        
    def get_hits_convergence_history(self) -> List[Tuple[Dict[str, float], Dict[str, float]]]:
        """Get the history of HITS scores for visualization."""
        return self.hits_history
        
    def get_graph_data(self) -> Tuple[List[str], List[Tuple[str, str]]]:
        """Get graph data in a format suitable for visualization."""
        nodes = list(self.graph.nodes())
        edges = list(self.graph.edges())
        return nodes, edges 