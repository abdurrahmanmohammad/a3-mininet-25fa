# Mininet Assignment --- IP Routing & SDN

Mininet is an open-source tool for creating and emulating virtual
networks on a single computer. It is used to prototype Software Defined
Networking (SDN) by creating realistic virtual networks of hosts, links,
and switches on a single machine using Linux network namespaces.

## Objectives

In this assignment, you will learn:

-   How to configure routers to construct a network with multiple IP
    subnets
-   How to implement flow tables at switches using an SDN controller

------------------------------------------------------------------------

# Tasks

------------------------------------------------------------------------

# Experiment 1: IP Routing

You can find a reference on the course page. In particular, their
implementation will be helpful. Also, look at the `examples` folder
under the Mininet directory (e.g., `mininet/examples/linuxrouter.py`).

### Task

Create a Python program **`exp1.py`** that generates the following
topology in Mininet.

-   `h1`, `h2`, and `h3` are host devices.
-   `r1` and `r2` are IPv4 routers.
-   All IP addresses shown are `/24`.

### Topology

    +-------+                 +-------+                 +-------+                 +-------+
    |       | 10.0.0.1        |       | 10.0.1.1        |       | 10.0.2.1        |       |
    |  h1   +-----------------+  r1   +-----------------+  r2   +-----------------+  h3   |
    |       |        10.0.0.3 |       |        10.0.1.2 |       |        10.0.2.2 |       |
    +-------+                 +---+---+                 +-------+                 +-------+
                                  | 10.0.3.4                                                       
                                  |                                                                                                       
                                  |                                                        
                                  | 10.0.3.2                                                       
                              +---+---+                                                    
                              |       |                                                    
                              |  h2   |                                                    
                              |       |                                                    
                              +-------+

### Routing Requirements

Set up routes:

-   From **h1 → h3**
-   From **h2 → h3**
-   From **h3 → h1**
-   From **h3 → h2**

### Ping Tests

In your Python code, run and save the results:

-   From **h1 → h3** (`ping -c 1 10.0.2.2`)
-   From **h2 → h3**
-   From **h3 → h1**
-   From **h3 → h2**

Save all outputs in **`result1.txt`**.

------------------------------------------------------------------------

# Experiment 2: SDN (Layer 2)

> **Important:** Experiment 1 and 2 do **not** share configurations.
> Ensure Experiment 1 settings are not inherited.

You may use the reference provided on the course page.

### Task

Create a Python program **`exp2.py`** that generates the following
topology using **OVSKernelSwitch**.

### Topology

    +-------+                 +-------+                 +-------+                 +-------+
    |       | h1-eth0         |       | s1-eth3         |       | s2-eth2         |       |
    |  h1   +-----------------+  s1   +-----------------+  s2   +-----------------+  h3   |
    |       |         s1-eth1 |       |         s2-eth1 |       |         h3-eth0 |       |
    +-------+                 +---+---+                 +-------+                 +-------+
                                  | s1-eth2
                                  |                                                                                                       
                                  |                                                        
                                  | h2-eth0
                              +---+---+                                                    
                              |       |                                                    
                              |  h2   |                                                    
                              |       |                                                    
                              +-------+

### Connectivity Tests

Run and record pings in **`result2.txt`**:

-   **h1 → h3**
-   **h2 → h3**

------------------------------------------------------------------------

# OpenFlow (Manual Flow Table Manipulation)

While Mininet is running, open another terminal and execute:

``` bash
$ sudo ovs-ofctl show s1
$ sudo ovs-ofctl dump-flows s1
```

> At this point, the flow table **should be empty**.

### Flow Rule Requirements

Using `ovs-ofctl add-flow`:

-   **Drop all flows coming from port `s1-eth2`**
-   **Forward all flows coming from `s1-eth1` to `s1-eth3`**

Record the exact command(s) in `result2.txt`.

Reference:
https://github.com/mininet/openflow-tutorial/wiki/Learn-Development-Tools

### Ping Tests After Installing Rules

Record the results of:

-   **h1 → h3**
-   **h2 → h3**

Add outputs to **`result2.txt`**.

------------------------------------------------------------------------

# Submission Instructions

Create a **public GitHub repository** that contains:

-   `exp1.py`
-   `exp2.py`
-   `result1.txt`
-   `result2.txt`

Your code should be:

-   Modular
-   Well-organized
-   Properly commented (e.g., `# add switches`)

Submit the repository link to Canvas.

------------------------------------------------------------------------

### Change Log

-   **11/6:** Updated IP addresses in the Task 1 diagram (r1 and h2).
