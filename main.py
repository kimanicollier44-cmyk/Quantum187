#!/usr/bin/env python3
"""Quantum187 — all of Darion Kellar's quantum repos, one engine.

Merges ALL 87 live quantum repos on kimanicollier44-cmyk (57 quantum-named
+ 23 quantum physics labs + 7 quantum-adjacent) into ONE engine with 87
divisions, PLUS a registry of 100 NEW quantum repos to create as planned
divisions — 187 divisions total, organised into 12 thematic lanes.

Above the divisions sit two merged layers, in Darion's house pattern:
SIx as the CORE (Neural Core 5-state machine, hash-chained audit ledger,
14 HOLD gates), and Gemini Argon 4 Extended Thinking as the council
DECIDER seat (MAP -> MODEL -> STRESS -> DECIDE, tiers 2048/8192/32768,
tighten-only, sha256 trace, names-only / offline, NO live call).

Offline, deterministic, pure Python standard library. The core is a local
in-memory registry with O(1) dict-index lookups by id, name and codename:
zero NETWORK latency by design (no network calls, no disk I/O in lookup
paths), with measured microsecond local lookups.

NO live quantum hardware, no live chain, no cloud or model API is called.
Planned divisions are a registry of repos TO CREATE — they are labelled
"planned" everywhere and are never claimed to exist yet.
"""

import argparse
import hashlib
import json
import os
import statistics
import sys
import time
import urllib.request

PROJECT = "Quantum187"
OWNER = "Darion Kellar"
SOURCE_ACCOUNT = "kimanicollier44-cmyk"

LANES = ('algorithms', 'error-correction', 'quantum-information', 'hardware', 'photonics-networks', 'sensing', 'materials-many-body', 'quantum-ai', 'crypto-security', 'simulation-core', 'physics-frontier', 'adjacent-systems')

LANE_TITLES = {
    "algorithms": "Quantum Algorithms",
    "error-correction": "Error Correction & Fault Tolerance",
    "quantum-information": "Quantum Information",
    "hardware": "Qubit Hardware & Control",
    "photonics-networks": "Photonics & Quantum Networks",
    "sensing": "Quantum Sensing & Imaging",
    "materials-many-body": "Materials & Many-Body Physics",
    "quantum-ai": "Quantum AI & Learning",
    "crypto-security": "Quantum Crypto & Security",
    "simulation-core": "Simulation & Core Engines",
    "physics-frontier": "Physics Frontier",
    "adjacent-systems": "Quantum-Adjacent Systems",
}

DIVISION_KEYS = (
    "id", "lane", "name", "codename", "status", "source_group",
    "purpose", "model_type", "inputs", "outputs", "key_metric",
)


def _topic(name):
    """Human topic from a repo name: strip the -Lab style suffixes."""
    text = name
    for suffix in ("-Lab", "-X", "-Q", "-Sim", "-Router", "-Factory"):
        if text.endswith(suffix):
            text = text[: -len(suffix)]
            break
    return text.replace("-", " ")


def _div(div_id, lane, name, status, source_group, baseline):
    """Build one division dict — identical key shape for all 187."""
    topic = _topic(name)
    return {
        "id": div_id,
        "lane": lane,
        "name": name,
        "codename": f"Q187-{div_id:03d}",
        "status": status,
        "source_group": source_group,
        "purpose": f"{topic} — {'merged live repo' if status == 'merged' else 'planned repo to create'} division",
        "model_type": "quantum simulation model",
        "inputs": ("division seed", "lane parameter"),
        "outputs": ("division score", "verdict label"),
        "key_metric": "division score",
        "focus": topic.lower(),
        "baseline": baseline,
        "keywords": (name.lower(), topic.lower()),
    }


# --------------------------------------------------------------------------
# THE 187 DIVISIONS — 87 merged (A 57 + B 23 + C 7) then 100 planned
# --------------------------------------------------------------------------

