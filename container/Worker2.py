import numpy as np
from Cloudlet import Cloudlet

class Worker2:
    def __init__(self):
        """Initialize Worker2."""
        self.cloudlets = []

    def overrideAttrs(self):
        """Override attributes if necessary."""
        pass

    def attachCloudlet(self, cloudlet):
        """Attach a cloudlet to Worker2."""
        self.cloudlets.append(cloudlet)

    def execute(self, cloudlet):
        """Simulate execution time of a cloudlet."""
        return np.random.randint(5, 20)  # Random execution time

    def run(self):
        """Process assigned cloudlets."""
        print(f"Worker2 processing {len(self.cloudlets)} cloudlets.")

    def log(self):
        """Log Worker2 status."""
        print("Worker2 completed processing.")

    def clearHistory(self):
        """Clears cloudlet history for a fresh allocation."""
        self.cloudlets = []
