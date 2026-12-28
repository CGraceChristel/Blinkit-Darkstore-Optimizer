"""
Road Network Data Collection
Project: Blinkit Dark Store Location Optimizer
City: Salem, Tamil Nadu
"""
from collections import Counter
import osmnx as ox
import networkx as nx
from pathlib import Path
# ---------------------------------------
# 1. PROJECT CONFIGURATION
# ---------------------------------------
#PLACE_NAME = "Salem, Tamil Nadu, India"
#PROJECT_ROOT = Path(__file__).resolve().parents[1]
#ROAD_DATA_DIR = PROJECT_ROOT / "data" / "raw" / "roads"
#GRAPH_FILE = ROAD_DATA_DIR / "salem_drive.graphml"
if __name__ == "__main__":

    # Load the saved graph instead of downloading again
    if GRAPH_FILE.exists():

        print("Loading saved Salem road network...")

        G = ox.io.load_graphml(GRAPH_FILE)

    else:

        G = download_road_network(PLACE_NAME)

        save_road_network(G)

    inspect_road_network(G)

    inspect_highway_types(G)

# ---------------------------------------
# 2. DOWNLOAD ROAD NETWORK
# ---------------------------------------

def download_road_network(place_name):
    print("Downloading road network...")
    print("Target location:", place_name)
    # Download the drivable road network
    G = ox.graph_from_place(
        place_name,
        network_type="drive",
        simplify=True,
        retain_all=False
    )
    print("Road network downloaded successfully!")
    return G
# ---------------------------------------
# 3. DISPLAY NETWORK INFORMATION
# ---------------------------------------
def inspect_road_network(G):
    number_of_nodes = G.number_of_nodes()
    number_of_edges = G.number_of_edges()
    print("\n---------- ROAD NETWORK DETAILS ----------")
    print("Number of nodes:", number_of_nodes)
    print("Number of edges:", number_of_edges)
    print(
        "Network type:",
        type(G).__name__
    )
    # Calculate connected components
    components = nx.number_weakly_connected_components(G)
    print("Weakly connected components:", components)
    print("------------------------------------------")
# ---------------------------------------
# 4. SAVE ROAD NETWORK
# ---------------------------------------
def save_road_network(G):
    ROAD_DATA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )
    ox.io.save_graphml(
        G,
        filepath=GRAPH_FILE
    )
    print("\nRoad network saved successfully!")
    print("File location:", GRAPH_FILE)
# ---------------------------------------
# 5. MAIN EXECUTION
# ---------------------------------------
if __name__ == "__main__":
    G = download_road_network(PLACE_NAME)
    inspect_road_network(G)
    save_road_network(G)

def inspect_highway_types(G):

    highway_counts = Counter()

    for _, _, data in G.edges(data=True):

        highway = data.get("highway", "unknown")

        # Some road classifications contain multiple tags
        if isinstance(highway, list):
            highway_counts.update(highway)
        else:
            highway_counts.update([highway])

    print("\n---------- ROAD TYPE DISTRIBUTION ----------")

    for road_type, count in highway_counts.most_common(20):

        print(f"{road_type}: {count}")

    print("--------------------------------------------")
