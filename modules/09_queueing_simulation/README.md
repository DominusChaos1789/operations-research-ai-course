# Module 09 — Queueing Systems and Simulation

## Learning objectives
* Use Kendall notation and Little's law.
* Compute performance measures of M/M/1, M/M/c and M/M/1/K queues.
* Build a discrete-event simulation and compare it with the formulas.
* Choose the number of servers with a cost model.

## Readings
| Book | Sections |
|------|----------|
| Taha (10th ed.) | Ch. 18 *Queuing Systems* (pure birth/death, generalized Poisson model, specialized Poisson queues, M/G/1, decision models); Ch. 19 *Simulation Modeling* |
| Hillier & Lieberman | *Queueing Theory*; *Application of Queueing Theory*; *Simulation* |
| Winston | *Queuing Theory*; *Simulation* |
| Gross et al. | *Fundamentals of Queueing Theory*, Ch. 1-2 |

## Key ideas
* **Little's law:** `L = λ_eff W`, `Lq = λ_eff Wq`, `W = Wq + 1/μ`.
* **M/M/1** (ρ = λ/μ < 1): `L = ρ/(1−ρ)`, `P(n) = (1−ρ)ρ^n`.
* **M/M/c (Erlang C):** probability of waiting `C(c, r)`, `Lq = C·ρ/(1−ρ)`. Pooling servers reduces
  waiting dramatically.
* **M/M/1/K:** finite room; arrivals are lost with probability `P_K`; always stable.
* **M/G/1 (Pollaczek-Khinchine):** `Lq = (λ²σ² + ρ²) / (2(1−ρ))`; deterministic service halves Lq.
* **Simulation:** generate inter-arrival and service times, track server availability, discard a
  warm-up period. Near saturation (ρ → 1) estimates converge slowly — run longer or replicate.

## Lab (`lab.py`)
A bank with λ = 18/h and μ = 10/h per teller: formula vs simulation for c = 2, 3, 4 (note the large
variance of the simulation at c = 2, ρ = 0.9), a car wash as M/M/1/K, and the cost-optimal number
of tellers.

## Exercises
**E9.1** A one-pump station: λ = 15/h, μ = 20/h. Compute ρ, L, Lq, W, Wq and P(at least 3 cars).
**E9.2** One fast server (μ = 40) or two slow servers (μ = 20 each) for λ = 30/h? Compare W and Wq — which is better and why do they disagree?
**E9.3** A call centre receives 120 calls/h; calls last 3 min on average. Fewest agents so that at most 20% of callers wait?
**E9.4** A barber shop holds at most 3 customers (1 chair + 2 waiting). λ = 4/h, μ = 3/h. What fraction of customers is lost? How many per 8-hour day?
**E9.5** λ = 50/h, μ = 12/h per server, server cost $30/h, waiting cost $45 per customer-hour in the system. Optimal c?
**E9.6** Simulate E9.2's two-server system and compare W with the formula.
**E9.7** Compare M/D/1 and M/M/1 (λ = 8, μ = 10) with the P-K formula and with a simulation.
**E9.8 (books).** Taha Problem Sets on specialized Poisson queues and decision models;
Hillier & Lieberman's M/M/s staffing problems.

## AI corner
Ask an LLM to write a SimPy version of `simulate_mmc` and compare outputs. Then ask it *why* the
simulated Wq at ρ = 0.9 differs from the formula by 15% — a good test of whether it understands
autocorrelation in queue simulations.

<details><summary>Answers</summary>

* E9.1: ρ = 0.75, L = 3, Lq = 2.25, W = 12 min, Wq = 9 min, P(n ≥ 3) = ρ³ = 0.4219.
* E9.2: fast server W = 6.00 min (Wq = 4.50); two servers W = 6.86 min (Wq = 3.86). The single fast server
  minimises time in system; two servers reduce waiting *before* service.
* E9.3: 9 agents (P(wait) = 0.196, Wq ≈ 11.8 s).
* E9.4: P(lost) = 0.366 → ≈ 11.7 lost customers per day; L = 1.85.
* E9.5: c = 6, ≈ $400.95/h.
* E9.6: simulated W ≈ 6.9 min vs 6.86 min.
* E9.7: Lq(M/D/1) = 1.6 = half of Lq(M/M/1) = 3.2; simulation ≈ 1.65.
</details>
