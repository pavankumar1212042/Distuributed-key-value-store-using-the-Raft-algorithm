# Distributed Key-Value Store using the Raft Algorithm

A fault-tolerant distributed key-value store implemented in Python using the **Raft Consensus Algorithm**. The system ensures data consistency and high availability by replicating state across multiple server nodes and electing a leader to coordinate client requests.

## 📌 Overview

This project demonstrates the implementation of a distributed system where:

- Multiple server nodes maintain a replicated key-value database.
- One node acts as the **Leader**, while others function as **Followers**.
- The Raft algorithm handles:
  - Leader Election
  - Log Replication
  - Fault Tolerance
  - State Machine Consistency

The system guarantees that all committed operations are consistently applied across all active nodes.

---

## 🚀 Features

- Distributed key-value storage
- Leader election using Raft
- Log replication among nodes
- Automatic failover and recovery
- Client-server communication
- Fault-tolerant architecture
- Consistent state management

---

## 🏗️ System Architecture

```
          +----------------+
          |     Client     |
          +--------+-------+
                   |
                   v
         +-------------------+
         |    Leader Node    |
         +---------+---------+
                   |
      -----------------------------
      |                           |
      v                           v
+-------------+           +-------------+
| Follower 1  |           | Follower 2  |
+-------------+           +-------------+
```

### Workflow

1. Client sends requests to the cluster.
2. The leader receives and validates requests.
3. Operations are appended to the leader's log.
4. The leader replicates logs to follower nodes.
5. Once a majority of nodes acknowledge the operation, it is committed.
6. The key-value store is updated on all nodes.

---

## 📂 Project Structure

```
Distributed-key-value-store-using-the-Raft-algorithm/
│
├── client.py       # Client implementation
├── server.py       # Server initialization and communication
├── raftnode.py     # Raft node implementation
├── raftalg.py      # Core Raft consensus algorithm
└── README.md
```

---

## ⚙️ Technologies Used

- Python 3.x
- Socket Programming
- Multithreading
- Distributed Systems Concepts
- Raft Consensus Algorithm

---

## 🧠 Raft Consensus Components

### Leader Election
- Nodes start as followers.
- If followers do not receive heartbeats within a timeout period, they become candidates.
- Candidates request votes from other nodes.
- The candidate receiving majority votes becomes the leader.

### Log Replication
- The leader receives client commands.
- Commands are replicated to followers.
- Entries are committed only after receiving acknowledgments from a majority of nodes.

### Fault Tolerance
- If the leader crashes, followers initiate a new election.
- A new leader is elected automatically without losing committed data.

---

## 📖 Supported Operations

### Store Data
```
SET key value
```

Example:
```
SET name Pavan
```

### Retrieve Data
```
GET key
```

Example:
```
GET name
```

Output:
```
Pavan
```

### Delete Data
```
DELETE key
```

Example:
```
DELETE name
```

---

## ▶️ Getting Started

### Clone the Repository

```bash
git clone https://github.com/pavankumar1212042/Distuributed-key-value-store-using-the-Raft-algorithm.git
cd Distuributed-key-value-store-using-the-Raft-algorithm
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

*(No external dependencies may be required if only Python standard libraries are used.)*

---

## Running the Project

### Start Server Nodes

Open multiple terminals:

```bash
python server.py
```

### Start Client

```bash
python client.py
```

### Execute Commands

```text
SET user Pavan
GET user
DELETE user
```

---

## 🔄 Raft State Transitions

```
Follower
    |
    | Election Timeout
    v
Candidate
    |
    | Majority Votes
    v
Leader
    |
    | Failure
    v
Follower
```

---

## 📈 Future Enhancements

- Persistent log storage
- Dynamic node addition and removal
- Snapshotting and log compaction
- REST API support
- Docker and Kubernetes deployment
- Monitoring dashboard
- Secure inter-node communication

---

## 🎯 Learning Outcomes

This project demonstrates practical implementation of:

- Distributed Systems
- Consensus Algorithms
- Fault Tolerance
- Leader Election
- Replicated State Machines
- Client-Server Communication
- Distributed Data Consistency

---

## 👨‍💻 Author

**Pavan A**  
Computer Science Engineering Student  
Passionate about Distributed Systems, Cloud Computing, and Backend Engineering.

GitHub: https://github.com/pavankumar1212042
LinkedIn: www.linkedin.com/in/pavan-kumar-a-b7a670298

---

## 📜 License

This project is intended for educational and learning purposes.