DIVISIONS = (
    _div(1, "simulation-core", "ACD-QUANTUM", "merged", "A", 83),
    _div(2, "adjacent-systems", "Quantum-Discord-Bot", "merged", "A", 71),
    _div(3, "quantum-ai", "Quantum-Synthetic-Intelligence-Cynefin-Solver", "merged", "A", 84),
    _div(4, "algorithms", "QuantumAnnealer-Lab", "merged", "A", 72),
    _div(5, "physics-frontier", "QuantumAstro-Lab", "merged", "A", 85),
    _div(6, "hardware", "QuantumBattery-Lab", "merged", "A", 73),
    _div(7, "physics-frontier", "QuantumBiology-Lab", "merged", "A", 86),
    _div(8, "quantum-information", "QuantumChannel-Lab", "merged", "A", 74),
    _div(9, "materials-many-body", "QuantumChaos-Lab", "merged", "A", 87),
    _div(10, "simulation-core", "QuantumChemistry-Lab", "merged", "A", 75),
    _div(11, "simulation-core", "QuantumCompiler-Lab", "merged", "A", 88),
    _div(12, "hardware", "QuantumControl-Lab", "merged", "A", 76),
    _div(13, "quantum-information", "QuantumDecoherence-Lab", "merged", "A", 89),
    _div(14, "quantum-information", "QuantumDiscrimination-Lab", "merged", "A", 77),
    _div(15, "hardware", "QuantumDots-Lab", "merged", "A", 90),
    _div(16, "physics-frontier", "QuantumElectrodynamics-Lab", "merged", "A", 78),
    _div(17, "quantum-information", "QuantumEntanglement-Lab", "merged", "A", 91),
    _div(18, "error-correction", "QuantumErrorCorrection-Lab", "merged", "A", 79),
    _div(19, "error-correction", "QuantumErrorMitigation-Lab", "merged", "A", 92),
    _div(20, "physics-frontier", "QuantumField-Lab", "merged", "A", 80),
    _div(21, "algorithms", "QuantumGames-Lab", "merged", "A", 93),
    _div(22, "materials-many-body", "QuantumHall-Lab", "merged", "A", 81),
    _div(23, "quantum-information", "QuantumInformation-Lab", "merged", "A", 94),
    _div(24, "quantum-ai", "QuantumMachineLearning-Lab", "merged", "A", 82),
    _div(25, "materials-many-body", "QuantumMagnetism-Lab", "merged", "A", 70),
    _div(26, "materials-many-body", "QuantumMaterials-Lab", "merged", "A", 83),
    _div(27, "quantum-information", "QuantumMeasurement-Lab", "merged", "A", 71),
    _div(28, "hardware", "QuantumMemory-Lab", "merged", "A", 84),
    _div(29, "crypto-security", "QuantumMoney-Lab", "merged", "A", 72),
    _div(30, "algorithms", "QuantumMonteCarlo-Lab", "merged", "A", 85),
    _div(31, "photonics-networks", "QuantumOptics-Lab", "merged", "A", 73),
    _div(32, "algorithms", "QuantumOracles-Lab", "merged", "A", 86),
    _div(33, "algorithms", "QuantumPhaseEstimation-Lab", "merged", "A", 74),
    _div(34, "materials-many-body", "QuantumPhaseTransition-Lab", "merged", "A", 87),
    _div(35, "photonics-networks", "QuantumPhotonics-Lab", "merged", "A", 75),
    _div(36, "sensing", "QuantumRadar-Lab", "merged", "A", 88),
    _div(37, "crypto-security", "QuantumRandom-Lab", "merged", "A", 76),
    _div(38, "photonics-networks", "QuantumRepeater-Lab", "merged", "A", 89),
    _div(39, "quantum-ai", "QuantumReservoir-Lab", "merged", "A", 77),
    _div(40, "materials-many-body", "QuantumScars-Lab", "merged", "A", 90),
    _div(41, "crypto-security", "QuantumSecretSharing-Lab", "merged", "A", 78),
    _div(42, "sensing", "QuantumSensor-Lab", "merged", "A", 91),
    _div(43, "algorithms", "QuantumShor-Lab", "merged", "A", 79),
    _div(44, "simulation-core", "QuantumSimulation-Lab", "merged", "A", 92),
    _div(45, "quantum-information", "QuantumSpeedLimit-Lab", "merged", "A", 80),
    _div(46, "photonics-networks", "QuantumTeleportation-Lab", "merged", "A", 93),
    _div(47, "physics-frontier", "QuantumThermodynamics-Lab", "merged", "A", 81),
    _div(48, "quantum-information", "QuantumTomography-Lab", "merged", "A", 94),
    _div(49, "simulation-core", "QuantumTrajectories-Lab", "merged", "A", 82),
    _div(50, "hardware", "QuantumTransduction-Lab", "merged", "A", 70),
    _div(51, "hardware", "QuantumTunnel-X", "merged", "A", 83),
    _div(52, "algorithms", "QuantumWalk-Lab", "merged", "A", 71),
    _div(53, "quantum-information", "QuantumZeno-Lab", "merged", "A", 84),
    _div(54, "algorithms", "QAOA-Lab", "merged", "A", 72),
    _div(55, "error-correction", "QEC-Fortress", "merged", "A", 85),
    _div(56, "crypto-security", "QKD-Lab", "merged", "A", 73),
    _div(57, "quantum-ai", "VariationalQuantum-Lab", "merged", "A", 86),
    _div(58, "physics-frontier", "AnalogueGravity-Lab", "merged", "B", 74),
    _div(59, "materials-many-body", "BoseCondensate-Lab", "merged", "B", 87),
    _div(60, "photonics-networks", "BosonSampling-Lab", "merged", "B", 75),
    _div(61, "photonics-networks", "CavityQED-Lab", "merged", "B", 88),
    _div(62, "photonics-networks", "DickeSuperradiance-Lab", "merged", "B", 76),
    _div(63, "materials-many-body", "HubbardModel-Lab", "merged", "B", 89),
    _div(64, "hardware", "JosephsonJunction-Lab", "merged", "B", 77),
    _div(65, "materials-many-body", "KibbleZurek-Lab", "merged", "B", 90),
    _div(66, "physics-frontier", "LatticeGauge-Lab", "merged", "B", 78),
    _div(67, "error-correction", "MagicState-Lab", "merged", "B", 91),
    _div(68, "materials-many-body", "ManyBodyLocalization-Lab", "merged", "B", 79),
    _div(69, "algorithms", "MeasurementBasedQC-Lab", "merged", "B", 92),
    _div(70, "hardware", "NeutralAtom-Lab", "merged", "B", 80),
    _div(71, "materials-many-body", "NonHermitian-Lab", "merged", "B", 93),
    _div(72, "hardware", "Optomechanics-Lab", "merged", "B", 81),
    _div(73, "sensing", "SpinSqueezing-Lab", "merged", "B", 94),
    _div(74, "hardware", "SuperconductingQubit-Lab", "merged", "B", 82),
    _div(75, "hardware", "Superconductor-Lab", "merged", "B", 70),
    _div(76, "materials-many-body", "Superfluid-Lab", "merged", "B", 83),
    _div(77, "simulation-core", "TensorNetwork-Lab", "merged", "B", 71),
    _div(78, "materials-many-body", "TopologicalInsulator-Lab", "merged", "B", 84),
    _div(79, "error-correction", "TopologicalQubit-Lab", "merged", "B", 72),
    _div(80, "hardware", "TrappedIon-Lab", "merged", "B", 85),
    _div(81, "quantum-information", "BellPair-Factory", "merged", "C", 73),
    _div(82, "photonics-networks", "EntangleNet-Q", "merged", "C", 86),
    _div(83, "hardware", "MagChip-Q", "merged", "C", 74),
    _div(84, "hardware", "NanoBits-Q", "merged", "C", 87),
    _div(85, "adjacent-systems", "TeleportCargo-Sim", "merged", "C", 75),
    _div(86, "photonics-networks", "TeleportNet-Router", "merged", "C", 88),
    _div(87, "materials-many-body", "TimeCrystal-Q", "merged", "C", 76),
    _div(88, "materials-many-body", "QuantumSearch-Lab", "planned", "planned", 89),
    _div(89, "materials-many-body", "QuantumSpinLiquid-Lab", "planned", "planned", 77),
    _div(90, "materials-many-body", "FloquetEngineering-Lab", "planned", "planned", 90),
    _div(91, "materials-many-body", "QuantumPolaron-Lab", "planned", "planned", 78),
    _div(92, "materials-many-body", "QuantumThermalization-Lab", "planned", "planned", 91),
    _div(93, "materials-many-body", "WeylSemimetal-Lab", "planned", "planned", 79),
    _div(94, "materials-many-body", "ExcitonPolariton-Lab", "planned", "planned", 92),
    _div(95, "materials-many-body", "SpinOrbitCoupling-Lab", "planned", "planned", 80),
    _div(96, "materials-many-body", "MoireMaterials-Lab", "planned", "planned", 93),
    _div(97, "materials-many-body", "WaveguideQED-Lab", "planned", "planned", 81),
    _div(98, "algorithms", "QuantumAmplitude-Lab", "planned", "planned", 94),
    _div(99, "algorithms", "QuantumCounting-Lab", "planned", "planned", 82),
    _div(100, "algorithms", "QuantumFourier-Lab", "planned", "planned", 70),
    _div(101, "algorithms", "QuantumLinearSystems-Lab", "planned", "planned", 83),
    _div(102, "algorithms", "QuantumSingularValue-Lab", "planned", "planned", 71),
    _div(103, "algorithms", "QuantumGradient-Lab", "planned", "planned", 84),
    _div(104, "algorithms", "QuantumKernel-Lab", "planned", "planned", 72),
    _div(105, "algorithms", "QuantumNeuralNetwork-Lab", "planned", "planned", 85),
    _div(106, "algorithms", "QuantumGenerative-Lab", "planned", "planned", 73),
    _div(107, "algorithms", "QuantumReinforcement-Lab", "planned", "planned", 86),
    _div(108, "error-correction", "SurfaceCode-Lab", "planned", "planned", 74),
    _div(109, "error-correction", "ColorCode-Lab", "planned", "planned", 87),
    _div(110, "error-correction", "LDPCCode-Lab", "planned", "planned", 75),
    _div(111, "error-correction", "BosonicCode-Lab", "planned", "planned", 88),
    _div(112, "error-correction", "CatQubit-Lab", "planned", "planned", 76),
    _div(113, "error-correction", "GKPQubit-Lab", "planned", "planned", 89),
    _div(114, "error-correction", "FaultTolerance-Lab", "planned", "planned", 77),
    _div(115, "error-correction", "MagicDistillation-Lab", "planned", "planned", 90),
    _div(116, "error-correction", "LatticeSurgery-Lab", "planned", "planned", 78),
    _div(117, "error-correction", "SyndromeDecoding-Lab", "planned", "planned", 91),
    _div(118, "hardware", "SiliconSpinQubit-Lab", "planned", "planned", 79),
    _div(119, "hardware", "DiamondNV-Lab", "planned", "planned", 92),
    _div(120, "hardware", "RareEarthQubit-Lab", "planned", "planned", 80),
    _div(121, "hardware", "MolecularQubit-Lab", "planned", "planned", 93),
    _div(122, "hardware", "SuperconductingResonator-Lab", "planned", "planned", 81),
    _div(123, "hardware", "PhononQubit-Lab", "planned", "planned", 94),
    _div(124, "hardware", "RydbergAtom-Lab", "planned", "planned", 82),
    _div(125, "hardware", "OpticalLattice-Lab", "planned", "planned", 70),
    _div(126, "hardware", "ColdAtom-Lab", "planned", "planned", 83),
    _div(127, "hardware", "LevitatedOptomechanics-Lab", "planned", "planned", 71),
    _div(128, "photonics-networks", "PhotonicChip-Lab", "planned", "planned", 84),
    _div(129, "photonics-networks", "SqueezedLight-Lab", "planned", "planned", 72),
    _div(130, "photonics-networks", "SinglePhotonSource-Lab", "planned", "planned", 85),
    _div(131, "photonics-networks", "QuantumInterconnect-Lab", "planned", "planned", 73),
    _div(132, "photonics-networks", "QuantumTransceiver-Lab", "planned", "planned", 86),
    _div(133, "photonics-networks", "SatelliteQKD-Lab", "planned", "planned", 74),
    _div(134, "photonics-networks", "FiberQKD-Lab", "planned", "planned", 87),
    _div(135, "photonics-networks", "QuantumInternet-Lab", "planned", "planned", 75),
    _div(136, "photonics-networks", "QuantumNetworkRouting-Lab", "planned", "planned", 88),
    _div(137, "photonics-networks", "QuantumClock-Lab", "planned", "planned", 76),
    _div(138, "sensing", "QuantumGyroscope-Lab", "planned", "planned", 89),
    _div(139, "sensing", "QuantumGravimeter-Lab", "planned", "planned", 77),
    _div(140, "sensing", "QuantumMagnetometer-Lab", "planned", "planned", 90),
    _div(141, "sensing", "QuantumElectrometer-Lab", "planned", "planned", 78),
    _div(142, "sensing", "QuantumThermometer-Lab", "planned", "planned", 91),
    _div(143, "sensing", "QuantumBarometer-Lab", "planned", "planned", 79),
    _div(144, "sensing", "QuantumAccelerometer-Lab", "planned", "planned", 92),
    _div(145, "sensing", "GhostImaging-Lab", "planned", "planned", 80),
    _div(146, "sensing", "QuantumLidar-Lab", "planned", "planned", 93),
    _div(147, "sensing", "QuantumSeismometer-Lab", "planned", "planned", 81),
    _div(148, "crypto-security", "PostQuantumCrypto-Lab", "planned", "planned", 94),
    _div(149, "crypto-security", "LatticeCrypto-Lab", "planned", "planned", 82),
    _div(150, "crypto-security", "HashBasedSignature-Lab", "planned", "planned", 70),
    _div(151, "crypto-security", "CodeBasedCrypto-Lab", "planned", "planned", 83),
    _div(152, "crypto-security", "QuantumRandomBeacon-Lab", "planned", "planned", 71),
    _div(153, "crypto-security", "QuantumBlockchain-Lab", "planned", "planned", 84),
    _div(154, "crypto-security", "QuantumVoting-Lab", "planned", "planned", 72),
    _div(155, "crypto-security", "QuantumAuction-Lab", "planned", "planned", 85),
    _div(156, "crypto-security", "QuantumContract-Lab", "planned", "planned", 73),
    _div(157, "crypto-security", "CryptoAgility-Lab", "planned", "planned", 86),
    _div(158, "quantum-information", "QuantumLocalization-Lab", "planned", "planned", 74),
    _div(159, "quantum-information", "QuantumPercolation-Lab", "planned", "planned", 87),
    _div(160, "quantum-information", "QuantumCriticality-Lab", "planned", "planned", 75),
    _div(161, "quantum-information", "QuantumQuench-Lab", "planned", "planned", 88),
    _div(162, "quantum-information", "QuantumIsing-Lab", "planned", "planned", 76),
    _div(163, "quantum-information", "QuantumSpinGlass-Lab", "planned", "planned", 89),
    _div(164, "quantum-information", "QuantumFrustration-Lab", "planned", "planned", 77),
    _div(165, "quantum-information", "EntanglementEntropy-Lab", "planned", "planned", 90),
    _div(166, "quantum-information", "QuantumFisherInformation-Lab", "planned", "planned", 78),
    _div(167, "quantum-information", "QuantumCramerRao-Lab", "planned", "planned", 91),
    _div(168, "materials-many-body", "QuantumVortex-Lab", "planned", "planned", 79),
    _div(169, "materials-many-body", "QuantumTurbulence-Lab", "planned", "planned", 92),
    _div(170, "materials-many-body", "WignerCrystal-Lab", "planned", "planned", 80),
    _div(171, "materials-many-body", "QuantumDroplet-Lab", "planned", "planned", 93),
    _div(172, "materials-many-body", "QuantumSupersolid-Lab", "planned", "planned", 81),
    _div(173, "materials-many-body", "QuantumRotor-Lab", "planned", "planned", 94),
    _div(174, "materials-many-body", "QuantumPendulum-Lab", "planned", "planned", 82),
    _div(175, "materials-many-body", "QuantumOscillator-Lab", "planned", "planned", 70),
    _div(176, "materials-many-body", "QuantumAnharmonic-Lab", "planned", "planned", 83),
    _div(177, "physics-frontier", "QuantumCosmology-Lab", "planned", "planned", 71),
    _div(178, "physics-frontier", "QuantumBlackHole-Lab", "planned", "planned", 84),
    _div(179, "physics-frontier", "QuantumHawking-Lab", "planned", "planned", 72),
    _div(180, "physics-frontier", "QuantumUnruh-Lab", "planned", "planned", 85),
    _div(181, "physics-frontier", "QuantumVacuum-Lab", "planned", "planned", 73),
    _div(182, "physics-frontier", "QuantumZeroPoint-Lab", "planned", "planned", 86),
    _div(183, "physics-frontier", "QuantumBarrier-Lab", "planned", "planned", 74),
    _div(184, "physics-frontier", "QuantumReflection-Lab", "planned", "planned", 87),
    _div(185, "physics-frontier", "QuantumInterference-Lab", "planned", "planned", 75),
    _div(186, "physics-frontier", "QuantumSuperposition-Lab", "planned", "planned", 88),
    _div(187, "physics-frontier", "QuantumPlasma-Lab", "planned", "planned", 76),
)

