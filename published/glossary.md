# Glossary

The words the pages in this directory use.

**BNGsim**: The simulator these benchmarks test (the Python package `bngsim`).

**Reference simulator**: Any other simulator that runs the same model: BioNetGen 2 (run_network), BioNetGen 2 (NFsim), BioNetGen 3, libRoadRunner, COPASI, AMICI; for fitting, PyBioNetFit + BioNetGen 2. The front page's key says what each is and how it is timed.

**Suite**: A set of about 10 published models tested one way, for example ODE simulation of SBML files (ode-sbml).

**Test**: One model run with BNGsim and every reference simulator that can run it, with their answers compared. A suite that tests a model in two ways (two settings) has two tests of it.

**Correct**: An answer that agrees with the other simulators' answers within the suite's tolerances. When one simulator disagrees with two that agree, the one that disagrees is wrong. When BNGsim and one other simulator disagree with no third to settle it, the test counts against BNGsim unless a review traced the disagreement to the other simulator (attributions.yaml).

**Declines**: BNGsim refused a model or protocol that it does not support, and said why. Counted apart from correct and wrong.

**Too slow**: The simulator did not finish within the time limit of the test.

**Crash**: The simulator stopped with an error, or its process died.

**Did not converge**: The simulator's solver ran and reported that it could not reach an answer.

**Unsupported**: The simulator, or our code for running it, cannot run the model faithfully, for example a model feature it does not implement.

**Withheld**: A time not shown because BNGsim's answer had not yet passed its check when the timing ran.

**Repeat run**: One run of a model that is already loaded and, where the simulator compiles models, compiled: what a fit or a parameter scan repeats. The time is the median of repeated runs after one untimed run. A simulator that cannot keep a model loaded (BioNetGen 2 (run_network), BioNetGen 3, BioNetGen 2 (NFsim)) pays its start-up in every run.

**One run from scratch**: Loading the model, compiling it where the simulator does, and running it once; for a BioNetGen model, the network generation by BNG2.pl that every simulator reading it needs is included too. What a single simulation costs.

**Case**: One comparison of two times: one model, or one model in one setting where a suite runs it more than one way, or one model at one PSA population level.

**Not checked**: A time compared although no correctness test checked that answer: a whole fit (each fit may end at a different point; the same model's objective function is checked at fixed points) or AMICI's adjoint gradient.

**Estimated**: A time computed rather than measured: central finite differences, 2N of the simulator's measured plain runs for N parameters.

**Speedup**: The other simulator's time divided by BNGsim's on the same model. Above 1× means BNGsim was faster: 3× means the other simulator took three times as long. Below 1× means BNGsim was slower.

**Median [lowest, highest]**: How the speedups over a suite's cases are summarized: the middle value, and the smallest and largest. With an even number of cases the median is the geometric mean of the middle two. Only cases where both simulators gave a correct answer are included.

**Faster on k of n**: In how many of the n compared cases BNGsim's time was shorter.

**Sweep**: BNGsim and one other simulator run on every model of a large collection (a corpus), such as BioModels. Not counted in the suites' totals.

**10th and 90th percentile**: For a sweep: 10% of the models have a smaller speedup than the first number and 10% a larger one than the second.

**ODE**: Ordinary differential equations: a deterministic simulation of a model's concentrations over time.

**SSA**: Gillespie's stochastic simulation algorithm: exact random trajectories of molecule counts.

**PSA**: Partial scaling, an approximate stochastic method; its population level N_c sets how much is approximated (larger is more exact).

**Steady state**: The state where a model's concentrations no longer change.

**Forward sensitivities**: The derivatives of a model's outputs with respect to its parameters, computed along with the simulation.

**Finite differences**: Derivatives estimated by running the model again with each parameter changed a little: 2N runs for N parameters (central differences).

**Adjoint**: AMICI's other way to compute the gradient of one number (a log-likelihood) with respect to the parameters.

**Network-free simulation**: Stochastic simulation that applies a model's rules directly, without generating its reaction network. BNGsim has two methods: RuleMonkey and its built-in NFsim.

**.net, SBML, Antimony, BNG-XML**: Model file formats: the reaction network BioNetGen generates, the Systems Biology Markup Language, a human-readable model language, and BioNetGen's XML for network-free simulation.
