from dataclasses import dataclass

@dataclass
class WANLink:
    name: str
    latency: int
    loss: float

class SDWANController:
    def __init__(self):
        self.links = {
            "MPLS": WANLink("MPLS", 25, 0.2),
            "BROADBAND": WANLink("BROADBAND", 45, 0.8),
            "LTE": WANLink("LTE", 80, 1.5)
        }
        self.branches = {}

    def onboard(self, name, site):
        self.branches[name] = site
        print(f"Branch {name} onboarded successfully")

    def firewall(self, source, destination):
        if source == "GUEST" and destination == "CORPORATE":
            print("FIREWALL: DENIED")
        else:
            print("FIREWALL: ALLOWED")

    def select_path(self, app):
        if app == "GUEST":
            order = ["BROADBAND", "LTE", "MPLS"]
        else:
            order = ["MPLS", "BROADBAND", "LTE"]

        eligible = [
            self.links[x] for x in order
            if self.links[x].latency <= 100
        ]

        if eligible:
            best = min(eligible, key=lambda x: x.latency + x.loss * 20)
            print(f"{app} traffic uses {best.name}")
        else:
            print("No available WAN path")

    def degrade_mpls(self):
        self.links["MPLS"].latency = 250
        self.links["MPLS"].loss = 8
        print("MPLS link degraded!")

def main():
    print("=== SECURE SD-WAN OVERLAY ===")

    controller = SDWANController()

    print("\n1. AUTOMATIC BRANCH PROVISIONING")
    controller.onboard("BRANCH_A", 1)
    controller.onboard("BRANCH_B", 2)
    controller.onboard("BRANCH_C", 3)

    print("\n2. SECURITY AND SEGMENTATION")
    controller.firewall("CORPORATE", "CORPORATE")
    controller.firewall("GUEST", "INTERNET")
    controller.firewall("GUEST", "CORPORATE")

    print("\n3. APPLICATION AWARE ROUTING")
    controller.select_path("VOICE")
    controller.select_path("BUSINESS")
    controller.select_path("GUEST")

    print("\n4. DYNAMIC PATH SELECTION")
    controller.degrade_mpls()
    controller.select_path("VOICE")
    controller.select_path("BUSINESS")

    print("\n5. CONTROLLER STATUS")
    for name, link in controller.links.items():
        print(name, "Latency:", link.latency, "ms")

    print("\nIPsec tunnel profiles: SIMULATED")
    print("DEMO COMPLETE")

if __name__ == "__main__":
    main()