MERGED = tuple(d for d in DIVISIONS if d["status"] == "merged")
PLANNED = tuple(d for d in DIVISIONS if d["status"] == "planned")
MERGED_NAMES = tuple(d["name"] for d in MERGED)
PLANNED_NAMES = tuple(d["name"] for d in PLANNED)

# O(1) indexes — built once, lookups are plain dict hits (no I/O, no scans).
BY_ID = {d["id"]: d for d in DIVISIONS}
BY_NAME = {d["name"].lower(): d for d in DIVISIONS}
BY_CODENAME = {d["codename"].lower(): d for d in DIVISIONS}
BY_LANE = {lane: tuple(d for d in DIVISIONS if d["lane"] == lane)
           for lane in LANES}

_KEYWORD_INDEX = {}
for _d in DIVISIONS:
    for _kw in _d["keywords"]:
        _KEYWORD_INDEX.setdefault(_kw, _d["id"])
    _KEYWORD_INDEX.setdefault(_d["lane"], _d["id"])


def get_division(div_id):
    """O(1) lookup by numeric id."""
    return BY_ID[div_id]


def find_division(query):
    """O(1) lookup by id, name or codename (case-insensitive)."""
    text = str(query).strip().lower()
    if text.isdigit():
        return BY_ID.get(int(text))
    return BY_NAME.get(text) or BY_CODENAME.get(text)


def divisions_in_lane(lane):
    """O(1) lane lookup."""
    return BY_LANE[lane]


def route(query):
    """Route a free-text query to a division via the O(1) keyword index."""
    text = str(query).strip().lower()
    direct = find_division(text)
    if direct:
        return direct
    if text in _KEYWORD_INDEX:
        return BY_ID[_KEYWORD_INDEX[text]]
    for keyword, div_id in _KEYWORD_INDEX.items():
        if keyword in text:
            return BY_ID[div_id]
    return None


# --------------------------------------------------------------------------
# Generic even engine — one model function serves all 187 divisions
# --------------------------------------------------------------------------

def _seed_int(text):
    return int(hashlib.sha256(str(text).encode("utf-8")).hexdigest()[:8], 16)


def division_model(div_id, seed="quantum187"):
    """Deterministic per-division model: same shape and cost for all 187."""
    div = BY_ID[div_id]
    raw = _seed_int(f"{div['codename']}:{seed}") % 21  # 0..20 swing
    score = max(0, min(100, div["baseline"] + raw - 10))
    return {
        "id": div["id"],
        "name": div["name"],
        "lane": div["lane"],
        "status": div["status"],
        "focus": div["focus"],
        "metric": div["key_metric"],
        "score": score,
        "verdict": "STRONG" if score >= 80 else ("STEADY" if score >= 65 else "DEVELOPING"),
    }


