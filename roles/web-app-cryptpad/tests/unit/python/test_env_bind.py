"""CryptPad listens on every family of its role network."""

from __future__ import annotations

import unittest

from tests.utils.templating import render_binds

MAIN = "https://pad.example.test"
SANDBOX = "https://sandbox.example.test"


def _origin_lines(dual: bool) -> list[str]:
    rendered = render_binds(
        "web-app-cryptpad",
        "env.j2",
        dual,
        filters={"hash": lambda value, _name: value, "human_to_bytes": str},
        CRYPTPAD_MAIN_ORIGIN=MAIN,
        CRYPTPAD_SANDBOX_ORIGIN=SANDBOX,
    )
    return [
        line
        for line in rendered.splitlines()
        if "ORIGIN" in line or "_HOST" in line or "_DOMAIN" in line
    ]


class TestTheServerFollowsTheRoleNetwork(unittest.TestCase):
    def test_an_ipv4_network_keeps_the_settings_of_the_image(self) -> None:
        self.assertEqual(
            [f"CPAD_MAIN_DOMAIN={MAIN}", f"CPAD_SANDBOX_DOMAIN={SANDBOX}"],
            _origin_lines(dual=False),
        )

    def test_a_dual_stack_network_leaves_the_bind_to_the_settings_file(self) -> None:
        self.assertEqual(
            [
                "CRYPTPAD_BIND_HOST=::",
                f"CRYPTPAD_MAIN_ORIGIN={MAIN}",
                f"CRYPTPAD_SANDBOX_ORIGIN={SANDBOX}",
            ],
            _origin_lines(dual=True),
        )


if __name__ == "__main__":
    unittest.main()
