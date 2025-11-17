from mininet.net import Mininet
from mininet.node import Node, OVSKernelSwitch, Controller, RemoteController
from mininet.cli import CLI
from mininet.link import TCLink
from mininet.topo import Topo
from mininet.log import setLogLevel, info

class LinuxRouter(Node):
    def config(self, **params):
        super(LinuxRouter, self).config(**params)
        self.cmd("sysctl -w net.ipv4.ip_forward=1")

    def terminate(self):
        self.cmd("sysctl -w net.ipv4.ip_forward=0")
        super(LinuxRouter, self).terminate()


class Exp1Topo(Topo):
    def build(self):
        # --- Hosts ---
        # h1: IP 10.0.0.1/24, gateway r1 (10.0.0.3)
        h1 = self.addHost('h1', ip='10.0.0.1/24', defaultRoute='via 10.0.0.3')
        # h2: IP 10.0.3.2/24, gateway r1 (10.0.3.4)
        h2 = self.addHost('h2', ip='10.0.3.2/24', defaultRoute='via 10.0.3.4')
        # h3: IP 10.0.2.2/24, gateway r2 (10.0.2.1)
        h3 = self.addHost('h3', ip='10.0.2.2/24', defaultRoute='via 10.0.2.1')

        # --- Routers (using custom LinuxRouter class) ---
        r1 = self.addNode('r1', cls=LinuxRouter)
        r2 = self.addNode('r2', cls=LinuxRouter)

        # --- Links/Ethernet/Interfaces (Router IPs will be set after net.start()) ---
        # Subnet 1: h1 <-> r1 (10.0.0.0/24)
        self.addLink(h1, r1, intfName1="h1-eth0", intfName2="r1-eth0")
        # Subnet 2: r1 <-> r2 (10.0.1.0/24)
        self.addLink(r1, r2, intfName1="r1-eth1", intfName2="r2-eth0")
        # Subnet 3: r2 <-> h3 (10.0.2.0/24)
        self.addLink(r2, h3, intfName1="r2-eth1", intfName2="h3-eth0")
        # Subnet 4: r1 <-> h2 (10.0.3.0/24)
        self.addLink(r1, h2, intfName1="r1-eth2", intfName2="h2-eth0")


def run():
    net = Mininet(topo=Exp1Topo(), link=TCLink, controller=None) 
    net.start()

    h1, h2, h3 = net.get("h1", "h2", "h3")
    r1, r2 = net.get("r1", "r2")

    info("\n*** Assigning Router IP addresses\n")

    # --- Assign Router IP addresses (Gateways) ---
    # Router 1 interfaces
    r1.setIP("10.0.0.3/24", intf="r1-eth0") # r1[r1-eth0] = 10.0.0.3/24 (to h1)
    r1.setIP("10.0.1.1/24", intf="r1-eth1") # r1[r1-eth1] = 10.0.1.1/24 (to r2)
    r1.setIP("10.0.3.4/24", intf="r1-eth2") # r1[r1-eth2] = 10.0.3.4/24 (to h2)

    # Router 2 interfaces
    r2.setIP("10.0.1.2/24", intf="r2-eth0") # r2[r2-eth0] = 10.0.1.2/24 (to r1)
    r2.setIP("10.0.2.1/24", intf="r2-eth1") # r2[r2-eth1] = 10.0.2.1/24 (to h3)

    info("\n*** Setting up static routes on routers ***\n")

    # --- Routing Table r1 ---
    r1.cmd("ip route add 10.0.0.0/24 dev r1-eth0")  # r1: send 10.0.0.0/24 traffic to h1
    r1.cmd("ip route add 10.0.1.0/24 dev r1-eth1")  # r1: send 10.0.1.0/24 traffic to r2
    r1.cmd("ip route add 10.0.3.0/24 dev r1-eth2")  # r1: send 10.0.3.0/24 traffic to h2
    r1.cmd("ip route add 10.0.2.0/24 via 10.0.1.2") # r1: send 10.0.2.0/24 traffic to h3 (via r2)

    # --- Routing Table r2 ---
    r2.cmd("ip route add 10.0.1.0/24 dev r2-eth0")  # r2: send 10.0.1.0/24 traffic to r1
    r2.cmd("ip route add 10.0.2.0/24 dev r2-eth1")  # r2: send 10.0.2.0/24 traffic to h3
    r2.cmd("ip route add 10.0.0.0/24 via 10.0.1.1") # r2: send 10.0.0.0/24 traffic to h1 (via r1)
    r2.cmd("ip route add 10.0.3.0/24 via 10.0.1.1") # r2: send 10.0.3.0/24 traffic to h2 (via r1)

    # --- Test Pings ---
    info("\n*** Running pings ***\n")
    tests = [
        ("h1 (10.0.0.1) -> h3 (10.0.2.2)", h1, "10.0.2.2"),
        ("h2 (10.0.3.2) -> h3 (10.0.2.2)", h2, "10.0.2.2"),
        ("h3 (10.0.2.2) -> h1 (10.0.0.1)", h3, "10.0.0.1"),
        ("h3 (10.0.2.2) -> h2 (10.0.3.2)", h3, "10.0.3.2")
    ]
    results = "--- Ping Test Results ---\n"
    for label, host, target in tests:
        results += f"\n*** {label}\n"
        results += host.cmd(f"ping -c 1 {target}")

    # Save to file
    with open("result1.txt", "w") as f: f.write(results)
    info("\n*** Results written to result1.txt\n")
    
    # CLI(net) # Interactive testing
    net.stop()


if __name__ == "__main__":
    setLogLevel("info")
    run()