from mininet.net import Mininet
from mininet.node import OVSKernelSwitch, Controller
from mininet.cli import CLI
from mininet.link import TCLink
from mininet.topo import Topo
from mininet.log import setLogLevel, info


class Exp2Topo(Topo):
    def build(self):
        # --- Hosts ---
        h1 = self.addHost("h1")
        h2 = self.addHost("h2")
        h3 = self.addHost("h3")

        # --- Switches ---
        s1 = self.addSwitch("s1", cls=OVSKernelSwitch)
        s2 = self.addSwitch("s2", cls=OVSKernelSwitch)

        # --- Links/Ethernet/Interfaces ---
        self.addLink(h1, s1, intfName1="h1-eth0", intfName2="s1-eth1") # s1[s1-eth1] = port1
        self.addLink(h2, s1, intfName1="h2-eth0", intfName2="s1-eth2") # s1[s1-eth2] = port2
        self.addLink(s1, s2, intfName1="s1-eth3", intfName2="s2-eth1") # s1[s1-eth3] = port3
        self.addLink(s2, h3, intfName1="s2-eth2", intfName2="h3-eth0")


def run():
    net = Mininet(topo=Exp2Topo(), controller=Controller, link=TCLink)
    net.start()

    h1, h2, h3 = net.get("h1", "h2", "h3")
    results = ""

    # --- Ping tests ---
    # info("\n*** Running pings ***\n")
    # tests = [("h1 -> h3", h1, "10.0.0.3"), ("h2 -> h3", h2, "10.0.0.3")]
    # results = "--- Connectivity Test Results (exp2) ---\n"
    # for label, host, target in tests:
    #     results += f"\n*** {label}\n"
    #     results += host.cmd(f"ping -c 1 {target}")

    # --- OpenFlow ovs-ofctl commands ---
    results += "\n\n--- OpenFlow Commands Used ---\n"
    # drop all flows that come in from port s1-eth2
    results += "sudo ovs-ofctl add-flow s1 \"in_port=2, actions=drop\"\n"
    # forward all flows that come in from port s1-eth1 to s1-eth3
    results += "sudo ovs-ofctl add-flow s1 \"in_port=1, actions=output:3\"\n"

    # --- Save results ---
    # with open("result2.txt", "w") as f: f.write(results)
    # info("\n*** Results written to result2.txt\n")

    CLI(net) # Interactive testing
    net.stop()


if __name__ == "__main__":
    setLogLevel("info")
    run()
