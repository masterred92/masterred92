# Gravity references and tools

## What would recovering a force law show?

Lemos and colleagues studied *Rediscovering orbital mechanics with machine learning* ([Published version at UCL](https://discovery.ucl.ac.uk/id/eprint/10186327/), [preprint](https://arxiv.org/abs/2202.02306), [authors' listed data repository](https://github.com/Pablo-Lemos/orbits)). Their starting point was an ephemeris. An ephemeris combines observations with a dynamical model. Recovering a relationship already in that model can test a method, but cannot independently establish the underlying law. See JPL's [DE440/441](https://ssd.jpl.nasa.gov/doc/de440_de441.html) for an example of ephemeris construction.

Our [synthetic force experiment](experiments/force_recovery/) starts with known equations. Its [follow-up](experiments/pattern_discovery/) checks what changes with the numerical integrator and candidate equations. Neither reproduces the paper's neural network.

## Reference directory

These links come from the original survey. Inclusion records a potential resource. Check each project's data release, assumptions and licence before reuse.

| Task | Resources |
| --- | --- |
| Simulate motion or work with geometry | [REBOUND](https://github.com/hannorein/rebound) · [EinsteinPy](https://docs.einsteinpy.com/en/latest/) · [SageManifolds](https://sagemanifolds.obspm.fr/) |
| Fit equations and compare methods | [PySR](https://github.com/astroautomata/PySR) · [PySINDy](https://pysindy.readthedocs.io/en/latest/) · [AI Feynman](https://github.com/SJ001/AI-Feynman) · [SRBench](https://cavalab.org/srbench/) |
| Formalise an argument | [Mathlib](https://mathlib.org/) |
| Model spacetime | [Einstein Toolkit](https://www.einsteintoolkit.org/) · [GRChombo](https://github.com/GRTLCollaboration/GRChombo) · [SpECTRE](https://github.com/sxs-collaboration/spectre) · [NRPy](https://github.com/nrpy/nrpy) · [Black Hole Perturbation Toolkit](https://bhptoolkit.org/) · [TInvar](https://github.com/BlackHolePerturbationToolkit/TInvar) |
| Study light propagation and lensing | [GYOTO](https://github.com/gyoto/Gyoto) · [lenstronomy](https://github.com/lenstronomy/lenstronomy) |
| Analyse gravitational waves | [GWpy](https://github.com/gwpy/gwpy) · [PyCBC tutorials](https://github.com/gwastro/PyCBC-Tutorials) · [Bilby](https://bilby-dev.github.io/bilby/) |
| Compare cosmological or gravity models | [CAMB](https://github.com/cmbant/CAMB) · [hi_class](https://hiclass-code.net/) · [EFTCAMB](https://eftcamb.org/) · [Phantom of RAMSES](https://astro.uni-bonn.de/~pavel/index1.html) · [CausalSet](https://github.com/wjcunningham7/causets) · [SL2Cfoam-next](https://github.com/qg-cpt-marseille/sl2cfoam-next) |
| Find orbits, waveforms and collapse data | [JPL Horizons / ephemerides](https://ssd.jpl.nasa.gov/ephem.html) · [GWOSC](https://gwosc.org/tutorials/) · [SXS](https://data.black-holes.org/waveforms/) · [Stellar Collapse](https://stellarcollapse.org/gwcatalog.html) |
| Compare astronomical surveys and archives | [SPARC](https://astroweb.cwru.edu/SPARC/) · [Gaia](https://www.cosmos.esa.int/web/gaia) · [Event Horizon Telescope](https://eventhorizontelescope.org/blog/public-data-release-event-horizon-telescope-2017-observations) · [NANOGrav](https://nanograv.org/science/data) · [GRACE-FO](https://podaac.jpl.nasa.gov/GRACE-FO?sections=data) · [Illustris](https://www.illustris-project.org/data/) · [Planck Legacy Archive](https://pla.esac.esa.int/pla/) |
| Review observational and laboratory tests | [DESI 2024 VI](https://authors.library.caltech.edu/records/tjjzm-ac912) · [MICROSCOPE final result](https://doi.org/10.1103/PhysRevLett.129.121102) · [Eöt-Wash](https://www.npl.washington.edu/eotwash/torsion-balances) · [LVK GR tests](https://ligo.org/science-summaries/o4b_tgr/) |
| Search for prior work and code | [SciX / ADS](https://science.data.nasa.gov/science-explorer) · [Astrophysics Source Code Library](https://ascl.net/) · [MSC2020](https://msc2020.org/) · [zbMATH Open](https://zbmath.org/) · [arXiv](https://arxiv.org/) · [OEIS](https://oeis.org/) |

## Further reading

- Equation discovery and system identification. [Cranmer et al. (2020)](https://arxiv.org/abs/2006.11287) · [Cranmer (2023)](https://arxiv.org/abs/2305.01582) · [Brunton, Proctor & Kutz (2016)](https://doi.org/10.1073/pnas.1517384113) · [Udrescu & Tegmark (2020)](https://arxiv.org/abs/1905.11481)
- Gravity and galaxy dynamics. [Testing general relativity in cosmology](https://doi.org/10.1007/s41114-018-0017-4) · [Radial acceleration relation](https://arxiv.org/abs/1610.08981)

[Results](RESULTS.md) · [Field map](Gravity-Pattern-Research.md)
