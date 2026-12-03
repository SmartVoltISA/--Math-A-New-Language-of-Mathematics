#!/usr/bin/env python3
"""Ω-0 Potential Distinction 001 — zero activity vs admissible possibility."""
from dataclasses import dataclass

@dataclass(frozen=True)
class State:
    name: str
    activity: float
    admissible_next: tuple
    stored_capacity: float = 0.0

def potential_count(s: State) -> int:
    return len(s.admissible_next)

def main():
    # Same measured activity, different transition possibilities.
    latent = State("latent", 0.0, ("a", "b", "c"), 0.0)
    terminal = State("terminal", 0.0, (), 0.0)
    stored = State("stored", 0.0, ("release",), 5.0)
    active = State("active", 2.0, ("continue",), 0.0)

    checks = {
        "same_zero_activity_latent_vs_terminal":
            latent.activity == terminal.activity == 0.0,
        "latent_has_admissible_transitions":
            potential_count(latent) == 3,
        "terminal_has_no_admissible_transitions":
            potential_count(terminal) == 0,
        "equal_activity_does_not_imply_equal_potential":
            potential_count(latent) != potential_count(terminal),
        "stored_capacity_is_separate_from_activity":
            stored.activity == 0.0 and stored.stored_capacity > 0.0,
        "potential_depends_on_declared_transition_rule":
            potential_count(latent) == 3 and potential_count(
                State("same-observed-state-alternate-rule", 0.0, ())
            ) == 0,
        "zero_activity_not_zero_state_description":
            latent.activity == 0.0 and latent.name != "",
        "active_state_can_also_have_future_options":
            active.activity > 0.0 and potential_count(active) > 0,
    }
    for k, v in checks.items():
        print(f"{k}: {'PASS' if v else 'FAIL'}")
    print(f"TOTAL: {sum(checks.values())}/{len(checks)}")
    print("latent_potential_count:", potential_count(latent))
    print("terminal_potential_count:", potential_count(terminal))
    if not all(checks.values()):
        raise SystemExit(1)

if __name__ == "__main__":
    main()
