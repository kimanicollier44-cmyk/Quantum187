# Quantum187

![cover](https://raw.githubusercontent.com/kimanicollier44-cmyk/Quantum187/main/assets/cover.png)

**187 divisions. 87 quantum repos merged + 100 more to create. One engine.**
*The original merge — Darion's whole quantum fleet plus the next 100 repos to build, in a single offline core.*

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![stdlib](https://img.shields.io/badge/stdlib-only-2ea44f)
![dependencies](https://img.shields.io/badge/dependencies-0-cb3837)
![tests](https://img.shields.io/badge/tests-40_passing-2ea44f)
![CHECKS](https://img.shields.io/badge/CHECKS-418%2F418-2ea44f)
![divisions](https://img.shields.io/badge/divisions-187-7c3aed)
![merged](https://img.shields.io/badge/merged-87-0e7c61)
![planned](https://img.shields.io/badge/planned-100-e67e22)
![Docker](https://img.shields.io/badge/Docker-ready-2496ED?logo=docker&logoColor=white)
![offline](https://img.shields.io/badge/offline-deterministic-0e7c61)
![SIx Core](https://img.shields.io/badge/SIx_Core-14_HOLD_gates-b60205)
![Argon 4](https://img.shields.io/badge/Argon_4-DECIDER-836EF9)
![CI](https://github.com/kimanicollier44-cmyk/Quantum187/actions/workflows/ci.yml/badge.svg)
![Docker Publish](https://github.com/kimanicollier44-cmyk/Quantum187/actions/workflows/docker-publish.yml/badge.svg)

> **Workflow badge note (honest):** unlike its sister repos, the two
> GitHub Actions badges above are **live** — both were verified at
> README write time (HTTP 200, both showing **passing**), which means
> `ci.yml` and `docker-publish.yml` have already been pasted into
> `.github/workflows/` on this repo and have run. Every shields.io
> badge above was also verified live (HTTP 200).

---

## What is this about?

Quantum187 by Darion Kellar merges **all 87 live quantum repos** on
kimanicollier44-cmyk (57 quantum-named + 23 quantum physics labs + 7
quantum-adjacent) into ONE engine as merged divisions, **plus a
registry of 100 NEW quantum repos to create** as planned divisions —
**187 divisions total**, organised into **12 thematic lanes**, routed
O(1) by id, name, or codename (`Q187-001` … `Q187-187`). Planned
divisions are a registry of repos TO CREATE — they are labelled
`planned` everywhere and are not claimed to exist yet.

This is the base registry the bigger merges extend: Q187x2 (374
divisions) and Q187x3 (561 divisions) both carry divisions 1–187
identical in order to the registry defined here.

Above the divisions sit two layers, in Darion's house pattern:

- **SIx Core** — Neural Core 5-state machine (IDLE → LISTENING →
  THINKING → RESPONDING → LEARNING), sha256 hash-chained audit ledger,
  14 HOLD gates.
- **Gemini Argon 4 DECIDER** — council seat, names-only and offline:
  MAP → MODEL → STRESS → DECIDE, thinking tiers 2048 / 8192 / 32768,
  tighten-only, sha256 trace. No live call is ever made.

Pure Python standard library. Offline, deterministic, no network, no
live quantum hardware.

---

## 🧰 Tech Stack Badges & Full Architecture Tech Stack

### 💻 Core Programming Languages & Core Systems

- **Python 3.12** — the whole system is ONE file, `main.py` (1,066
  lines), pure standard library: `argparse`, `hashlib`, `json`, `os`,
  `statistics`, `sys`, `time`. That is the complete import list — there
  is nothing else.
- **Deterministic offline core** — an in-memory division registry of
  187 `_div()` records, all with an identical key shape
  (`DIVISION_KEYS`), served by one generic engine.
- **One generic engine** — `division_model()` scores every division the
  same way: a sha256-seeded swing around the division's baseline,
  clamped to 0–100, labelled STRONG / STEADY / DEVELOPING. Same shape,
  same cost, all 187 divisions — no division gets a bigger build than
  another.
- **SIx Core layer** — Neural Core 5-state machine with a legal
  transition map (illegal transitions raise `IllegalTransitionError`),
  a sha256 hash-chained audit ledger (tampering fails verification),
  and 14 HOLD gates.
- **Council layer** — Gemini Argon 4 Extended Thinking DECIDER model
  (MAP → MODEL → STRESS → DECIDE, tighten-only, sha256 trace).
- **Registry provenance** — merged divisions carry their source group:
  A = 57 quantum-named, B = 23 quantum physics labs, C = 7
  quantum-adjacent. Planned divisions all carry source group `planned`.

### ⛓️ Web3 & Infrastructure

- **None — offline by design.** Quantum187 makes no Web3 calls of any
  kind: no RPC, no `web3`, no wallet, no chain transactions, nothing
  moves money. The SIx HOLD gate layer explicitly blocks
  `live_chain_transaction` and `financial_transaction`.
- **Quantum content is modelled, not connected** — QKD, Shor, QEC,
  teleportation and the other quantum repos appear as deterministic
  local simulation-model divisions in the registry. No live quantum
  hardware is used or claimed; `live_quantum_hardware` is itself a
  HOLD-gated action.
- **The only "infrastructure" is the registry itself** — 187 divisions
  indexed in memory, on the machine running the file.

### ⚙️ Platform Support & Hardware Architecture

- **Any OS** that runs Python 3.12 or Docker: Linux, macOS, Windows.
- **x86_64 and ARM** — pure-Python stdlib, no compiled extensions.
- **No GPU, no network, no special hardware** required: it runs on a
  laptop, a Raspberry Pi-class board, or a slim container.
- **Quantum hardware: none.** Every quantum division is a local
  simulation model — no QPU, no cloud quantum backend, no cryogenics.

### ⚡ Low-Level Infrastructure & Performance

- **O(1) routing** — the registry is indexed by plain dicts on id,
  name, codename and lane (`BY_ID`, `BY_NAME`, `BY_CODENAME`,
  `BY_LANE`), plus a keyword index for free-text routing. A lookup is
  a dict hit, not a scan.
- **Zero network latency by design** — no network calls and no disk
  I/O in any lookup path. Local lookups are measured, not assumed:
  `latency_self_test()` over 2,000 lookups measured **mean ≈ 0.21 µs,
  p95 ≈ 0.23 µs** on the build machine. No claim of literal 0.00 ms is
  made.
- **sha256 hash-chained audit ledger** — every cycle receipt is linked
  to the previous ledger entry; tampering breaks verification.
- **Deterministic cycle receipt** — one 187-division pass always
  produces the same receipt:
  `f777be924a695c2c876abbee6824887a5f81c7c37fdca74337d10be9236fe63e`
  (mean score 81.84).
- **Logical ticks, never wall clock** — the SIx core history is stamped
  with logical ticks, so runs are reproducible byte for byte.

### 🛠️ DevOps & Build Tools

- **Docker** — `python:3.12-slim` image; the Dockerfile copies
  `main.py`, `README.md` and `ABOUT.txt` and runs the demo as its
  command. Published image (after the owner's workflow paste + first
  publish): `credkellar/quantum187:latest`.
- **pytest** — 40 tests in `tests/test_main.py` (dev-only tool; the
  runtime itself needs nothing).
- **Built-in CHECKS** — `python main.py checks` runs the full
  self-check suite: **418/418** (44 core checks + exactly 2 checks per
  division × 187).
- **GitHub Actions** — `ci.yml` + `docker-publish.yml` live in
  `.github/workflows/` on this repo (owner-pasted); both workflow
  badges above are live and showing passing.
- **Pillow (PIL)** — used only by `make_cover.py` to generate the cover
  art; not a runtime dependency.

### ☁️ Cloud Providers

- **NONE.** No cloud providers, no hosted APIs, no SaaS dependencies.
  The core runs fully offline and local. The Argon council seat is
  names-only: the `GEMINI_API_KEY` name is presence-checked only — its
  value is never read into logic, printed, or committed, and no Gemini
  call is ever made.

---

## The 12 lanes

| Lane | Title | Divisions |
|---|---|---:|
| algorithms | Quantum Algorithms | 19 |
| error-correction | Error Correction & Fault Tolerance | 15 |
| quantum-information | Quantum Information | 20 |
| hardware | Qubit Hardware & Control | 24 |
| photonics-networks | Photonics & Quantum Networks | 19 |
| sensing | Quantum Sensing & Imaging | 13 |
| materials-many-body | Materials & Many-Body Physics | 33 |
| quantum-ai | Quantum AI & Learning | 4 |
| crypto-security | Quantum Crypto & Security | 14 |
| simulation-core | Simulation & Core Engines | 6 |
| physics-frontier | Physics Frontier | 18 |
| adjacent-systems | Quantum-Adjacent Systems | 2 |
| **Total** | | **187** |

The registry splits **87 merged + 100 planned**:

- **Merged (ids 1–87)** — Darion's live repos on kimanicollier44-cmyk:
  group A (57 quantum-named, ids 1–57, from ACD-QUANTUM to
  VariationalQuantum-Lab), group B (23 quantum physics labs, ids 58–80,
  from AnalogueGravity-Lab to TrappedIon-Lab), group C (7
  quantum-adjacent, ids 81–87, from BellPair-Factory to TimeCrystal-Q).
- **Planned (ids 88–187)** — 100 NEW quantum repos to create, from
  QuantumSearch-Lab to QuantumPlasma-Lab, opening with the next-wave
  ten (QuantumSearch-Lab, QuantumSpinLiquid-Lab, FloquetEngineering-Lab,
  QuantumPolaron-Lab, QuantumThermalization-Lab, WeylSemimetal-Lab,
  ExcitonPolariton-Lab, SpinOrbitCoupling-Lab, MoireMaterials-Lab,
  WaveguideQED-Lab) and closing on the physics-frontier eleven
  (QuantumCosmology-Lab … QuantumPlasma-Lab). Planned #40 is
  LevitatedOptomechanics-Lab — a check in the code guards it by name,
  so no near-duplicate can slip into that slot.

---

## What this does? — Step-by-step

A full run, end to end, with real output captured from the shipped code.

**Step 1 — See the shape of the fleet.** One command lists all 12 lanes
with their division counts:

```bash
python main.py lanes
```

```text
algorithms               Quantum Algorithms                         19 divisions
error-correction         Error Correction & Fault Tolerance         15 divisions
quantum-information      Quantum Information                        20 divisions
hardware                 Qubit Hardware & Control                   24 divisions
photonics-networks       Photonics & Quantum Networks               19 divisions
sensing                  Quantum Sensing & Imaging                  13 divisions
materials-many-body      Materials & Many-Body Physics              33 divisions
quantum-ai               Quantum AI & Learning                      4 divisions
crypto-security          Quantum Crypto & Security                  14 divisions
simulation-core          Simulation & Core Engines                  6 divisions
physics-frontier         Physics Frontier                           18 divisions
adjacent-systems         Quantum-Adjacent Systems                   2 divisions
```

**Step 2 — List the whole fleet.** All 187 divisions, grouped by lane,
each tagged merged or planned:

```bash
python main.py divisions
```

```text
QUANTUM187 — 187 divisions: 87 merged + 100 planned, one engine

[Quantum Algorithms]
  004 QuantumAnnealer-Lab                                  [merged] QuantumAnnealer — merged live repo division
  021 QuantumGames-Lab                                     [merged] QuantumGames — merged live repo division
  030 QuantumMonteCarlo-Lab                                [merged] QuantumMonteCarlo — merged live repo division
  032 QuantumOracles-Lab                                   [merged] QuantumOracles — merged live repo division
  033 QuantumPhaseEstimation-Lab                           [merged] QuantumPhaseEstimation — merged live repo division
  ...
```

**Step 3 — Split merged from planned.** The two halves of the registry
are separate views — the live repos, and the repos to create:

```bash
python main.py merged
python main.py planned
```

```text
MERGED — 87 live repos from kimanicollier44-cmyk
  001 ACD-QUANTUM                                          [merged] ACD QUANTUM — merged live repo division
  002 Quantum-Discord-Bot                                  [merged] Quantum Discord Bot — merged live repo division
  003 Quantum-Synthetic-Intelligence-Cynefin-Solver        [merged] Quantum Synthetic Intelligence Cynefin Solver — merged live repo division
  ...

PLANNED — 100 new quantum repos to create (registry only, not yet built)
  088 QuantumSearch-Lab                                    [planned] QuantumSearch — planned repo to create division
  089 QuantumSpinLiquid-Lab                                [planned] QuantumSpinLiquid — planned repo to create division
  090 FloquetEngineering-Lab                               [planned] FloquetEngineering — planned repo to create division
  ...
```

**Step 4 — Route to one division in O(1).** The router resolves a name,
id or codename through the dict indexes — here a merged division:

```bash
python main.py route QKD-Lab
```

```text
056 QKD-Lab (Q187-056) — Quantum Crypto & Security
Status: merged | Source group: A
Purpose: QKD — merged live repo division
Model: quantum simulation model | Focus: qkd
Inputs: division seed, lane parameter -> Outputs: division score, verdict label
Key metric: division score = 80 (STRONG)
```

**Step 5 — Inspect the last division in the registry.** Division 187 is
the tail of the planned wave — a planned division, labelled as such:

```bash
python main.py division 187
```

```text
187 QuantumPlasma-Lab (Q187-187) — Physics Frontier
Status: planned | Source group: planned
Purpose: QuantumPlasma — planned repo to create division
Model: quantum simulation model | Focus: quantumplasma
Inputs: division seed, lane parameter -> Outputs: division score, verdict label
Key metric: division score = 74 (STEADY)
```

**Step 6 — Score a whole lane.** Every division in a lane runs through
the same generic model; the lane render shows each score and the mean:

```bash
python main.py lane algorithms
```

```text
Quantum Algorithms — mean score 81.32
  004 QuantumAnnealer-Lab                                  division score: 81 (STRONG)
  021 QuantumGames-Lab                                     division score: 91 (STRONG)
  030 QuantumMonteCarlo-Lab                                division score: 86 (STRONG)
  032 QuantumOracles-Lab                                   division score: 90 (STRONG)
  033 QuantumPhaseEstimation-Lab                           division score: 65 (STEADY)
  ...
```

**Step 7 — Run one full cycle.** All 187 divisions are scored in id
order and the pass is sealed with a sha256 receipt:

```bash
python main.py cycle
```

```text
Quantum187 cycle: 187 divisions in id order (87 merged + 100 planned), mean score 81.84, receipt sha256 f777be924a695c2c876abbee6824887a5f81c7c37fdca74337d10be9236fe63e
```

Run it again — you get the identical receipt. That is the determinism
guarantee the whole system is built on.

**Step 8 — Prove the latency claim.** The self-test times 2,000 local
registry lookups:

```bash
python main.py latency
```

```json
{
  "lookups": 2000,
  "mean_us": 0.221,
  "p95_us": 0.231,
  "note": "zero network latency — local in-memory core, measured microsecond lookups"
}
```

(Measured on the run captured for this README; the build run measured
mean 0.209 µs. The point stands either way: microseconds, local, and
reported honestly — never claimed as literal 0 ms.)

**Step 9 — Render the SIx core layer.** The state machine, the gate
layer and the registry contract, in one view:

```bash
python main.py six
```

```text
SIx CORE — the core layer above Quantum187's 187 divisions
Neural Core states: IDLE -> LISTENING -> THINKING -> RESPONDING -> LEARNING
  route_query() runs LISTENING->THINKING->RESPONDING; run_cycle() runs
  THINKING, LEARNING appends the cycle receipt to the audit ledger.
HOLD gates: 14 (SIx gate layer; names modelled)
Registry: 87 merged + 100 planned = 187 divisions
```

**Step 10 — Get the council verdict.** The Argon DECIDER grades the
cycle MAP → MODEL → STRESS → DECIDE and signs it with a sha256 trace:

```bash
python main.py argon
```

```text
ARGON DECIDER — Gemini Argon 4 Extended Thinking (Gemini Pro Thinking Extended)
Role: DECIDER | Engine: gemini-2.5-pro | Model: google/gemini-carbon-4-extended-pro-thinking
Pipeline: MAP -> MODEL -> STRESS -> DECIDE | Tier: 32768 thinking tokens (stakes=final)
Policy: tighten-only: may lower a verdict (PROCEED -> CAUTION -> HOLD) or add required actions; may never loosen a verdict, raise a score, or override an SIx HOLD gate
Live calls: none — offline deterministic model, names-only seat
Base verdict: PROCEED -> DECIDE verdict: PROCEED
Trace sha256: 11cde1aec9d5f8476e55af97e4f2bb0cbe9522d7cb21d82495d849cc58393e92
  Required: Lift DEVELOPING divisions before a PROCEED verdict: QuantumChannel-Lab, QuantumMoney-Lab, QAOA-Lab, Superconductor-Lab, TopologicalQubit-Lab.
```

Note the honest wrinkle: the verdict is PROCEED, but the DECIDER still
attaches a required action naming the five DEVELOPING divisions. The
trace hash above is reproduced exactly by every run.

**Step 11 — See the full council picture.** SIx core state plus the
Argon verdict over one ledger-written cycle:

```bash
python main.py council
```

```text
QUANTUM187 COUNCIL — SIx core + Argon DECIDER
SIx core: rests at IDLE, ledger verified True, 14 HOLD gates
Argon DECIDER: base PROCEED -> verdict PROCEED (tier 32768, tighten-only)
Trace sha256: 11cde1aec9d5f8476e55af97e4f2bb0cbe9522d7cb21d82495d849cc58393e92
  Required: Lift DEVELOPING divisions before a PROCEED verdict: QuantumChannel-Lab, QuantumMoney-Lab, QAOA-Lab, Superconductor-Lab, TopologicalQubit-Lab.
```

**Step 12 — Verify everything.** The built-in suite re-checks the whole
system — registry shape, the 87 / 100 / 187 contract, router, models,
ledger, gates, decider, plus exactly 2 checks per division:

```bash
python main.py checks
# CHECKS 418/418

python -m pytest -q
# 40 passed
```

## How does this work? — step by step

The same pipeline every run, in order:

1. **📥 Load** — `main.py` builds the 187-record `DIVISIONS` registry
   at import: 87 merged live-repo divisions plus 100 planned
   divisions, every record the identical shape.
2. **🗂️ Index** — five dict indexes (`BY_ID`, `BY_NAME`, `BY_CODENAME`,
   `BY_LANE`, keyword index) are built once, so any later lookup is a
   single dict hit.
3. **🧭 Route** — a query (id, name, codename or keyword) resolves
   through the indexes in O(1); a miss returns `None`, never a scan.
4. **⚙️ Score** — the generic `division_model()` scores any division
   deterministically (sha256-seeded, 0–100, STRONG / STEADY /
   DEVELOPING); `lane_model()` aggregates a whole lane.
5. **🔁 Cycle** — `q187_cycle()` scores all 187 divisions in id order
   and signs the pass with a sha256 receipt — the same receipt on
   every run.
6. **🧠 SIx Core** — the 5-state Neural Core walks the cycle
   (LISTENING → THINKING → RESPONDING → LEARNING), appends the receipt
   to the hash-chained audit ledger, and the 14 HOLD gates block
   gated actions by construction.
7. **🏛️ Council** — the Argon 4 DECIDER grades the cycle
   MAP → MODEL → STRESS → DECIDE, tighten-only: it can lower the
   verdict or add required actions, never loosen it, and signs a
   sha256 trace.
8. **✅ Prove** — `run_checks()` re-asserts the whole contract
   (418 checks) and the pytest suite re-checks it from outside
   (40 tests): counts, the 87 / 100 / 187 contract,
   uniqueness, gates, ledger, decider.

---

## Explain each script — with a flowchart per script

### Master architecture

```mermaid
flowchart TD
    CLI["CLI - argparse modes in main.py"]
    REG["DIVISIONS registry - 187 records, identical shape"]
    IDX["O(1) indexes - by id, name, codename, lane, keyword"]
    ENG["Generic engine - division_model and lane_model"]
    SIXC["SIx Core - 5-state machine, hash-chained ledger, 14 HOLD gates"]
    ARGON["Argon DECIDER - MAP, MODEL, STRESS, DECIDE, tighten-only, sha256 trace"]
    CYCLE["q187_cycle - 187 divisions in id order plus sha256 receipt"]
    CHK["run_checks - 418 checks"]
    CLI --> REG
    REG --> IDX
    IDX --> ENG
    CLI --> SIXC
    SIXC --> CYCLE
    CYCLE --> ENG
    CYCLE --> ARGON
    CLI --> CHK
    CHK --> REG
```

The core is a local in-memory registry. Lookups are plain dict hits by
id, name, codename and lane — **zero network latency** by design (no
network calls, no disk I/O in lookup paths), with measured microsecond
local lookups (`latency` mode runs the self-test; it never claims
literally 0.00 ms).

### `main.py` — the whole engine (1,066 lines)

The single runtime file. Top to bottom it contains:

- **Constants and lanes** — project name, owner, source account, the 12
  lane ids and their display titles, and `DIVISION_KEYS`, the public
  key shape every division must carry.
- **The registry builder** — `_topic()` turns a repo name into a human
  topic (stripping `-Lab` / `-X` / `-Q` / `-Sim` / `-Router` /
  `-Factory` suffixes), and `_div()` builds one division dict (id,
  lane, name, codename `Q187-NNN`, status, source group, purpose,
  model type, inputs, outputs, key metric, focus, baseline, keywords).
  All 187 divisions are built by this one helper, so their shape
  cannot drift.
- **The 187 divisions** — one `_div()` call per division: ids 1–87
  merged (groups A/B/C), ids 88–187 the planned wave of 100 repos to
  create. `MERGED`, `PLANNED`, `MERGED_NAMES` and `PLANNED_NAMES` are
  derived views over the same tuple.
- **O(1) indexes and routing** — `BY_ID`, `BY_NAME`, `BY_CODENAME`,
  `BY_LANE` dicts plus a keyword index. `find_division()` resolves an
  id, name or codename in one dict hit; `route()` adds free-text
  keyword routing on top.
- **The generic engine** — `division_model()` derives a deterministic
  score from a sha256 seed of the division codename (baseline plus a
  0–20 swing, clamped 0–100); `lane_model()` averages a lane.
- **Latency self-test** — `latency_self_test()` times 2,000 dict
  lookups with `perf_counter_ns` and reports mean and p95 in
  microseconds.
- **The deterministic cycle** — `q187_cycle()` scores all 187 divisions
  in id order and hashes the canonical JSON of the results into the
  sha256 receipt.
- **Renders** — `render_divisions / merged / planned / lane /
  division / cycle / latency / six / argon / council` and `demo_text()`
  produce every text view the CLI prints.
- **SIx Core layer** — `SIX_TRANSITIONS` legal-transition map,
  `SIX_PARAMS` per-state appearance and role, `AuditLedger` (genesis
  entry, append, verify), `verify_ledger()`, and `Quantum187Core` with
  `transition()`, `route_query()` and `run_cycle()`. Illegal
  transitions raise `IllegalTransitionError`. The 14 `HOLD_GATES` and
  `gate_check()` sit beside the core.
- **Council layer** — `ARGON_SEAT` (names-only seat definition),
  `argon_key_present()` (presence check only), `argon_tier()` (2048 /
  8192 / 32768 by stakes), `tighten_verdict()` (the more restrictive
  verdict always wins), `argon_decide()` (the four-stage pipeline with
  STRESS negative controls and a sha256 trace), and
  `council_verdict()` (SIx core outcome plus Argon decision).
- **Checks and CLI** — `run_checks()` (418 checks) and `main()`, an
  argparse CLI with modes: `divisions`, `merged`, `planned`, `lanes`,
  `lane`, `division`, `route`, `query`, `cycle`, `latency`, `six`,
  `core`, `council`, `argon`, `decider`, `checks`, `demo` (no argument
  runs the demo).

```mermaid
flowchart TD
    A["main() - argparse CLI modes"]
    B["DIVISIONS - 187 records built by one helper"]
    C["Indexes - BY_ID, BY_NAME, BY_CODENAME, BY_LANE"]
    D["division_model - sha256-seeded deterministic score"]
    E["q187_cycle - all 187 in id order, sha256 receipt"]
    F["SIx Core - state machine, ledger, 14 HOLD gates"]
    G["Argon DECIDER - 4 stages, tighten-only, sha256 trace"]
    H["run_checks - 418 checks"]
    A --> B
    B --> C
    C --> D
    A --> F
    F --> E
    E --> D
    E --> G
    A --> H
    H --> B
```

### `tests/test_main.py` — pytest suite (391 lines, 40 tests)

The test suite pins the contract the README claims. It embeds the full
expected name list for all 187 divisions (`EXPECTED_ALL`, with merged =
first 87 and planned = the rest) and tests, in order: registry counts
(87 / 100 / 187) and exact names in exact order; source groups
(A = 57, B = 23, C = 7, planned), sequential ids, planned #40 being
LevitatedOptomechanics-Lab and QuantumDotSpin-Lab being absent;
identical key shape across all divisions; 12 lanes summing to 187, all
non-empty; O(1) index completeness and known lookups (id 187 is
QuantumPlasma-Lab, id 1 is ACD-QUANTUM, QKD-Lab is id 56); router hits
for merged and planned divisions (6 parametrized cases) and a clean
miss returning None; latency sanity; cycle receipt determinism and id
order; every lane rendering with every division name present (12
parametrized cases); merged / planned renders containing exactly their
own names; the per-division model being deterministic and in range for
all 187; the SIx legal walk through all 5 states, illegal transitions
raising, ledger verification and tamper failure, the 14 gates, and
`route_query()`; the Argon tier mapping, seat facts (offline, cannot
override), tighten-only behaviour with STRESS controls passing, trace
determinism, SIx gates forcing HOLD, and the API key value never
leaking into any render; the full council picture; and a full
`run_checks()` pass.

```mermaid
flowchart LR
    T1["Registry - counts, exact names, groups, ids, shape"]
    T2["Lanes and indexes - 12 lanes, O(1) lookups"]
    T3["Router - merged hit, planned hit, clean miss"]
    T4["Models and cycle - deterministic scores, receipt, order"]
    T5["Renders - lanes, merged, planned list their own names"]
    T6["SIx - legal walk, illegal raises, ledger, tamper, gates"]
    T7["Argon - tiers, tighten-only, stress, trace, key never leaks"]
    T8["Council - core IDLE, ledger verified, 14 gates"]
    T9["run_checks - full pass asserted"]
    T1 --> T2 --> T3 --> T4 --> T5 --> T6 --> T7 --> T8 --> T9
```

### `conftest.py` — pytest bootstrap (4 lines)

Four lines that make the test suite work from any working directory:
it inserts the repo root (the directory containing `conftest.py`) at
the front of `sys.path`, so `import main` inside the tests always finds
the engine next to it.

```mermaid
flowchart LR
    A["pytest starts"] --> B["conftest.py loads"]
    B --> C["sys.path insert 0 - repo root"]
    C --> D["tests import main from any cwd"]
```

### `make_cover.py` — PIL cover generator (109 lines)

Regenerates `assets/cover.png` at exactly 2736×912, in Darion's house
style, deterministically (fixed seed 20261127 — same image every run).
It draws a dark grid and a sparse 700-star field, violet and cyan
accent bars, a quantum-orbit emblem on the right (three tilted orbit
rings around a gold nucleus, with two gold halo circles), the title
block on the left (`QUANTUM187`, the "87 Quantum Repos Merged + 100
More To Create" subtitle, the "187 Divisions, One Engine" line, and
the SIx Core • Argon 4 DECIDER line), 11 lane chips in two rows, and a
bottom line with the offline / O(1) / receipt summary. Fonts are DejaVu
Sans (bold with a regular fallback), loaded from the system font path
with a PIL default fallback. Pillow is a cover-only tool — the runtime
never imports it.

```mermaid
flowchart LR
    A["Seeded RNG 20261127"] --> B["Dark grid plus star field, 2736 by 912"]
    B --> C["Orbit emblem - rings plus gold nucleus"]
    C --> D["Title block - name plus subtitles"]
    D --> E["Lane chips - 11 chips in 2 rows"]
    E --> F["assets cover.png"]
```

### `Dockerfile` — container build (5 lines)

Five lines: start from `python:3.12-slim`, set `/app` as the working
directory, copy in `main.py`, `README.md` and `ABOUT.txt`, and run the
demo as the container command. Any other mode is one argument away
(`docker run --rm credkellar/quantum187 python main.py checks`).

```mermaid
flowchart LR
    A["FROM python 3.12 slim"] --> B["WORKDIR app"]
    B --> C["COPY main.py"]
    C --> D["COPY README.md plus ABOUT.txt"]
    D --> E["CMD python main.py - the demo"]
```

---

## Why is this cool? — 10 reasons

1. **The whole fleet in one file.** 187 quantum divisions — every live
   quantum repo Darion has, plus the next 100 to build — behind one
   engine in a single 1,066-line Python file.
2. **The root of the family.** This registry is the base that Q187x2
   (374 divisions) and Q187x3 (561 divisions) extend — divisions 1–187
   here are the canonical order the whole 187-family is built on.
3. **A roadmap you can execute.** The 100 planned divisions are not a
   wish list in a doc — they are routed, scored, lane-organised
   registry entries with codenames, ready to be built wave by wave.
4. **Deterministic to the hash.** Run the cycle a thousand times, get
   the same sha256 receipt a thousand times:
   `f777be924a695c2c876abbee6824887a5f81c7c37fdca74337d10be9236fe63e`.
5. **Microsecond routing.** O(1) dict-index lookups measured at
   ≈ 0.21 µs mean over 2,000 lookups — the "zero latency" claim is a
   measurement printed by the code, not a slogan.
6. **A real core, not a script.** The SIx Neural Core state machine,
   hash-chained ledger and 14 HOLD gates give the registry an operating
   discipline most catalogue projects never have.
7. **A decider that can only say no.** The Argon DECIDER is
   tighten-only by construction — it can harden a verdict, never
   sweeten one, and its STRESS stage proves it on every run by
   rejecting a loosen attempt and a score-raise attempt.
8. **Every division is equal.** Identical key shape, identical model,
   exactly 2 checks each — all 187, from ACD-QUANTUM to
   QuantumPlasma-Lab. No lane is a second-class citizen.
9. **Zero dependencies, forever.** Pure stdlib means nothing to
   install, nothing to break, nothing to supply-chain. It will run in
   ten years exactly as it runs today.
10. **Auditable end to end.** Ledger chain, decision traces, 418
    built-in checks and 40 tests — every claim this README makes, the
    code re-proves on demand.

## What problems this solves? — 10 problems, 10 solutions

1. **Problem:** Darion's quantum work lives in 87 separate repos, and
   the build roadmap lives in a separate list — there is no single
   place that shows what exists and what comes next.
   **Solution:** one registry merging the 87 live repos and the 100
   planned repos into 187 divisions behind one router, each labelled
   merged or planned.
2. **Problem:** The fleet keeps growing into bigger merges, and each
   new merge needs a base registry it can trust not to shift.
   **Solution:** Quantum187 is that fixed base — Q187x2 and Q187x3 pin
   their first 187 divisions to this exact registry, in this exact
   order.
3. **Problem:** A 187-item catalogue is unusable if finding one item
   means scanning a list.
   **Solution:** O(1) dict indexes by id, name, codename and lane, plus
   a keyword index — any division is one lookup away, measured in
   microseconds.
4. **Problem:** "Fast" and "deterministic" claims in READMEs are
   usually marketing.
   **Solution:** a built-in latency self-test that prints measured
   microseconds, and a cycle whose sha256 receipt is identical on
   every run — both re-runnable by anyone.
5. **Problem:** Roadmap repos get built in the wrong order, twice, or
   not at all, because the plan is prose.
   **Solution:** the plan is data — 100 planned divisions with fixed
   ids, codenames and lanes, in build order, countable and checkable
   (`planned` mode lists exactly them).
6. **Problem:** AI deciders can be talked into loosening a safety
   verdict.
   **Solution:** a tighten-only DECIDER — verdicts can only move
   PROCEED → CAUTION → HOLD, score-raising is rejected in the STRESS
   stage, and SIx HOLD gates force HOLD outright.
7. **Problem:** After a run, nobody can prove what the system did.
   **Solution:** a sha256 hash-chained audit ledger for cycle receipts
   and a sha256 trace on every council decision; a tampered ledger
   entry fails verification, which is itself tested.
8. **Problem:** State machines in demo code accept any transition, so
   "states" mean nothing.
   **Solution:** a legal-transition map enforced in code — illegal
   transitions raise `IllegalTransitionError`, and the legal walk
   through all 5 states is a test.
9. **Problem:** Dependency rot — `pip install` breaks, packages vanish,
   catalogue tools die.
   **Solution:** zero runtime dependencies; Python 3.12 stdlib only,
   plus a slim Docker image for a frozen environment.
10. **Problem:** Planned work gets oversold as finished work.
    **Solution:** status is structural — every division carries
    `merged` or `planned`, every render shows it, the planned view
    says "registry only, not yet built", and CHECKS assert the exact
    87 / 100 split.

---

## Who is this for? — 🎯

- **Darion Kellar** — the fleet owner: one place to see, count, score
  and route all 87 live quantum repos plus the 100-repo build roadmap.
- **Future builders of the planned repos** — every planned division
  already has an id, codename, lane and purpose, so a repo can be
  picked up and built in id order without re-planning.
- **Reviewers and auditors** — anyone who wants to verify a claim in
  this README can re-run `python main.py checks` and the test suite
  and watch the code re-prove it.
- **Contributors and collaborators** — one file, one record shape,
  one router: the whole system can be learned from `main.py` in one
  sitting.

## Who is this against? — ⚔️

Not a person — a set of failure modes this design fights by
construction:

- **🧩 Registry drift** — the 87 / 100 / 187 contract is hard-asserted in the
  checks, so the base registry every later engine inherits cannot
  silently change.
- **👯 Duplicate or colliding repos** — hard checks reject duplicate
  names and codenames across all 187 divisions.
- **📢 Oversold plans** — planned divisions are labelled `planned`
  everywhere; the counts are always stated as 87 merged + 100
  planned, never blurred into "repos built".
- **🔓 Loosened safety verdicts** — the DECIDER is tighten-only and
  the SIx HOLD gates force HOLD; no prompt or parameter can sweeten
  a verdict.
- **📦 Dependency rot** — zero runtime dependencies: nothing to
  install, break, or supply-chain.
- **🧾 Unverifiable claims** — every headline number (counts,
  receipt, latency) is measured by the shipped code and re-provable
  on demand.

## Where to install this? — 📍

- **Any machine with Python 3.12+** — a laptop, a desktop, a small
  server, or a Raspberry Pi-class board; Linux, macOS or Windows.
- **Any ordinary working directory** — `git clone` it next to your
  other projects; no admin rights, no system changes, nothing
  installed globally.
- **Inside Docker** — the slim `python:3.12-slim` image runs it in a
  frozen container (see Step 8 below).
- **In CI** — the same `ci.yml` smoke run works on any GitHub Actions
  runner; the engine itself needs no network, no GPU and no quantum
  hardware anywhere it runs.

## How to install this? — Step by step

**Step 1 — Get the code.**

```bash
git clone https://github.com/kimanicollier44-cmyk/Quantum187.git
cd Quantum187
```

**Step 2 — Check your Python.** You need Python 3.12 or newer. Nothing
else — there are no packages to install for the runtime.

```bash
python --version   # 3.12.x or newer
```

**Step 3 — Run the demo.** This is the whole system in one pass: all
187 divisions, the cycle receipt, the latency line, the SIx core and
the council verdict.

```bash
python main.py
```

**Step 4 — Explore the registry.**

```bash
python main.py lanes                    # the 12 lanes and their counts
python main.py divisions                # all 187 divisions by lane
python main.py merged                   # the 87 live repos only
python main.py planned                  # the 100 repos to create only
python main.py route QKD-Lab            # O(1) route to one division
python main.py division 187             # one division in detail
python main.py lane algorithms          # one lane, scored
```

**Step 5 — Run the layers directly.**

```bash
python main.py cycle       # one deterministic 187-division pass + receipt
python main.py latency     # measured lookup latency (microseconds)
python main.py six         # SIx core layer (alias: core)
python main.py argon       # Argon DECIDER verdict + trace (alias: decider)
python main.py council     # SIx core + Argon verdict together
```

**Step 6 — Verify it yourself.**

```bash
python main.py checks   # CHECKS 418/418
```

**Step 7 — (Optional) run the test suite.** pytest is the only dev
tool; install it only if you want the tests:

```bash
pip install pytest
python -m pytest -q   # 40 passed
```

**Step 8 — (Optional) run it in Docker.**

```bash
docker build -t quantum187 .
docker run --rm quantum187
docker run --rm quantum187 python main.py checks
```

Once the owner has pasted the workflows and the first Docker Publish
run has landed, the published image works too:

```bash
docker pull credkellar/quantum187:latest
docker run --rm credkellar/quantum187:latest python main.py cycle
```

**Step 9 — (Optional) regenerate the cover.** Pillow is needed for
this one script only:

```bash
pip install Pillow
python make_cover.py   # writes assets/cover.png, 2736x912
```

## Requirements

- **Python 3.12+** — standard library only (`argparse`, `hashlib`,
  `json`, `os`, `statistics`, `sys`, `time`).
- **Zero runtime dependencies** — nothing to pip install to run the
  engine.
- **pytest** — dev/test only, for `tests/test_main.py`.
- **Pillow** — only for regenerating the cover (`make_cover.py`).
- **Docker** — optional, for the slim container run.
- **No network, no API keys, no quantum hardware** — the
  `GEMINI_API_KEY` name is presence-checked only for the Argon seat
  label; nothing requires it and its value is never used.

---

## FULL project structure tree

```text
Quantum187/
├── main.py                  # the whole engine (1,066 lines): registry of 187
│                            #   divisions, O(1) indexes, generic model, cycle,
│                            #   SIx Core, Argon DECIDER, CHECKS, argparse CLI
├── tests/
│   └── test_main.py         # pytest suite (391 lines, 40 tests)
├── conftest.py              # pytest bootstrap (4 lines): repo root on sys.path
├── make_cover.py            # PIL cover generator (109 lines) -> assets/cover.png
├── Dockerfile               # python:3.12-slim, CMD runs the demo
├── requirements.txt         # no runtime dependencies (notes only)
├── README.md                # this file
├── ABOUT.txt                # exactly-350-character repo description
├── .gitignore               # __pycache__ / *.pyc / .pytest_cache
├── assets/
│   └── cover.png            # 2736x912 cover, 154,167 bytes (owner-uploaded binary)
└── .github/
    └── workflows/           # owner-pasted (the GitHub App cannot write workflows)
        ├── ci.yml
        └── docker-publish.yml
```

---

## Verified numbers

All numbers below were run, not claimed, against the shipped code at
head `f45c0867`:

- **Divisions:** 187 total = **87 merged + 100 planned**, in **12
  lanes**, codenames `Q187-001` … `Q187-187`
- **main.py:** 1,066 lines, pure Python standard library, zero runtime
  dependencies
- **pytest:** 40 passed
- **CHECKS:** 418/418 (44 core checks + 2 per division × 187)
- **Cycle receipt:** sha256
  `f777be924a695c2c876abbee6824887a5f81c7c37fdca74337d10be9236fe63e`,
  mean score 81.84, identical on every run
- **Argon trace (final stakes):** sha256
  `11cde1aec9d5f8476e55af97e4f2bb0cbe9522d7cb21d82495d849cc58393e92`,
  verdict PROCEED (base PROCEED, tier 32768, tighten-only), with a
  required action naming the 5 DEVELOPING divisions
- **Latency:** mean ≈ 0.21 µs, p95 ≈ 0.23 µs over 2,000 local lookups
- **ABOUT.txt:** exactly 350 characters
- **Cover:** 2736×912 PNG, 154,167 bytes
- **Workflow badges:** live — `ci.yml` and `docker-publish.yml` badges
  verified HTTP 200 and showing passing at README write time

## Honest scope

- The **100 planned divisions are a registry of repos TO CREATE**
  (ids 88–187). They are labelled `planned` in every view and are
  **not claimed to exist yet**. Only the 87 merged divisions correspond
  to live repos on kimanicollier44-cmyk.
- Every division is an **offline model** — a deterministic local score
  over registry data. Nothing calls a live vendor, chain, cloud or
  model API, nothing moves money, and no live quantum hardware is used
  or claimed. **Simulation only.**
- The council seat is an **offline model too**: the Argon DECIDER is a
  deterministic local decision model under a names-only seat label (no
  Gemini API call — the key is presence-checked by name only, its value
  never read, never printed, never committed).
- The 14 HOLD gate names are **modelled generically** (the count of 14
  is grounded in Darion's SIx project; the name list is this build's
  own modelling, labelled as such in the code).
- **Zero latency means zero NETWORK latency**: the core is local and
  in-memory; local lookups are measured in microseconds and reported
  honestly by `latency_self_test()`. No claim of literal 0.00 ms is
  made.
- The Docker Hub image `credkellar/quantum187:latest` exists only after
  the workflow paste plus the two `DOCKERHUB_USERNAME` /
  `DOCKERHUB_TOKEN` repo secrets and a first Docker Publish run; until
  then, build the image locally from the Dockerfile.

By Darion Kellar.

## Gemini live door (DECIDER seat)

The Argon DECIDER seat now carries a **live Gemini door**, wired into
the existing single decider (`argon_decide()`) — there is no parallel
second Gemini feature. With a `GEMINI_API_KEY` present in the
environment (name only; the value is read at call time only and never
printed, logged or committed), `gemini_live_decide()` makes one real
`generateContent` call (stdlib urllib, model `gemini-2.5-flash` by
default, `GEMINI_MODEL` overrides) and folds the reply in
**tighten-only**: a Gemini reply can never loosen the decider verdict
or an SIx HOLD gate. With **no key the door is OFF and makes zero
network attempts**. Receipts carry request/response hashes only.

Status: **live-capable, key-gated / NOT verified-live** — the response
parser is tested with mocked responses only. Try it with
`python main.py gemini` (status, or pass prompt text for one call).