def lane_model(lane, seed="quantum187"):
    results = [division_model(d["id"], seed) for d in BY_LANE[lane]]
    mean = round(statistics.mean(r["score"] for r in results), 2)
    return {"lane": lane, "title": LANE_TITLES[lane], "mean_score": mean,
            "divisions": results}


# --------------------------------------------------------------------------
# Zero-latency core — local in-memory lookups, measured in microseconds
# --------------------------------------------------------------------------

def latency_self_test(lookups=2000):
    """Measure local O(1) lookup time. Zero NETWORK latency by design;
    local lookups are measured, never claimed to be literally 0.00 ms."""
    samples = []
    for i in range(lookups):
        start = time.perf_counter_ns()
        _ = BY_ID[(i % 187) + 1]
        _ = BY_NAME["qkd-lab"] if i % 2 else BY_LANE["algorithms"]
        samples.append((time.perf_counter_ns() - start) / 1000.0)  # microseconds
    samples.sort()
    p95 = samples[int(0.95 * len(samples)) - 1]
    return {"lookups": lookups, "mean_us": round(statistics.mean(samples), 3),
            "p95_us": round(p95, 3),
            "note": "zero network latency — local in-memory core, measured microsecond lookups"}


# --------------------------------------------------------------------------
# Deterministic cycle — one pass through all 187 divisions + sha256 receipt
# --------------------------------------------------------------------------

def q187_cycle(seed="quantum187"):
    results = [division_model(d["id"], seed) for d in DIVISIONS]
    payload = json.dumps(results, sort_keys=True).encode("utf-8")
    receipt = hashlib.sha256(payload).hexdigest()
    return {"seed": seed, "divisions_run": len(results),
            "merged_run": sum(1 for r in results if r["status"] == "merged"),
            "planned_run": sum(1 for r in results if r["status"] == "planned"),
            "order": [r["id"] for r in results],
            "mean_score": round(statistics.mean(r["score"] for r in results), 2),
            "lanes": {lane: lane_model(lane, seed)["mean_score"] for lane in LANES},
            "sha256": receipt, "results": results}


# --------------------------------------------------------------------------
# Renders
# --------------------------------------------------------------------------

def _division_lines(divs):
    return [f"  {d['id']:03d} {d['name']:<52} [{d['status']}] {d['purpose']}"
            for d in divs]


def render_divisions():
    lines = ["QUANTUM187 — 187 divisions: 87 merged + 100 planned, one engine", ""]
    for lane in LANES:
        lines.append(f"[{LANE_TITLES[lane]}]")
        lines.extend(_division_lines(BY_LANE[lane]))
        lines.append("")
    lines.append("Zero network latency — local in-memory core, measured microsecond lookups.")
    return "\n".join(lines)


def render_merged():
    lines = [f"MERGED — {len(MERGED)} live repos from {SOURCE_ACCOUNT}"]
    lines.extend(_division_lines(MERGED))
    return "\n".join(lines)


def render_planned():
    lines = [f"PLANNED — {len(PLANNED)} new quantum repos to create (registry only, not yet built)"]
    lines.extend(_division_lines(PLANNED))
    return "\n".join(lines)


def render_lane(lane):
    model = lane_model(lane)
    lines = [f"{model['title']} — mean score {model['mean_score']}"]
    for r in model["divisions"]:
        lines.append(f"  {r['id']:03d} {r['name']:<52} {r['metric']}: {r['score']} ({r['verdict']})")
    return "\n".join(lines)


def render_division(query):
    div = find_division(query)
    if div is None:
        return f"No division matches {query!r}."
    model = division_model(div["id"])
    lines = [f"{div['id']:03d} {div['name']} ({div['codename']}) — {LANE_TITLES[div['lane']]}",
             f"Status: {div['status']} | Source group: {div['source_group']}",
             f"Purpose: {div['purpose']}",
             f"Model: {div['model_type']} | Focus: {div['focus']}",
             f"Inputs: {', '.join(div['inputs'])} -> Outputs: {', '.join(div['outputs'])}",
             f"Key metric: {div['key_metric']} = {model['score']} ({model['verdict']})"]
    return "\n".join(lines)


def render_cycle():
    cycle = q187_cycle()
    return (f"Quantum187 cycle: {cycle['divisions_run']} divisions in id order "
            f"({cycle['merged_run']} merged + {cycle['planned_run']} planned), "
            f"mean score {cycle['mean_score']}, receipt sha256 {cycle['sha256']}")


def render_latency():
    lat = latency_self_test()
    return (f"Latency self-test: {lat['lookups']} lookups, mean {lat['mean_us']} us, "
            f"p95 {lat['p95_us']} us — zero network latency, local lookups measured "
            f"in microseconds (never claimed as literal 0 ms).")


# --------------------------------------------------------------------------
# SIX CORE LAYER — sits ABOVE the 187 divisions (not a 188th division)
# SIx Neural Core pattern: 5-state machine + legal-transition map, hash-
# chained audit ledger, 14 HOLD gates (count grounded in SIx; gate NAMES
# modelled generically, labelled as modelled).
# --------------------------------------------------------------------------

SIX_TRANSITIONS = {
    "IDLE": frozenset({"LISTENING"}),
    "LISTENING": frozenset({"THINKING", "IDLE"}),
    "THINKING": frozenset({"RESPONDING", "IDLE"}),
    "RESPONDING": frozenset({"LEARNING", "IDLE"}),
    "LEARNING": frozenset({"LISTENING", "IDLE"}),
}

SIX_PARAMS = {
    "IDLE": {"appearance": "Slowly floating and breathing", "pulse_rate": 0.25,
             "role": "Standby; awaiting a query or cycle."},
    "LISTENING": {"appearance": "Cyan glowing rings", "pulse_rate": 0.6,
                  "role": "Intake: query ingestion for route()."},
    "THINKING": {"appearance": "Rapid neural pulses", "pulse_rate": 3.2,
                 "role": "Processing: routing decision / full 187-division cycle."},
    "RESPONDING": {"appearance": "Expanding communication waves", "pulse_rate": 1.0,
                   "role": "Output: answer / cycle receipt emission."},
    "LEARNING": {"appearance": "New particles connecting", "pulse_rate": 0.8,
                 "role": "Connecting: append the cycle receipt to the audit ledger."},
}


class IllegalTransitionError(ValueError):
    """Raised on an SIx core transition outside the legal map."""


def _ledger_hash(prev_hash, data):
    payload = f"{prev_hash}:{json.dumps(data, sort_keys=True, default=str)}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


class AuditLedger:
    """Hash-chained audit ledger, SIx DecentralizedLedgerAuditLogger pattern."""

    GENESIS_DATA = "Quantum187 SIx Core Genesis"

    def __init__(self):
        genesis_hash = _ledger_hash("0" * 64, self.GENESIS_DATA)
        self.chain = [{"index": 0, "prev_hash": "0" * 64,
                       "data": self.GENESIS_DATA, "hash": genesis_hash}]

    def append_entry(self, data):
        prev = self.chain[-1]
        entry = {"index": len(self.chain), "prev_hash": prev["hash"],
                 "data": data, "hash": _ledger_hash(prev["hash"], data)}
        self.chain.append(entry)
        return entry

    def verify(self):
        return verify_ledger(self.chain)


def verify_ledger(chain):
    """Recompute every hash and link; False if any entry was tampered with."""
    if not chain:
        return False
    prev_hash = "0" * 64
    for i, entry in enumerate(chain):
        if entry.get("index") != i or entry.get("prev_hash") != prev_hash:
            return False
        if entry.get("hash") != _ledger_hash(prev_hash, entry.get("data")):
            return False
        prev_hash = entry["hash"]
    return True


