import numpy as np
from Cloudlet import Cloudlet

class Worker3:
    def __init__(self):
        """Initialize Worker3."""
        self.cloudlets = []

    def overrideAttrs(self):
        """Override attributes if necessary."""
        pass

    def attachCloudlet(self, cloudlet):
        """Attach a cloudlet to Worker3."""
        self.cloudlets.append(cloudlet)

    def execute(self, cloudlet):
        """Simulate execution time of a cloudlet."""
        return np.random.randint(5, 20)  # Random execution time

    def run(self):
        """Process assigned cloudlets."""
        print(f"Worker3 processing {len(self.cloudlets)} cloudlets.")

    def log(self):
        """Log Worker3 status."""
        print("Worker3 completed processing.")

    def clearHistory(self):
        """Clears cloudlet history for a fresh allocation."""
        self.cloudlets = []
