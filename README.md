# Quantum187

By Darion Kellar.

**Quantum187** merges ALL 87 live quantum repos from
kimanicollier44-cmyk into ONE engine — 57 quantum-named repos, 23 quantum
physics labs, and 7 quantum-adjacent repos — PLUS a registry of 100 NEW
quantum repos to create, held as planned divisions.

**187 divisions total: 87 merged + 100 planned**, organised into 12
thematic lanes, routed O(1) by id, name, or codename (`Q187-001` …
`Q187-187`). Planned divisions are a registry of repos to create — they
are labelled `planned` everywhere and are not claimed to exist yet.

Above the divisions:

- **SIx Core** — 5-state Neural Core machine (IDLE → LISTENING →
  THINKING → RESPONDING → LEARNING), hash-chained audit ledger, 14 HOLD
  gates.
- **Gemini Argon 4 DECIDER** — council seat, names-only and offline:
  MAP → MODEL → STRESS → DECIDE, tiers 2048 / 8192 / 32768, tighten-only,
  sha256 trace. No live call is ever made.

Pure Python standard library. Offline, deterministic, no network, no
live quantum hardware.

## Run

```bash
python3 main.py            # demo
python3 main.py divisions  # all 187 divisions by lane
python3 main.py merged     # the 87 merged divisions
python3 main.py planned    # the 100 planned divisions
python3 main.py lanes      # lane counts
python3 main.py lane algorithms
python3 main.py route QKD-Lab          # route / query a division
python3 main.py division QuantumInternet-Lab
python3 main.py cycle      # one 187-division pass + sha256 receipt
python3 main.py latency    # local O(1) lookup self-test (microseconds)
python3 main.py six        # SIx Core layer
python3 main.py argon      # Argon DECIDER verdict + trace
python3 main.py checks     # full CHECKS self-test
python3 -m pytest tests/   # test suite
python3 make_cover.py      # regenerate assets/cover.png (2736x912)
```

## Files

- `main.py` — the whole engine: registry, SIx Core, Argon DECIDER, CLI
- `tests/test_main.py` — pytest suite
- `ABOUT.txt` — 350-character project description
- `make_cover.py` / `assets/cover.png` — cover artwork, 2736×912
- `Dockerfile`, `requirements.txt` (stdlib only), `conftest.py`