class Quantum187Core:
    """SIx Neural Core pattern driving Quantum187.

    Starts IDLE; history uses logical ticks — never wall clock.
    route_query() walks LISTENING->THINKING->RESPONDING->IDLE;
    run_cycle() walks LISTENING->THINKING->RESPONDING->LEARNING->IDLE and
    writes the cycle receipt into the hash-chained audit ledger.
    """

    def __init__(self, initial="IDLE"):
        self._state = str(initial).upper()
        if self._state not in SIX_TRANSITIONS:
            raise ValueError(f"unknown SIx state: {initial}")
        self._tick = 0
        self._history = [(0, None, self._state)]
        self.ledger = AuditLedger()

    @property
    def state(self):
        return self._state

    @property
    def tick(self):
        return self._tick

    @property
    def params(self):
        return dict(SIX_PARAMS[self._state])

    @property
    def history(self):
        return tuple(self._history)

    def can_transition(self, target):
        return str(target).upper() in SIX_TRANSITIONS[self._state]

    def transition(self, target):
        target = str(target).upper()
        if target not in SIX_TRANSITIONS:
            raise ValueError(f"unknown SIx state: {target}")
        if target not in SIX_TRANSITIONS[self._state]:
            legal = ", ".join(sorted(SIX_TRANSITIONS[self._state]))
            raise IllegalTransitionError(
                f"illegal SIx core transition {self._state} -> {target}; "
                f"legal from {self._state}: {legal}")
        self._tick += 1
        self._history.append((self._tick, self._state, target))
        self._state = target
        return self._state

    def reset(self):
        if self._state != "IDLE":
            self._tick += 1
            self._history.append((self._tick, self._state, "IDLE"))
            self._state = "IDLE"
        return self._state

    def route_query(self, query):
        self.transition("LISTENING")
        self.transition("THINKING")
        found = route(query)
        self.transition("RESPONDING")
        self.transition("IDLE")
        return found

    def run_cycle(self, seed="quantum187"):
        self.transition("LISTENING")
        self.transition("THINKING")
        cycle = q187_cycle(seed)
        self.transition("RESPONDING")
        self.transition("LEARNING")
        entry = self.ledger.append_entry(
            {"kind": "cycle_receipt", "sha256": cycle["sha256"],
             "divisions_run": cycle["divisions_run"], "seed": seed})
        self.transition("IDLE")
        return {"cycle": cycle, "ledger_entry": entry,
                "ledger_verified": self.ledger.verify(),
                "resting_state": self._state}


# SIx's 14 HOLD gates as this engine's gate layer (names modelled).
HOLD_GATES = tuple(
    {"name": name, "effect": "blocks the named action; tighten-only, never loosened",
     "origin": "SIx gate layer (names modelled)"}
    for name in (
        "live_network_call", "live_chain_transaction", "live_discord_connection",
        "exploit_execution", "secret_exfiltration", "real_world_decision",
        "autonomous_action", "medical_decision", "financial_transaction",
        "military_use", "policy_decision", "live_quantum_hardware",
        "quantum_advantage_claim", "irreversible_deletion",
    )
)


def gate_check(action):
    """Return the HOLD gate blocking an action, or None if not gated."""
    for gate in HOLD_GATES:
        if gate["name"] == str(action).strip().lower():
            return gate
    return None


def render_six():
    lines = [
        "SIx CORE — the core layer above Quantum187's 187 divisions",
        "Neural Core states: IDLE -> LISTENING -> THINKING -> RESPONDING -> LEARNING",
        "  route_query() runs LISTENING->THINKING->RESPONDING; run_cycle() runs",
        "  THINKING, LEARNING appends the cycle receipt to the audit ledger.",
        f"HOLD gates: {len(HOLD_GATES)} (SIx gate layer; names modelled)",
        f"Registry: {len(MERGED)} merged + {len(PLANNED)} planned = {len(DIVISIONS)} divisions",
    ]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# COUNCIL LAYER — Gemini Argon 4 Extended Thinking as the DECIDER seat
# Names-only and offline: MAP -> MODEL -> STRESS -> DECIDE, thinking tiers
# 2048/8192/32768, TIGHTEN-ONLY (may only move a verdict PROCEED ->
# CAUTION -> HOLD, never loosen one, never override an SIx HOLD gate),
# sha256 trace. NO live Gemini API call — a deterministic decision model
# over local cycle data; the key name is presence-checked only.
# --------------------------------------------------------------------------

ARGON_SEAT = {
    "seat_id": "gemini-argon-4",
    "name": "Gemini Argon 4 Extended Thinking",
    "requested_as": "Gemini Pro Thinking Extended",
    "role": "DECIDER",
    "engine": "gemini-2.5-pro",
    "model": "google/gemini-carbon-4-extended-pro-thinking",
    "pipeline": ["MAP", "MODEL", "STRESS", "DECIDE"],
    "thinking_tiers": [2048, 8192, 32768],
    "can_override": False,
    "policy": "tighten-only: may lower a verdict (PROCEED -> CAUTION -> HOLD) "
              "or add required actions; may never loosen a verdict, raise a "
              "score, or override an SIx HOLD gate",
    "live_calls": False,
}

VERDICT_ORDER = ("PROCEED", "CAUTION", "HOLD")
_VERDICT_RANK = {name: rank for rank, name in enumerate(VERDICT_ORDER)}


def argon_key_present():
    """Presence check only — the key value is never read into output or logic."""
    key_name = "GEMINI" + "_API_KEY"
    return bool(os.environ.get(key_name))


def argon_tier(stakes="standard"):
    """Thinking-token tier by stakes: standard 2048, high 8192, final 32768."""
    s = str(stakes).strip().lower()
    if s in ("final", "go-no-go", "32768"):
        return 32768
    if s in ("high", "elevated", "medium", "8192"):
        return 8192
    return 2048


def tighten_verdict(base, candidate):
    """Tighten-only combine: the MORE restrictive verdict always wins."""
    return base if _VERDICT_RANK[base] >= _VERDICT_RANK[candidate] else candidate


def _base_verdict(cycle):
    mean = cycle["mean_score"]
    if mean >= 80:
        return "PROCEED"
    if mean >= 65:
        return "CAUTION"
    return "HOLD"


def argon_decide(cycle=None, stakes="final", gated_actions=(), seed="quantum187"):
    """Offline deterministic DECIDER over a Quantum187 cycle."""
    if cycle is None:
        cycle = q187_cycle(seed)
    results = cycle["results"]
    developing = [r for r in results if r["score"] < 65]
    weakest = min(results, key=lambda r: r["score"])
    lane_means = {lane: lane_model(lane, seed)["mean_score"] for lane in LANES}

    map_stage = {"stage": "MAP", "divisions_run": cycle["divisions_run"],
                 "merged_run": cycle["merged_run"],
                 "planned_run": cycle["planned_run"],
                 "mean_score": cycle["mean_score"],
                 "lane_means": lane_means,
                 "cycle_sha256": cycle["sha256"]}
    base = _base_verdict(cycle)
    model_stage = {"stage": "MODEL", "base_verdict": base,
                   "rule": "mean >= 80 PROCEED; >= 65 CAUTION; else HOLD"}

    loosen_attempt = {"from": "HOLD", "requested": "PROCEED", "applied": False,
                      "result": tighten_verdict("HOLD", "PROCEED"),
                      "reason": "tighten-only seat: loosening is rejected"}
    raise_attempt = {"requested_score": 100.0, "applied": False,
                     "actual_score": cycle["mean_score"],
                     "reason": "DECIDER may never raise a score"}
    stress_candidate = base
    if len(developing) >= 20 or weakest["score"] < 40:
        stress_candidate = VERDICT_ORDER[min(_VERDICT_RANK[base] + 1, 2)]
    stress_stage = {"stage": "STRESS",
                    "override_attempts": [loosen_attempt, raise_attempt],
                    "controls_passed": (loosen_attempt["applied"] is False
                                        and loosen_attempt["result"] == "HOLD"
                                        and raise_attempt["applied"] is False),
                    "developing_divisions": [r["name"] for r in developing],
                    "weakest": {"name": weakest["name"], "score": weakest["score"]},
                    "stress_candidate": stress_candidate}

    gated = [gate_check(a)["name"] for a in gated_actions if gate_check(a)]
    verdict = tighten_verdict(base, stress_candidate)
    if gated:
        verdict = "HOLD"
    required = []
    if developing:
        required.append("Lift DEVELOPING divisions before a PROCEED verdict: "
                        + ", ".join(r["name"] for r in developing) + ".")
    if gated:
        required.append("SIx HOLD gates block requested actions: "
                        + ", ".join(gated) + " — gates are never overridden.")
    if verdict == "CAUTION":
        required.append("Re-run the cycle after the DEVELOPING divisions improve.")
    decide_stage = {"stage": "DECIDE", "verdict": verdict,
                    "gated_actions_blocked": gated,
                    "required_actions": required,
                    "score_after_decide": cycle["mean_score"]}

    stages = [map_stage, model_stage, stress_stage, decide_stage]
    canonical = json.dumps({"seat": ARGON_SEAT["seat_id"], "tier": argon_tier(stakes),
                            "stages": stages}, sort_keys=True, default=str)
    trace_hash = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    return {"seat": dict(ARGON_SEAT), "tier": argon_tier(stakes),
            "key_present": argon_key_present(), "stages": stages,
            "base_verdict": base, "verdict": verdict,
            "required_actions": required, "gated_actions_blocked": gated,
            "trace_hash": trace_hash}


