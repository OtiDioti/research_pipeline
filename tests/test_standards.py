"""Every folder's FOLDER_CONTENT.md lists what is in it (agent_toolkit.standards)."""

import unittest
from pathlib import Path

from agent_toolkit import standards

ROOT = Path(__file__).resolve().parent.parent


class StandardsTest(unittest.TestCase):
    def test_the_folder_lists_are_complete(self):
        self.assertEqual(standards.folder_problems(ROOT), [])


if __name__ == "__main__":
    unittest.main()
