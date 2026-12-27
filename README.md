# Arrival time with a segmented forward reflector

[Note for review](proof.pdf) · [Text](proof.md) · [Ray figure](rays.png)

A receiver of width b accepts every ray from the unit aperture after one reflection. The question asks for the limiting mean excess when b = λ/N for N facets. Sections 3–13 give order estimates and show that the two extreme limits differ. They do not evaluate the transition function.

![Physical rays and passage through the last mirror bank](rays.png)

### Verification

Tested with Python 3.12.3 and python-flint 0.9.0. From this directory run:

```
python3 -B bounds.py
python3 -B physical.py
```

- **bounds.py** checks rational constants in the lower and upper estimates, with three invalid parameter sets. It evaluates the delay integrals using 144-bit ball arithmetic. The geometric comparison is also enclosed by independent midpoint and trapezoid sums. Expect the gap inside (0.00211, 0.00212).
- **physical.py** builds the 257 parabolic facets from §15 in ordinary coordinates. It tests the limiting incident rays on every facet and all 32,896 earlier/later pairs. Bernstein coefficients bound the whole intervals, as explained in §16. The supremum offset is about 0.01062364. It must reject a short receiver and a shifted set of mirrors. Opposite endpoint signs certify a true intersection in the latter control. The partition itself is given by exact formulas in §9. The small count and large block used for this feasibility example differ from the conservative asymptotic construction.

Both programs should exit successfully. The general packing, construction and limit arguments require review. To redraw the figure with NumPy and Matplotlib, run `python3 -B figure.py`. Neither the plotted samples nor floating-point rendering enter the tests.

### Sources and record

Section 18 distinguishes this model from existing work. A search on 27 December 2026 covered arXiv, Crossref and available citation records for Fresnel mirror blocking, geometric flow compression, mirror path lengths and propagation time. No prior treatment of this particular transition was identified. We used Grena's §4.1.3 for the physical meaning of blocking and the Sharma et al. bibliographic record for related work.

[49 selected development records](development.jsonl) include [16 research checks](trace.jsonl), progress, section drafts and program construction. Use the final programs for reproduction.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers including supervision and computing resources, 50% each. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, mathematical derivations, programming, writing and verification. Text and data CC BY 4.0; code Apache-2.0.
