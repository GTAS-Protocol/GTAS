"""
Focused verification test for GTAS hop mutation and re-anchoring.
Reuses canonical domain anchoring from `gtas_core.py`.
"""

import unittest

from gtas_core import anchor_payload, verify_context


class TestGTASHopMutation(unittest.TestCase):
    def test_hop_mutation_invalidates_prior_seal_until_reanchored(self) -> None:
        source_text = "Customer asks to check order #402 status."
        initial_seal = anchor_payload(source_text, origin_domain="customer_input")

        # Mutating/summarizing across a hop invalidates the prior seal.
        mutated_summary = "Summary of order #402: customer requested status update."
        self.assertFalse(
            verify_context(
                payload=mutated_summary,
                expected_domain="customer_input",
                received_hash=initial_seal,
            )
        )

        # Re-anchoring binds the new payload state to its new domain and blocks other domains.
        next_hop_seal = anchor_payload(mutated_summary, origin_domain="agent_summary")
        self.assertTrue(
            verify_context(
                payload=mutated_summary,
                expected_domain="agent_summary",
                received_hash=next_hop_seal,
            )
        )
        self.assertFalse(
            verify_context(
                payload=mutated_summary,
                expected_domain="tool_execution",
                received_hash=next_hop_seal,
            )
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)