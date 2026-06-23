import time

class RaftNode:
    def __init__(self, node_id):
        self.node_id = node_id
        self.current_term = 0
        self.state = 'FOLLOWER'  # States: FOLLOWER, CANDIDATE, LEADER

    def start_election(self):
        self.state = 'CANDIDATE'
        self.current_term += 1
        print(f"Node {self.node_id} transitioned to CANDIDATE for term {self.current_term}")
        # Here you would add logic to send RequestVote RPCs to other nodes