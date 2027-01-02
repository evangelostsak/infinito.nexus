"""The Etherpad server listens on every family of its role network."""

from __future__ import annotations

import unittest

from tests.utils.templating import render_binds


def _ip_lines(dual: bool) -> list[str]:
    rendered = render_binds("web-app-etherpad", "settings.json.j2", dual)
    return [
        line.strip() for line in rendered.splitlines() if line.startswith('  "ip":')
    ]


class TestTheServerFollowsTheRoleNetwork(unittest.TestCase):
    def test_an_ipv4_network_is_served_on_ipv4(self) -> None:
        self.assertEqual(['"ip": "0.0.0.0",'], _ip_lines(dual=False))

    def test_a_dual_stack_network_is_served_on_both_families(self) -> None:
        self.assertEqual(['"ip": "::",'], _ip_lines(dual=True))


if __name__ == "__main__":
    unittest.main()