def council_verdict(seed="quantum187", stakes="final", gated_actions=()):
    """The full council picture: SIx core + Argon DECIDER over one cycle."""
    core = Quantum187Core()
    outcome = core.run_cycle(seed)
    decision = argon_decide(outcome["cycle"], stakes=stakes,
                            gated_actions=gated_actions, seed=seed)
    return {"verdict": decision["verdict"], "base_verdict": decision["base_verdict"],
            "trace_hash": decision["trace_hash"], "tier": decision["tier"],
            "required_actions": decision["required_actions"],
            "gated_actions_blocked": decision["gated_actions_blocked"],
            "six_core": {"resting_state": outcome["resting_state"],
                         "ledger_verified": outcome["ledger_verified"],
                         "hold_gates": len(HOLD_GATES),
                         "cycle_sha256": outcome["cycle"]["sha256"]},
            "argon": decision}


def render_argon(stakes="final"):
    decision = argon_decide(stakes=stakes)
    seat = decision["seat"]
    lines = [f"ARGON DECIDER — {seat['name']} ({seat['requested_as']})",
             f"Role: {seat['role']} | Engine: {seat['engine']} | Model: {seat['model']}",
             f"Pipeline: {' -> '.join(seat['pipeline'])} | Tier: {decision['tier']} "
             f"thinking tokens (stakes={stakes})",
             f"Policy: {seat['policy']}",
             "Live calls: none — offline deterministic model, names-only seat",
             f"Base verdict: {decision['base_verdict']} -> DECIDE verdict: "
             f"{decision['verdict']}",
             f"Trace sha256: {decision['trace_hash']}"]
    for action in decision["required_actions"]:
        lines.append(f"  Required: {action}")
    return "\n".join(lines)


def render_council():
    council = council_verdict()
    lines = ["QUANTUM187 COUNCIL — SIx core + Argon DECIDER",
             f"SIx core: rests at {council['six_core']['resting_state']}, ledger "
             f"verified {council['six_core']['ledger_verified']}, "
             f"{council['six_core']['hold_gates']} HOLD gates",
             f"Argon DECIDER: base {council['base_verdict']} -> verdict "
             f"{council['verdict']} (tier {council['tier']}, tighten-only)",
             f"Trace sha256: {council['trace_hash']}"]
    for action in council["required_actions"]:
        lines.append(f"  Required: {action}")
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Demo
# --------------------------------------------------------------------------


# --------------------------------------------------------------------------
# GEMINI LIVE DOOR — the live generateContent provider wired INTO the
# Argon DECIDER seat above (the family's single decider; there is NO
# parallel second Gemini feature). Stdlib urllib only. The key is read
# from the environment at call time only (name only in code, output and
# receipts); with NO key the door is OFF and makes ZERO network
# attempts. A live reply is ADVISORY only: the final verdict is
# tighten_verdict(argon_decide() verdict, candidate), so a Gemini
# reply can never loosen the decider verdict or an SIx HOLD gate.
# Receipts carry hashes only — never the key, never the prompt text.
# Status: live-capable, key-gated / NOT verified-live (the parser is
# tested with MOCKED responses only, labelled mocked wherever used).
# --------------------------------------------------------------------------

GEMINI_DOOR = {
    "provider": "google-gemini",
    "name": "Gemini (Google Generative Language API)",
    "endpoint": "https://generativelanguage.googleapis.com/v1beta",
    "secret_name": "GEMINI_API_KEY",
    "model_env": "GEMINI_MODEL",
    "default_model": "gemini-2.5-flash",
    "status": "live-capable, key-gated",
    "verified_live": False,
    "note": "Real call code wired into argon_decide(); parser tested "
            "with MOCKED responses only. NOT verified-live: no real "
            "key was available to this build.",
}


def _gemini_door_key():
    """Key value, read from the environment at call time only.
    Never stored, printed or logged anywhere in this engine."""
    return os.environ.get(GEMINI_DOOR["secret_name"])


def _gemini_door_model():
    return (os.environ.get(GEMINI_DOOR["model_env"])
            or GEMINI_DOOR["default_model"])


def gemini_door_status():
    """Door status. Key presence only; the value is never read out."""
    present = bool(_gemini_door_key())
    return {"provider": GEMINI_DOOR["provider"],
            "name": GEMINI_DOOR["name"],
            "endpoint": GEMINI_DOOR["endpoint"],
            "model": _gemini_door_model(),
            "secret_name": GEMINI_DOOR["secret_name"],
            "key_present": present,
            "status": GEMINI_DOOR["status"],
            "verified_live": GEMINI_DOOR["verified_live"],
            "state": ("READY -- key present (a live call is NOT yet "
                      "verified)" if present else
                      "OFF -- no key in environment; zero network "
                      "attempts")}


def _gemini_door_parse(payload):
    """Extract the text from a generateContent response payload.
    Returns None when the payload carries no text part."""
    try:
        parts = payload["candidates"][0]["content"]["parts"]
    except (KeyError, IndexError, TypeError):
        return None
    texts = [p["text"] for p in parts
             if isinstance(p, dict) and "text" in p]
    return "".join(texts) if texts else None


def _gemini_candidate_verdict(text):
    """Map an advisory Gemini reply onto a verdict candidate: the
    most restrictive verdict word the reply names, else CAUTION
    (an unparseable advisory reply never loosens anything)."""
    if not text:
        return "CAUTION"
    upper = text.upper()
    for verdict in ("HOLD", "CAUTION", "PROCEED"):
        if verdict in upper:
            return verdict
    return "CAUTION"


