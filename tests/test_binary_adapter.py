"""Differential tests for the binary surface adapter."""
import pytest
from omega_math.binary_adapter import (
    relation_bit_to_sign, relation_sign_to_bit, lower_binary_source,
    parse_binary, run_binary,
)
from omega_math.parser import Program, ParseError
from omega_math.runtime import execute_ir

SAMPLE_BINARY = """entity A 0
entity B 1
entity C 0
relation A B 0 rAB
relation B C 1 rBC
path P = A->B->C
path E = epsilon(A)
incident A rAB
dist A B
sign P
cycle P
path_eq P P
"""

SAMPLE_SIGNED = SAMPLE_BINARY.replace("relation A B 0", "relation A B +1").replace("relation B C 1", "relation B C -1")

def test_mapping_is_bijective():
    assert [relation_bit_to_sign(x) for x in (0, 1)] == [1, -1]
    assert [relation_sign_to_bit(x) for x in (1, -1)] == [0, 1]

@pytest.mark.parametrize("bad", [-1, 2, True, 1.0, "0"])
def test_mapping_rejects_non_bits(bad):
    with pytest.raises(ValueError):
        relation_bit_to_sign(bad)

def test_binary_and_signed_lower_to_identical_ir_and_results():
    binary_ir = parse_binary(SAMPLE_BINARY)
    signed_program = Program()
    signed_program.run(SAMPLE_SIGNED)
    signed_ir = signed_program.to_ir()
    assert binary_ir.normalized() == signed_ir.normalized()
    assert run_binary(SAMPLE_BINARY) == execute_ir(signed_ir)

def test_absence_is_not_a_relation_bit():
    with pytest.raises(ParseError):
        parse_binary("entity A 0\nentity B 1\nrelation A B none")

def test_binary_relation_requires_bit_token():
    with pytest.raises(ParseError):
        parse_binary("entity A 0\nentity B 1\nrelation A B +1")

def test_non_relation_lines_are_not_rewritten():
    text = "entity A 0\nentity B 1\nrelation A B 0 r\n"
    assert "entity A 0" in lower_binary_source(text)
    assert "relation A B +1 r" in lower_binary_source(text)

def test_ambiguous_parallel_relations_still_fail():
    src = "entity A 0\nentity B 1\nrelation A B 0 r1\nrelation A B 1 r2\npath P = A->B"
    with pytest.raises(ParseError):
        parse_binary(src)
