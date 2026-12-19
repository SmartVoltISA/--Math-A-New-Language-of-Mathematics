"""Binary surface adapter for the canonical signed Ω-Math runtime.

The adapter accepts role-typed relation bits and lowers them to the existing
signed IR. The runtime remains the semantic authority; no forked evaluator.
"""
import re
from .parser import Program, ParseError
from .runtime import execute_ir

_RELATION = re.compile(r"^(\s*relation\s+\S+\s+\S+\s+)([01])((?:\s+\S+)?)\s*$")

def relation_bit_to_sign(bit):
    if type(bit) is not int or bit not in (0, 1):
        raise ValueError("RelationBit must be exactly 0 or 1")
    return 1 - 2 * bit

def relation_sign_to_bit(sign):
    if type(sign) is not int or sign not in (-1, 1):
        raise ValueError("legacy RelationState must be exactly -1 or +1")
    return (1 - sign) // 2

def lower_binary_source(source):
    """Translate only relation declarations; preserve all other source lines."""
    if not isinstance(source, str):
        raise TypeError("source must be text")
    lowered = []
    for line_no, raw in enumerate(source.splitlines(), 1):
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            lowered.append(raw)
            continue
        # Binary-native concatenation avoids overloading '+' in the candidate surface.
                concat_match = re.fullmatch(r"(\s*concat\s+)(\S+)\s+(\S+)\s+(\S+)\s*", raw)
        if concat_match:
            lead, name, left, right = concat_match.groups()
            lowered.append(f"{lead}{name} = {left} + {right}")
            continue
        # Permit readable arrows while lowering to the strict v1 reference grammar.
        if stripped.startswith("path "):
                        raw = re.sub(r"\s*->\s*", "->", raw)
            stripped = raw.strip()
        if not stripped.startswith("relation "):
            lowered.append(raw)
            continue
        match = _RELATION.fullmatch(raw)
        if not match:
            raise ParseError(f"line {line_no}: binary relation syntax is 'relation SRC DST BIT [KEY]'")
        prefix, bit_text, suffix = match.groups()
        lowered.append(prefix + str(relation_bit_to_sign(int(bit_text))) + suffix)
    return "\n".join(lowered)

def parse_binary(source):
    """Return the existing validated IR after binary-to-signed lowering."""
    program = Program()
    program.run(lower_binary_source(source))
    return program.to_ir()

def run_binary(source):
    """Execute binary surface source through the canonical reference runtime."""
    return execute_ir(parse_binary(source))
