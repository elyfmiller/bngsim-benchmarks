"""The .net reader's right-hand side, conservation laws and parameter overrides
(bench.netfile), which the steady-state capability's engine-free checks stand on.
Hand-written networks with known answers; no simulator."""

from __future__ import annotations

import numpy as np
import pytest

from bench import netfile

# A + B <-> C, with the totals of A and B set by parameters: two conservation laws.
BINDING = """# Created by BioNetGen 2.9.3
begin parameters
    1 kf                1.0  # Constant
    2 kr                1.0  # Constant
    3 A0                2.0  # Constant
    4 B0                1.0  # Constant
    5 half_B0           B0/2  # ConstantExpression
end parameters
begin species
    1 A() A0
    2 B() B0
    3 C() 0
end species
begin reactions
    1 1,2 3 kf #bind
    2 3 1,2 kr #unbind
end reactions
begin groups
    1 Atot                 1,3
    2 Btot                 2,3
    3 twiceC               2*3
end groups
"""

# The genetic toggle switch of Gardner et al. (2000), as BioNetGen 2.9.3 writes it.
TOGGLE = """# Created by BioNetGen 2.9.3
begin parameters
    1 alpha_1     156.25  # Constant
    2 alpha_2     15.6  # Constant
    3 beta        2.5  # Constant
    4 gamma       1.0  # Constant
    5 k_deg       1.0  # Constant
end parameters
begin functions
    1 syn_R1() alpha_1/(1+(Obs_Tot_R2^beta))
    2 syn_R2() alpha_2/(1+(Obs_Tot_R1^gamma))
end functions
begin species
    1 R1() 0
    2 R2() 0
end species
begin reactions
    1 0 1 syn_R1 #_R1
    2 0 2 syn_R2 #_R2
    3 1 0 k_deg #_R3
    4 2 0 k_deg #_R4
end reactions
begin groups
    1 Obs_Tot_R1           1
    2 Obs_Tot_R2           2
end groups
"""


def test_mass_action_rhs_multiplies_the_rate_by_each_reactant():
    net = netfile.parse(BINDING)
    x = np.array([2.0, 1.0, 0.5])
    bind, unbind = 1.0 * 2.0 * 1.0, 1.0 * 0.5
    np.testing.assert_allclose(net.rates(x), [bind, unbind])
    np.testing.assert_allclose(net.rhs(x), [unbind - bind, unbind - bind, bind - unbind])
    f, g = net.flux(x)
    np.testing.assert_allclose(f, net.rhs(x))
    np.testing.assert_allclose(g, [bind + unbind] * 3)


def test_a_repeated_reactant_counts_twice_and_a_statistical_factor_is_kept():
    net = netfile.parse("""begin parameters
 1 k 3
end parameters
begin species
 1 A() 4
 2 D() 0
end species
begin reactions
 1 1,1 2 0.5*k
end reactions
""")
    assert net.rates([4.0, 0.0]) == pytest.approx([0.5 * 3 * 16])
    np.testing.assert_allclose(net.rhs([4.0, 0.0]), [-2 * 24.0, 24.0])


def test_functional_rates_read_observables_and_other_functions():
    net = netfile.parse(TOGGLE)
    u, v = 3.0, 2.0
    np.testing.assert_allclose(
        net.rhs([u, v]), [156.25 / (1 + v ** 2.5) - u, 15.6 / (1 + u) - v])
    chained = netfile.parse(TOGGLE.replace(
        "2 syn_R2() alpha_2/(1+(Obs_Tot_R1^gamma))",
        "2 syn_R2() 0.5*syn_R1()+Obs_Tot_R1"))
    assert chained.rhs([u, v])[1] == pytest.approx(0.5 * 156.25 / (1 + v ** 2.5) + u - v)


def test_observables_take_their_weights():
    net = netfile.parse(BINDING)
    assert net.observables([2.0, 1.0, 0.5]) == {"Atot": 2.5, "Btot": 1.5, "twiceC": 1.0}


def test_a_fixed_species_never_changes_but_still_drives_its_reactions():
    net = netfile.parse("""begin parameters
 1 k 2
end parameters
begin species
 1 $Src() 5
 2 X() 0
end species
begin reactions
 1 1 1,2 k
end reactions
""")
    np.testing.assert_allclose(net.rhs([5.0, 0.0]), [0.0, 10.0])
    assert net.stoichiometry()[0].tolist() == [0.0]


