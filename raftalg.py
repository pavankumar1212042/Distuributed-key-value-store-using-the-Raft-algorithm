import threading
import time
import random

class RaftNode:

    def __init__(self, node_id, addresses):
        self.node_id = node_id
        self.state = 'Follower'
        self.currentTerm = 0
        self.votedFor = None
        self.log = []
        self.addresses = addresses

    def start(self):
        print(f"Node {self.node_id} Starting node in {self.state} state...")
        threading.Thread(target=self.listen_rpc, args=(self.addresses[self.node_id],), daemon=True).start()
        self.run_state_loop()

    def run_state_loop(self):
        while True:
            if self.state == 'Follower':
                self.run_follower()
            elif self.state == 'Candidate':
                self.run_candidate()
            elif self.state == 'Leader':
                self.run_leader()

    def run_follower(self):
        print(f"Node {self.node_id} Running follower loop... listening for heartbeats.")
        time.sleep(random.uniform(1.5, 3.0))
        print(f"Node {self.node_id} Heartbeat timeout expired! Changing to Candidate.")
        self.state = 'Candidate'

    def run_candidate(self):
        print(f"Node {self.node_id} Running Candidate loop... Requesting votes.")
        self.currentTerm += 1
        self.votedFor = self.node_id
        time.sleep(2)

    def run_leader(self):
        print(f"Node {self.node_id} Running Leader loop... sending heartbeats.")
        time.sleep(2)

    def listen_rpc(self, address):
        print(f"Node {self.node_id} RPC Server listening on {address[0]}:{address[1]}")


if __name__ == "__main__":
    addresses = {
        1: ("127.0.0.1", 5001),
        2: ("127.0.0.1", 5002),
        3: ("127.0.0.1", 5003),
    }

    node = RaftNode(node_id=3, addresses=addresses)
    node.start()