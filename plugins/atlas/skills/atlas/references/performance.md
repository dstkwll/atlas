# Performance diagnosis

Use for reported slowness, a measured regression, resource growth, a captured profile, a concrete performance budget or a cost regression in a software operation. Define the user-visible operation, representative workload/environment and metric before optimizing. Reuse available profiling and measurement tools; missing tooling limits evidence rather than requiring a new observability stack.

Establish a repeatable baseline and separate warm/cold conditions, input size, concurrency and cache state. Look at distributions or repeated samples when variance matters; one lucky run is not a reliable improvement. Use the project's latency, throughput, memory or bundle budget instead of importing universal thresholds.

For cost questions, connect spend to useful completed work and the measurement window. Separate demand, workload mix, retries, failed work and unit-price changes before attributing an increase to inefficient code. Include relevant egress, storage, model/tool calls and shared overhead without double-counting or multiplying spend through an incorrect join. Compare cost per agreed outcome alongside latency and quality; a cheaper failed operation is not an improvement. Estimates and provider billing evidence have different limits. Diagnosis does not authorize purchases, pricing commitments, destructive cleanup or automatic model/service substitution.

Locate the bottleneck before selecting a technique: CPU/algorithmic work, blocking I/O, query count/plan, network waterfalls, rendering, allocation or retained resources. Trace cardinality and dependencies. Parallelize only independent operations within resource limits; batching can change latency, ordering and failure semantics.

Evaluate the proposed trade-off. Caching needs keys, invalidation, freshness, tenant isolation and bounded growth. Memoization can add overhead or preserve stale values. Laziness may worsen the critical interaction by deferring essential work. A faster query may increase write cost; a memory reduction may increase CPU. Preserve correctness and user-observable ordering while measuring the target.

For leaks, repeat acquire/use/release or mount/unmount cycles and inspect what remains reachable. Distinguish a bounded warm cache from unbounded retention; identify the owner that should release listeners, tasks, buffers or connections. Use the relevant [language/runtime checks](language-runtime-checks.md) when ownership is uncertain.

When working from a captured profile or trace, establish its format, workload, capture conditions and source/build identity. Use an available parser or viewer to narrow significant frames, allocations, retention paths or blocked threads and map them to source. Missing symbols, sampling gaps and capture limits constrain attribution. Compare a relevant second capture when available, but distinguish correlation from a causal explanation; one artifact can support a useful hypothesis without proving its cause. Diagnosis alone does not authorize repairs or live process mutation.

For sustained optimization, use [Hill climbing](hillclimb.md) to test one hypothesis at a time. Recheck the bottleneck when it moves. Keep the project’s effort limit rather than requiring a minimum trial count.

Compare candidate and baseline under the same meaningful conditions. Report actual before/after measurements, uncertainty, regression checks and operational cost. An estimated improvement stays an estimate. Stop when the target is met or evidence shows that the bottleneck lies outside authorized scope; return that boundary rather than redesigning the system speculatively.