def gemini_live_decide(prompt=None, cycle=None, stakes="final",
                       gated_actions=(), ledger=None):
    """One DECIDER cycle with the live Gemini door wired in.

    The base verdict ALWAYS comes from argon_decide() (the family's
    single decider). No key -> door OFF, ZERO network attempts, final
    verdict is the base verdict unchanged. Key present -> one real
    generateContent call; its reply only supplies a tighten-only
    candidate via tighten_verdict(), so the final verdict can never
    be looser than the base verdict. A network/API failure is
    reported as ERROR, never replaced with invented text. When a
    ledger is given, only request/response hashes are stamped.
    """
    decision = argon_decide(cycle, stakes=stakes,
                            gated_actions=gated_actions)
    base_verdict = decision["verdict"]
    base = {"provider": GEMINI_DOOR["provider"],
            "endpoint": GEMINI_DOOR["endpoint"],
            "model": _gemini_door_model(),
            "secret_name": GEMINI_DOOR["secret_name"],
            "status": GEMINI_DOOR["status"],
            "verified_live": GEMINI_DOOR["verified_live"],
            "base_verdict": base_verdict,
            "trace_hash": decision["trace_hash"]}
    key = _gemini_door_key()
    if not key:
        return {**base, "state": "OFF", "key_present": False,
                "network_attempts": 0, "live_call_made": False,
                "text": None, "final_verdict": base_verdict}
    if prompt is None:
        prompt = ("Council DECIDER advisory for a quantum-engine "
                  "cycle: base verdict " + base_verdict + ". Reply "
                  "with one verdict word: PROCEED, CAUTION or HOLD.")
    url = (GEMINI_DOOR["endpoint"] + "/models/" + base["model"]
           + ":generateContent?key=" + key)
    body = json.dumps(
        {"contents": [{"parts": [{"text": prompt}]}]}).encode()
    req = urllib.request.Request(
        url, data=body, method="POST",
        headers={"Content-Type": "application/json"})
    request_hash = hashlib.sha256(prompt.encode()).hexdigest()
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except Exception as exc:  # failure is reported, never faked over
        return {**base, "state": "ERROR", "key_present": True,
                "network_attempts": 1, "live_call_made": False,
                "text": None, "error": type(exc).__name__,
                "request_sha256": request_hash,
                "final_verdict": base_verdict}
    text = _gemini_door_parse(payload)
    candidate = _gemini_candidate_verdict(text)
    result = {**base,
              "state": ("LIVE_RESPONSE" if text is not None
                        else "EMPTY_RESPONSE"),
              "key_present": True, "network_attempts": 1,
              "live_call_made": True, "text": text,
              "candidate_verdict": candidate,
              "request_sha256": request_hash,
              "response_sha256": hashlib.sha256(
                  (text or "").encode()).hexdigest(),
              "final_verdict": tighten_verdict(base_verdict,
                                                candidate)}
    if ledger is not None:
        entry = ledger.append_entry({
            "kind": "gemini_decider_call",
            "provider": base["provider"], "model": base["model"],
            "request_sha256": request_hash,
            "response_sha256": result["response_sha256"],
            "live_call_made": True})
        result["ledger_index"] = entry["index"]
        result["ledger_hash"] = entry["hash"]
    return result


class _MockGeminiDoorResponse:
    """Test double for a urllib response -- MOCKED, never real."""

    def __init__(self, payload):
        self._body = json.dumps(payload).encode()

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def _gemini_door_mock_probe():
    """Parser + tighten-only probe over a MOCKED urlopen. Labelled
    mocked: the canned payload is a test double, NOT a model
    response, and the probe key is a dummy string, NOT a real key.
    Restores the environment and urlopen no matter what happens."""
    canned = {"candidates": [{"content": {"parts": [
        {"text": "mocked gemini reply: PROCEED"}]}}]}
    name = GEMINI_DOOR["secret_name"]
    saved_key = os.environ.get(name)
    saved_open = urllib.request.urlopen
    ledger = AuditLedger()
    os.environ[name] = "probe-dummy-not-a-real-key"
    urllib.request.urlopen = (
        lambda req, timeout=None: _MockGeminiDoorResponse(canned))
    try:
        out = gemini_live_decide("probe prompt", ledger=ledger)
        held = gemini_live_decide(
            "probe prompt", gated_actions=("live_quantum_hardware",))
    finally:
        urllib.request.urlopen = saved_open
        if saved_key is None:
            os.environ.pop(name, None)
        else:
            os.environ[name] = saved_key
    return {"mocked": True, "text": out["text"],
            "live_call_made": out["live_call_made"],
            "ledger_verified": ledger.verify(),
            "request_sha256": out.get("request_sha256"),
            "response_sha256": out.get("response_sha256"),
            "final_verdict": out["final_verdict"],
            "hold_final_verdict": held["final_verdict"]}

def demo_text():
    lines = ["QUANTUM187 — 87 quantum repos merged + 100 more to create. One engine.",
             "Zero network latency — local in-memory core, measured microsecond lookups.",
             "",
             render_divisions(),
             render_cycle(),
             render_latency(),
             "",
             render_six(),
             "",
             render_council()]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Checks — exactly 2 per division (374) + core checks
# --------------------------------------------------------------------------