# A clamped drug in a compartment, as BNG2.pl writes it: the $ after the prefix.
CLAMPED = """begin parameters
 1 D0 2
 2 kon 1
 3 koff 1
end parameters
begin species
 1 @cell::R(d) 1.0
 2 @cell::$D(r) D0
 3 @cell::D(r!1).R(d!1) 0
end species
begin reactions
 1 1,2 3 kon
 2 3 1,2 koff
end reactions
"""


def test_a_fixed_species_in_a_compartment_is_fixed():
    net = netfile.parse(CLAMPED)
    assert net.species == ["@cell::R(d)", "@cell::D(r)", "@cell::D(r!1).R(d!1)"]
    assert net.fixed == [False, True, False]
    assert net.stoichiometry()[1].tolist() == [0.0, 0.0]
    # The receptor's total is a law, and so is the clamped drug alone; the drug's
    # total, free and bound, is not (the clamp feeds what binds).
    laws = net.conservation_laws()
    assert laws.shape == (2, 3)
    for unit in ([1.0, 0, 1.0], [0, 1.0, 0]):
        u = np.asarray(unit) / np.linalg.norm(unit)
        np.testing.assert_allclose(laws.T @ (laws @ u), u, atol=1e-12)
    drug_total = np.array([0, 1.0, 1.0]) / np.sqrt(2)
    assert np.linalg.norm(laws @ drug_total) < 0.99
    assert netfile.structure(CLAMPED).species == net.species


@pytest.mark.parametrize("written, name, fixed", [
    ("$A()", "A()", True),
    ("@cell::$A()", "@cell::A()", True),
    ("Lig@EC::$L(r)", "Lig@EC::L(r)", True),  # a named seed species
    ("%x@CP::$A()", "%x@CP::A()", True),  # a labelled one
    ("Lig::$L(r)", "Lig::L(r)", True),
    ("@cell::$L(r!1)@EC.R(l!1)", "@cell::L(r!1)@EC.R(l!1)", True),
    ("@cell::A()", "@cell::A()", False),
    ("Lig@EC::L(r)", "Lig@EC::L(r)", False),
    ("A(b!1).B(a!1)", "A(b!1).B(a!1)", False),
])
def test_a_fixed_species_is_read_wherever_bionetgen_writes_its_dollar(written, name, fixed):
    # BNG2.pl writes a species' header (name, %label, @compartment) then :: then the $.
    text = f"begin species\n 1 {written} 1\nend species\n"
    net = netfile.parse(text)
    assert (net.species, net.fixed) == ([name], [fixed])
    assert netfile.structure(text).species == [name] and netfile.unfixed(written) == name


@pytest.mark.integration
def test_bngsim_names_every_fixed_species_as_the_reader_does_but_for_its_dollar(tmp_path):
    # BNGsim drops a $ after a compartment prefix and keeps one after a name or label;
    # without the $, its names are the reader's (sens's species check compares them so).
    bngsim = pytest.importorskip("bngsim")
    named = CLAMPED.replace("@cell::R(d) 1.0", "Rec@cell::R(d) 1.0").replace(
        "end species", " 4 %x@cell::$A() 3\nend species")
    for text in (CLAMPED, named):
        net = tmp_path / "m.net"
        net.write_text(text)
        names = list(bngsim.Model.from_net(str(net)).species_names)
        assert [netfile.unfixed(n) for n in names] == netfile.structure(text).species


@pytest.mark.parametrize("rate", ["MM kcat Km", "Sat kcat Km", "0.5*Hill k K n"])
def test_rate_laws_the_reader_does_not_evaluate_fail_only_when_asked(rate):
    net = netfile.parse(f"""begin parameters
 1 kcat 1
 2 Km 1
end parameters
begin species
 1 S() 1
 2 P() 0
end species
begin reactions
 1 1 2 {rate}
end reactions
""")
    assert len(net.reactions) == 1  # reading never fails on it
    with pytest.raises(netfile.NetFileError, match="does not evaluate"):
        net.rhs([1.0, 0.0])


def test_a_local_function_is_read_but_not_evaluated():
    net = netfile.parse(TOGGLE.replace("1 syn_R1() alpha_1", "1 syn_R1(x) alpha_1"))
    assert net.function_bodies["syn_R1"] is None
    with pytest.raises(netfile.NetFileError, match="local function"):
        net.rhs([1.0, 1.0])


