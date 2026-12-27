from dataclasses import dataclass

@dataclass
class Technology:
    name: str
    bandwidth_gbps: float
    base_latency_ns: float
    energy_pj_per_bit: float
    interconnect_distance_mm: float
    signal_integrity_factor: float
    security_exposure: float

    def effective_latency_ns(self, transfer_bytes, queue_factor=0):
        serialization = transfer_bytes * 8 / (self.bandwidth_gbps * 1e9) * 1e9
        distance_penalty = 0.015 * self.interconnect_distance_mm
        return self.base_latency_ns + serialization + distance_penalty + queue_factor

    def transfer_energy_nj(self, transfer_bytes):
        return transfer_bytes * 8 * self.energy_pj_per_bit / 1000

TECHNOLOGIES = [
    Technology("DDR/DRAM", 51.2, 70, 18.0, 60, 0.70, 0.75),
    Technology("HBM", 1024, 35, 8.0, 15, 0.88, 0.58),
    Technology("3D-Stacked SRAM/DRAM", 1600, 22, 5.5, 3, 0.93, 0.52),
    Technology("Silicon Photonics", 3200, 18, 3.5, 50, 0.96, 0.42),
]

def evaluate(tech, transfer_bytes=64*1024, ops=5e6,
             compute_rate_gops=1000, queue_factor=10):
    compute_ns = ops / (compute_rate_gops * 1e9) * 1e9
    memory_ns = tech.effective_latency_ns(transfer_bytes, queue_factor)
    bottleneck = 100 * memory_ns / (compute_ns + memory_ns)
    return {
        "technology": tech.name,
        "compute_time_ns": compute_ns,
        "memory_time_ns": memory_ns,
        "total_time_ns": compute_ns + memory_ns,
        "memory_bottleneck_percent": bottleneck,
        "transfer_energy_nj": tech.transfer_energy_nj(transfer_bytes),
        "bandwidth_gbps": tech.bandwidth_gbps,
        "security_exposure": tech.security_exposure,
        "signal_integrity": tech.signal_integrity_factor,
    }
