# Gravity R&D survey — 2026-12-27

## Purpose and status
Research-only inventory before developing additional Gravity software. We survey both physical gravitation and transferable mathematical pattern-discovery tools. This is a first-pass, non-exhaustive catalogue of 40+ resources; project descriptions were checked against published documentation, papers, institutional portals or repositories. No packages installed, source code imported, data downloaded or independent experiments performed in this survey. Access, license, version, citation obligations and reproduction feasibility must be checked for each specific artifact before use.

## Priority finding: recovering an existing gravity law
Lemos, Jeffrey, Cranmer, Ho & Battaglia (2023), *Rediscovering orbital mechanics with machine learning*, Machine Learning: Science and Technology 4 045002, DOI 10.1088/2632-2153/acfa63.
- [Published version at UCL](https://discovery.ucl.ac.uk/id/eprint/10186327/); [preprint](https://arxiv.org/abs/2202.02306); [authors' listed data repository](https://github.com/Pablo-Lemos/orbits) (availability not confirmed in this review).
- Their model represents 31 solar-system bodies as a graph and extracts candidate force expressions via symbolic regression from a trained network. Horizons positions/velocities span 1980–2013 in 30-minute increments, 30 years training and 3 years validation. Accelerations derived from velocities.
- Authors report recovery of Newtonian gravitational form and a mean mass error of approximately 9.1% across bodies and retained initializations. Their multiple-seed spread is not a Bayesian uncertainty estimate. Some training runs became stuck in local minima.
- Important assumptions: Newton's second and third laws, translational and rotational equivariance, coordinate choices facilitating learning. Mass/force degeneracies require normalization or external information; recovering individual absolute masses and G separately from orbital trajectories is not generally identifiable.
- Critical independent caveat: JPL ephemerides are numerical orbit solutions fit to observations using dynamical models, not raw observations. Recovery tests whether an algorithm can recover an embedded law; it does not independently demonstrate that law from raw observations. See JPL [DE440/441](https://ssd.jpl.nasa.gov/doc/de440_de441.html). This source is an illustration of how ephemerides are constructed, not a claim that this paper specifically used DE440.
- Proposed replication: first use synthetic Newtonian trajectories, then a documented Horizons subset; keep independent bodies/trajectories and alternate force laws as held-out tests. Treat recovery of known laws as calibration, not novel physical discovery.

## Project directory
Priority A = realistic initial small experiment; B = useful follow-up or independent check; C = specialist/high compute. These are Gravity's provisional judgements, not project quality ratings.

| Resource | Role | Priority | First use / caveat |
|---|---|---|---|
| [REBOUND](https://github.com/hannorein/rebound) | Newtonian N-body integrator | A | Generate orbit benchmarks; GPL-licensed, verify reuse implications |
| [EinsteinPy](https://docs.einsteinpy.com/en/latest/) | Symbolic and numerical GR | A | Schwarzschild curvature and geodesics; MIT |
| [SageManifolds](https://sagemanifolds.obspm.fr/) | Independent tensor calculations | A | Compare coordinate-invariant scalar results |
| [PySR](https://github.com/astroautomata/PySR) | Symbolic regression | A | Compare exact equation families and complexity |
| [PySINDy](https://pysindy.readthedocs.io/en/latest/) | Sparse identification of dynamics | A | Recover ODEs; library choice and noisy derivatives matter |
| [AI Feynman](https://github.com/SJ001/AI-Feynman) | Physics-structured symbolic search | A | Use as alternative method, not independent data |
| [SRBench](https://cavalab.org/srbench/) | Open comparative benchmark | A | Compare discovery baselines; include failed recoveries |
| [Mathlib](https://mathlib.org/) | Formal theorem checking | B | Verify selected identities, not empirical laws |
| [Einstein Toolkit](https://www.einsteintoolkit.org/) | Numerical relativity | C | Study validation tests and convergence before large runs |
| [GRChombo](https://github.com/GRTLCollaboration/GRChombo) | Adaptive mesh GR simulations | C | Compare finite resolution and boundary effects |
| [SpECTRE](https://github.com/sxs-collaboration/spectre) | Relativistic multiphysics | C | Study numerical algorithms and reference designs |
| [NRPy](https://github.com/nrpy/nrpy) | Symbolic-to-numerical code generation | B | Examine verified mapping from equations to implementation |
| [Black Hole Perturbation Toolkit](https://bhptoolkit.org/) | Perturbation calculations | B | Black-hole ringdown and waves within regime of validity |
| [TInvar](https://github.com/BlackHolePerturbationToolkit/TInvar) | Curvature polynomial canonicalization | C | Requires xAct/Mathematica; not a no-cost default |
| [GYOTO](https://github.com/gyoto/Gyoto) | Relativistic orbit and ray tracing | B | Compare geodesic integration; GPL-3 |
| [lenstronomy](https://github.com/lenstronomy/lenstronomy) | Strong lens modeling | B | Test geometry and mass-model degeneracy |
| [GWpy](https://github.com/gwpy/gwpy) | Detector time/frequency analysis | A | Plot strain, PSD, spectrogram; distinguish signal and noise |
| [PyCBC tutorials](https://github.com/gwastro/PyCBC-Tutorials) | Matched-filter workflows | B | Recover a known waveform and use off-source control |
| [Bilby](https://bilby-dev.github.io/bilby/) | Bayesian gravitational-wave inference | B | Test priors, likelihood, posterior and simulated injections |
| [CAMB](https://github.com/cmbant/CAMB) | Standard cosmology solver | B | Baseline cosmological observables |
| [hi_class](https://hiclass-code.net/) | Modified gravity/dark energy cosmology | C | Compare specified extensions against standard outputs |
| [EFTCAMB](https://eftcamb.org/) | Effective-field-theory cosmology | C | Test extended cosmological models |
| [Phantom of RAMSES](https://astro.uni-bonn.de/~pavel/index1.html) | Milgromian/Newtonian galaxy simulation | C | Compare models under common selection and independent tests |
| [CausalSet](https://github.com/wjcunningham7/causets) | Discrete spacetime random/geometric graphs | C | Study proposed spacetime structure; speculative physical theory |
| [SL2Cfoam-next](https://github.com/qg-cpt-marseille/sl2cfoam-next) | Lorentzian spin-foam amplitudes | C | Study technical methods in loop quantum gravity, not experimental validation |

## Data and experimental evidence directory
| Resource | Type | Use / limitation |
|---|---|---|
| [JPL Horizons / ephemerides](https://ssd.jpl.nasa.gov/ephem.html) | Fitted model ephemerides | Solar-system trajectories; not independent raw observations |
| [GWOSC](https://gwosc.org/tutorials/) | Public detector strain/tutorials | Known-event signal recovery and noise controls |
| [SXS](https://data.black-holes.org/waveforms/) | Simulated black-hole waveforms | Numerical benchmark; not measured strain; cite simulation papers and resolution |
| [Stellar Collapse](https://stellarcollapse.org/gwcatalog.html) | Simulated compact-object waveforms | Cross-check model signatures; cite source studies |
| [SPARC](https://astroweb.cwru.edu/SPARC/) | 175 galaxies' photometry and rotation curves | Test radial acceleration relationships; stratify by galaxy, account for correlated nuisance variables |
| [Gaia](https://www.cosmos.esa.int/web/gaia) | Astrometry | Stellar kinematics; selection, distance and binary-orbit effects |
| [Event Horizon Telescope](https://eventhorizontelescope.org/blog/public-data-release-event-horizon-telescope-2017-observations) | VLBI measurements | Imaging/inference benchmark; calibrated data and model assumptions |
| [NANOGrav](https://nanograv.org/science/data) | Pulsar timing | Correlations and stochastic signals, pulsar noise |
| [GRACE-FO](https://podaac.jpl.nasa.gov/GRACE-FO?sections=data) | Earth's gravity field products | Spatial and time-varying mass distributions; inversion and uncertainty |
| [Illustris](https://www.illustris-project.org/data/) | Galaxy simulations | Model-dependent large-scale patterns; manage data size |
| [Planck Legacy Archive](https://pla.esac.esa.int/pla/) | CMB public data products | CMB angular power, correlations; foregrounds and covariance |
| [DESI 2024 VI](https://authors.library.caltech.edu/records/tjjzm-ac912) | Published BAO measurements | Cosmological model validation; not a direct local force experiment |
| [MICROSCOPE final result](https://doi.org/10.1103/PhysRevLett.129.121102) | Equivalence-principle experimental constraint | Benchmark for non-universal gravitational acceleration |
| [Eöt-Wash](https://www.npl.washington.edu/eotwash/torsion-balances) | Torsion balance research | Laboratory tests of gravity and equivalence |
| [LVK GR tests](https://ligo.org/science-summaries/o4b_tgr/) | Published relativistic gravity tests | Constrain candidate models using performed tests, not assumptions of anomaly |

## Literature and discovery infrastructure
- [SciX / ADS](https://science.data.nasa.gov/science-explorer): physics and astronomy research, data and software index.
- [Astrophysics Source Code Library](https://ascl.net/): research software registry.
- [MSC2020](https://msc2020.org/), [zbMATH Open](https://zbmath.org/), [arXiv](https://arxiv.org/), [OEIS](https://oeis.org/): mathematical prior art.
- [Cranmer et al. (2020)](https://arxiv.org/abs/2006.11287): symbolic expressions distilled from network components using structured inductive biases.
- [Cranmer (2023)](https://arxiv.org/abs/2305.01582): PySR methods and benchmarking.
- [Brunton, Proctor & Kutz (2016)](https://doi.org/10.1073/pnas.1517384113): sparse nonlinear dynamics equation recovery.
- [Udrescu & Tegmark (2020)](https://arxiv.org/abs/1905.11481): physics-inspired symbolic regression.
- [Testing general relativity in cosmology](https://doi.org/10.1007/s41114-018-0017-4): review of cosmological probes, modifications and constraints.
- [Radial acceleration relation](https://arxiv.org/abs/1610.08981): empirical regularity; interpretation remains model-dependent.

## Proposed R&D gates (not executed)
1. Calibrate symbolic methods against known analytical force laws, including non-Newtonian decoys. Measure held-out recovery, dimension consistency, coefficient uncertainty, equivalence after algebraic simplification and false-positive rates; benchmark simple log-linear regression, not only AI.
2. Compare integrators and reference data with no hidden leakage: withhold complete trajectories and systems, vary noise, time step, masses and initial conditions. Test energy and angular momentum conservation where applicable.
3. Compare coordinate transformations and curvature invariants using independent symbolic implementations. Include Minkowski (zero curvature), Schwarzschild vacuum outside the singularity (zero Ricci but nonzero Riemann curvature).
4. Reproduce established observations with documented uncertainty: GWOSC known event and off-source controls; SPARC whole-galaxy holdout; use matched baselines and priors.
5. Test model-transfer across scales only with explicit domain and assumptions; Newtonian vs GR vs cosmological regimes differ. Candidate departures must preserve known constraints in tested regimes and predict independent observations.
6. Only promote a new finding after prior-art search, pre-specified validation, quantitative comparison with existing methods and independent replication. An apparent residual is not a new law.

## Pattern transfer and candidate research gaps
- Representation: can coordinate-independent patterns be recovered from projected/noisy observations without giving the learner physical coordinates? Existing Lemos paper explicitly identifies this as a future direction; search subsequent literature before calling it open.
- Identifiability: can we quantify which latent quantities can be jointly recovered and which are confounded under transformations and units?
- Multi-scale robustness: compare equation recovery across independent systems and noise regimes instead of reporting only best-case fits.
- Physical constraints: assess whether invariant-based search improves out-of-domain predictions relative to unconstrained symbolic search.
- Model discrepancy: compare numerical, measurement, selection and modeling error before treating an anomalous residual as evidence of new physics.
- Pure math transfer: graph invariants, topology, recurrence, symmetries and information-theoretic compression may suggest representations across these systems; explicit mappings and counterexamples are required.

## Next decision
Begin with the low-compute replication/benchmark suite AFTER this R&D review is accepted. Do not import third-party source or data until versions, permissions, provenance and license compatibility are verified. Public visibility is not a reuse license. No novel theory, discovery or numerical result is asserted here.