def test_unreadable_groups_do_not_stop_the_reader():
    net = netfile.parse(TOGGLE.replace("1 Obs_Tot_R1           1", "1 Obs_Tot_R1   x*1"))
    assert net.species == ["R1()", "R2()"] and net.groups_error
    with pytest.raises(netfile.NetFileError, match="bad group line"):
        net.rhs([1.0, 1.0])


def test_overrides_set_a_parameter_and_everything_read_from_it():
    net = netfile.parse(BINDING, {"B0": 4.0, "kr": 3.0})
    assert net.parameters["half_B0"] == 2.0
    assert net.initial == [2.0, 4.0, 0.0]
    assert net.rates([1.0, 1.0, 1.0])[1] == 3.0
    assert net.is_primary("B0") and not net.is_primary("half_B0")
    with pytest.raises(netfile.NetFileError, match="no parameter named 'nope'"):
        netfile.parse(BINDING, {"nope": 1.0})


def test_with_parameters_rewrites_the_number_and_keeps_the_rest():
    text = netfile.with_parameters(BINDING, {"A0": 0.001, "kf": 1e3})
    assert "    3 A0                0.001  # Constant\n" in text
    assert "    1 kf                1000.0  # Constant\n" in text
    assert netfile.parse(text).initial == [0.001, 1.0, 0.0]
    assert text.replace("0.001", "2.0").replace("1000.0", "1.0") == BINDING
    with pytest.raises(netfile.NetFileError, match="is an expression"):
        netfile.with_parameters(BINDING, {"half_B0": 1.0})
    with pytest.raises(netfile.NetFileError, match="no parameter named"):
        netfile.with_parameters(BINDING, {"nope": 1.0})


def test_conservation_laws_span_what_no_reaction_changes():
    net = netfile.parse(BINDING)
    laws, moving = net.subspaces()
    s = net.stoichiometry()
    assert laws.shape == (2, 3) and moving.shape == (3, 1)
    np.testing.assert_allclose(laws @ s, 0.0, atol=1e-12)
    np.testing.assert_allclose(laws @ laws.T, np.eye(2), atol=1e-12)
    # Total A (A + C) and total B (B + C) are in the span of the laws.
    for total in ([1.0, 0.0, 1.0], [0.0, 1.0, 1.0]):
        np.testing.assert_allclose(laws.T @ (laws @ total), total, atol=1e-12)
    # A network with more reactions than species takes the other SVD branch.
    wide = netfile.parse(BINDING.replace("    2 3 1,2 kr #unbind\n",
                                         "    2 3 1,2 kr #unbind\n    3 3 1,2 kr #again\n"
                                         "    4 1,2 3 kf #again\n"))
    assert wide.conservation_laws().shape == (2, 3)


def test_a_fixed_or_untouched_species_is_a_law_of_its_own():
    net = netfile.parse("""begin parameters
 1 k 1
end parameters
begin species
 1 $Src() 1
 2 X() 0
 3 Idle() 7
end species
begin reactions
 1 1 1,2 k
 2 2 0 k
end reactions
""")
    laws = net.conservation_laws()
    assert laws.shape == (2, 3)
    for unit in ([1.0, 0, 0], [0, 0, 1.0]):
        np.testing.assert_allclose(laws.T @ (laws @ unit), unit, atol=1e-12)


def test_pure_sinks_are_produced_and_never_consumed():
    net = netfile.parse("""begin parameters
 1 k 1
end parameters
begin species
 1 A() 1
 2 Deg() 0
 3 $Src() 1
end species
begin reactions
 1 3 3,1 k
 2 1 2 k
end reactions
""")
    assert net.pure_sinks() == [1]


def test_jacobian_by_differences_matches_the_analytic_one():
    net = netfile.parse(BINDING)
    x = np.array([1.5, 0.5, 0.5])
    a, b, _ = x
    want = np.array([[-b, -a, 1.0], [-b, -a, 1.0], [b, a, -1.0]])
    np.testing.assert_allclose(net.jacobian(x), want, rtol=1e-5, atol=1e-6)


def test_a_parameter_named_like_a_python_keyword_is_read_as_a_name():
    # Rubenstein 2007 names its synthesis rate lambda.
    net = netfile.parse("""begin parameters
 1 lambda 2400
 2 d 4
 3 x_0 lambda/d
end parameters
begin species
 1 A() x_0
end species
""")
    assert net.initial == [600.0]
    with pytest.raises(netfile.NetFileError):
        netfile.evaluate("if(a,1,2)", {"a": 1.0})