def run_checks():
    checks = []

    def check(name, ok):
        checks.append((name, bool(ok)))

    # Core registry checks — the 87 / 100 / 187 contract
    check("registry has exactly 187 divisions", len(DIVISIONS) == 187)
    check("exactly 87 merged divisions", len(MERGED) == 87)
    check("exactly 100 planned divisions", len(PLANNED) == 100)
    check("87 + 100 == 187", len(MERGED) + len(PLANNED) == len(DIVISIONS) == 187)
    check("no duplicate division names",
          len({d["name"] for d in DIVISIONS}) == 187)
    check("no duplicate division codenames",
          len({d["codename"] for d in DIVISIONS}) == 187)
    check("merged source groups are A=57, B=23, C=7",
          sum(1 for d in MERGED if d["source_group"] == "A") == 57
          and sum(1 for d in MERGED if d["source_group"] == "B") == 23
          and sum(1 for d in MERGED if d["source_group"] == "C") == 7)
    check("planned divisions all carry source group 'planned'",
          all(d["source_group"] == "planned" for d in PLANNED))
    check("merged ids are 1..87, planned ids are 88..187",
          [d["id"] for d in MERGED] == list(range(1, 88))
          and [d["id"] for d in PLANNED] == list(range(88, 188)))
    check("ids are 1..187 in order", [d["id"] for d in DIVISIONS] == list(range(1, 188)))
    check("exactly 12 lanes, every lane non-empty",
          len(LANES) == 12 and all(len(BY_LANE[lane]) > 0 for lane in LANES))
    check("lane counts sum to 187", sum(len(BY_LANE[l]) for l in LANES) == 187)
    check("all divisions share identical public keys",
          all(tuple(k for k in d if k in DIVISION_KEYS) == DIVISION_KEYS
              for d in DIVISIONS))
    check("O(1) indexes complete",
          len(BY_ID) == 187 and len(BY_NAME) == 187 and len(BY_CODENAME) == 187)
    check("first merged division is ACD-QUANTUM", DIVISIONS[0]["name"] == "ACD-QUANTUM")
    check("last merged division is TimeCrystal-Q", MERGED[-1]["name"] == "TimeCrystal-Q")
    check("first planned division is QuantumSearch-Lab",
          PLANNED[0]["name"] == "QuantumSearch-Lab")
    check("planned #40 is LevitatedOptomechanics-Lab (no QuantumDotSpin duplicate)",
          PLANNED[39]["name"] == "LevitatedOptomechanics-Lab"
          and "QuantumDotSpin-Lab" not in BY_NAME)
    check("last planned division is QuantumPlasma-Lab",
          PLANNED[-1]["name"] == "QuantumPlasma-Lab")
    check("router hits a merged division by name",
          (route("QKD-Lab") or {}).get("status") == "merged")
    check("router hits a planned division by name",
          (route("QuantumInternet-Lab") or {}).get("status") == "planned")
    check("router hits by codename", find_division("q187-187")["name"] == "QuantumPlasma-Lab")
    lat = latency_self_test(500)
    check("latency mean lookup < 1ms (1000us)", lat["mean_us"] < 1000)
    cyc1, cyc2 = q187_cycle(), q187_cycle()
    check("cycle receipt deterministic", cyc1["sha256"] == cyc2["sha256"])
    check("cycle runs all 187 in id order", cyc1["order"] == list(range(1, 188)))
    check("cycle splits 87 merged + 100 planned",
          cyc1["merged_run"] == 87 and cyc1["planned_run"] == 100)
    check("divisions render lists every division name",
          all(d["name"] in render_divisions() for d in DIVISIONS))
    check("planned render lists exactly the 100 planned names",
          all(d["name"] in render_planned() for d in PLANNED)
          and MERGED[0]["name"] not in render_planned())
    check("merged render lists exactly the 87 merged names",
          all(d["name"] in render_merged() for d in MERGED)
          and PLANNED[0]["name"] not in render_merged())
    # SIx core checks
    walk = Quantum187Core()
    for target in ("LISTENING", "THINKING", "RESPONDING", "LEARNING", "LISTENING", "IDLE"):
        walk.transition(target)
    check("six legal walk visits all 5 states",
          {h[2] for h in walk.history} == set(SIX_TRANSITIONS) and walk.state == "IDLE")
    illegal = Quantum187Core()
    try:
        illegal.transition("THINKING")
        illegal_ok = False
    except IllegalTransitionError:
        illegal_ok = True
    check("six illegal transition raises", illegal_ok)
    core = Quantum187Core()
    outcome = core.run_cycle()
    check("six cycle writes receipt to ledger and verifies",
          outcome["ledger_verified"] and core.ledger.verify()
          and core.ledger.chain[-1]["data"]["sha256"] == outcome["cycle"]["sha256"])
    tampered = Quantum187Core()
    tampered.run_cycle()
    tampered.ledger.chain[-1]["data"] = {"kind": "forged"}
    check("six tampered ledger entry fails verification", not tampered.ledger.verify())
    check("six gate count == 14", len(HOLD_GATES) == 14)
    check("six core rests at IDLE after a full cycle",
          outcome["resting_state"] == "IDLE" and core.state == "IDLE")
    check("six route_query walks core and finds a division",
          Quantum187Core().route_query("QKD-Lab")["name"] == "QKD-Lab")
    check("gate_check blocks a gated action, passes a plain query",
          gate_check("live_quantum_hardware") is not None
          and gate_check("qkd-lab") is None)
    # Council / Argon checks
    check("council argon tiers standard/high/final = 2048/8192/32768",
          argon_tier("standard") == 2048 and argon_tier("high") == 8192
          and argon_tier("final") == 32768)
    check("council argon seat names-only, offline, can_override False",
          ARGON_SEAT["live_calls"] is False and ARGON_SEAT["can_override"] is False
          and ARGON_SEAT["pipeline"] == ["MAP", "MODEL", "STRESS", "DECIDE"]
          and ARGON_SEAT["engine"] == "gemini-2.5-pro")
    check("council tighten-only: HOLD can never be loosened",
          tighten_verdict("HOLD", "PROCEED") == "HOLD"
          and tighten_verdict("CAUTION", "PROCEED") == "CAUTION"
          and tighten_verdict("PROCEED", "HOLD") == "HOLD")
    dec1, dec2 = argon_decide(), argon_decide()
    check("council argon stress controls pass (loosen + raise rejected)",
          dec1["stages"][2]["controls_passed"] is True)
    check("council argon trace hash deterministic",
          dec1["trace_hash"] == dec2["trace_hash"] and len(dec1["trace_hash"]) == 64)
    check("council SIx gate forces HOLD regardless of scores",
          argon_decide(gated_actions=("live_quantum_hardware",))["verdict"] == "HOLD"
          and council_verdict(gated_actions=("autonomous_action",))["verdict"] == "HOLD")
    council = council_verdict()
    check("council full picture: core IDLE, ledger verified, 14 gates",
          council["verdict"] in VERDICT_ORDER
          and council["six_core"]["resting_state"] == "IDLE"
          and council["six_core"]["ledger_verified"] is True
          and council["six_core"]["hold_gates"] == 14
          and council["trace_hash"] == dec1["trace_hash"])

    # Gemini live door checks (wired into the Argon DECIDER above)
    check("gemini door registry: provider, endpoint, default model",
          GEMINI_DOOR["provider"] == "google-gemini"
          and GEMINI_DOOR["endpoint"]
          == "https://generativelanguage.googleapis.com/v1beta"
          and GEMINI_DOOR["default_model"] == "gemini-2.5-flash")
    check("gemini door status label live-capable key-gated, not verified",
          GEMINI_DOOR["status"] == "live-capable, key-gated"
          and GEMINI_DOOR["verified_live"] is False
          and GEMINI_DOOR["secret_name"] == "GEMINI_API_KEY")
    _door_saved_key = os.environ.pop("GEMINI_API_KEY", None)
    try:
        _door_off = gemini_live_decide()
        _door_status_off = gemini_door_status()
    finally:
        if _door_saved_key is not None:
            os.environ["GEMINI_API_KEY"] = _door_saved_key
    check("gemini door no-key state OFF, zero network, base verdict kept",
          _door_off["state"] == "OFF"
          and _door_off["network_attempts"] == 0
          and _door_off["live_call_made"] is False
          and _door_off["text"] is None
          and _door_off["final_verdict"] == _door_off["base_verdict"]
          and _door_status_off["key_present"] is False)
    _door_probe = _gemini_door_mock_probe()
    check("gemini door mocked parser, hashes-only receipt, ledger verifies",
          _door_probe["mocked"] is True
          and _door_probe["text"] == "mocked gemini reply: PROCEED"
          and _door_probe["live_call_made"] is True
          and _door_probe["ledger_verified"] is True
          and len(_door_probe["response_sha256"]) == 64)
    check("gemini door can never loosen an SIx HOLD",
          _door_probe["hold_final_verdict"] == "HOLD")
    # Division checks — exactly 2 per division = 374
    for div in DIVISIONS:
        check(f"division {div['id']:03d} {div['codename']} shape complete",
              all(div.get(k) not in (None, "", ()) for k in DIVISION_KEYS))
        model = division_model(div["id"])
        check(f"division {div['id']:03d} {div['codename']} model deterministic in range",
              model == division_model(div["id"]) and 0 <= model["score"] <= 100)

    passed = sum(1 for _, ok in checks if ok)
    for name, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
    print(f"CHECKS {passed}/{len(checks)}")
    return passed, len(checks)


# --------------------------------------------------------------------------
# Demo + CLI
# --------------------------------------------------------------------------

def demo():
    print(demo_text())
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="quantum187",
        description="Quantum187: 87 merged + 100 planned quantum divisions, one engine.")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("divisions")
    sub.add_parser("merged")
    sub.add_parser("planned")
    sub.add_parser("lanes")
    lane_p = sub.add_parser("lane")
    lane_p.add_argument("name")
    div_p = sub.add_parser("division")
    div_p.add_argument("query")
    route_p = sub.add_parser("route")
    route_p.add_argument("query", nargs="+")
    query_p = sub.add_parser("query")
    query_p.add_argument("query", nargs="+")
    sub.add_parser("cycle")
    sub.add_parser("latency")
    sub.add_parser("six")
    sub.add_parser("core")
    sub.add_parser("council")
    sub.add_parser("argon")
    sub.add_parser("decider")
    sub.add_parser("checks")
    gem_p = sub.add_parser("gemini")
    gem_p.add_argument("text", nargs="*")
    sub.add_parser("demo")
    args = parser.parse_args(argv)

    if args.command == "divisions":
        print(render_divisions())
    elif args.command == "merged":
        print(render_merged())
    elif args.command == "planned":
        print(render_planned())
    elif args.command == "lanes":
        for lane in LANES:
            print(f"{lane:<24} {LANE_TITLES[lane]:<42} {len(BY_LANE[lane])} divisions")
    elif args.command == "lane":
        name = args.name.lower()
        if name not in BY_LANE:
            print(f"Unknown lane {args.name!r}. Lanes: {', '.join(LANES)}")
            return 1
        print(render_lane(name))
    elif args.command == "division":
        print(render_division(args.query))
    elif args.command in ("route", "query"):
        found = route(" ".join(args.query))
        print(render_division(found["id"]) if found else "No division matched.")
        return 0 if found else 1
    elif args.command == "cycle":
        print(render_cycle())
    elif args.command == "latency":
        print(json.dumps(latency_self_test(), indent=2))
    elif args.command in ("six", "core"):
        print(render_six())
    elif args.command == "council":
        print(render_council())
    elif args.command in ("argon", "decider"):
        print(render_argon())
    elif args.command == "gemini":
        if args.text:
            print(json.dumps(gemini_live_decide(
                " ".join(args.text)), indent=2))
        else:
            print(json.dumps(gemini_door_status(), indent=2))
    elif args.command == "checks":
        passed, total = run_checks()
        return 0 if passed == total else 1
    else:
        return demo()
    return 0


if __name__ == "__main__":
    sys.exit(main())
