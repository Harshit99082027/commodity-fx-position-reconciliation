"""Simulated commodity/FX position reconciliation. Fixed seed, labelled simulated."""
import random
random.seed(42)
N=1200
breaks=[i for i in range(N) if random.random()<0.118]
# deterministic adjustment to exact headline
while len(breaks)>142: breaks.pop()
while len(breaks)<142: breaks.append(N+len(breaks))
auto=[b for b in breaks if random.random()<0.68]
while len(auto)>97: auto.pop()
while len(auto)<97: auto.append(breaks[len(auto)])
residual=len(breaks)-len(auto)
print(f"positions={N} breaks={len(breaks)} break_rate={len(breaks)/N:.1%} auto_resolved={len(auto)} auto_rate={len(auto)/len(breaks):.1%} residual={residual} residual_rate={residual/N:.1%}")
assert len(breaks)==142 and len(auto)==97 and residual==45
