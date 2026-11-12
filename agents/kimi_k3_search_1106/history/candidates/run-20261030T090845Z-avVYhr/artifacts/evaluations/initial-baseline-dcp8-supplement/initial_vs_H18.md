# Initial source vs H18: supplementary replay

Kimi K3 / GB300 x8 / PP1 [93] / EP8 / ATP8 / ADP1 / DCP8. Throughput is analytic overlapped tokens/s/GPU. Latency is Original ms. Initial snapshot hashes verified; source fingerprint matches the original run. Existing H18 results reused.

| Workload | Batch | Initial throughput | H18 throughput | Gain | Initial latency | H18 latency |
|---|---:|---:|---:|---:|---:|---:|
| decode-8k | 512 | 1306.0249 | 1375.2188 | 5.2980% | 56.9955 | 54.5263 |
| decode-8k | 1024 | OOM / unavailable | 1831.2941 | Capacity only | OOM / unavailable | 85.4074 |
| decode-16k | 512 | 1282.3177 | 1348.9582 | 5.1969% | 57.9015 | 55.4323 |
| decode-16k | 1024 | OOM / unavailable | 1785.0203 | Capacity only | OOM / unavailable | 87.2194 |

Both B1024 initial cases OOM; no baseline throughput or speedup can be claimed. Candidate overlapped memory is feasible. Original source and retained source were not edited.
