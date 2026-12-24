"""
Tests for the ESLint adapter.
"""

import subprocess
import unittest
from unittest.mock import patch

from validation_accelerator.adapters.base import (ValidationResultStatus,
                                                  ValidationTask)
from validation_accelerator.adapters.eslint import ESLintAdapter


class TestESLintAdapter(unittest.TestCase):
    """Test cases for ESLintAdapter."""

    def setUp(self):
        """Set up test fixtures."""
        self.adapter = ESLintAdapter()
        # Pretend eslint is installed so validate() runs the tool.
        self.adapter._eslint_path = "eslint"

    def test_validate_reports_timed_success(self):
        """A successful eslint run returns a timed success result."""
        task = ValidationTask(
            "eslint-run", "Lint the project", "eslint", [], metadata={"path": "src"}
        )
        completed = subprocess.CompletedProcess(
            args=["eslint", "src"], returncode=0, stdout="0 problems", stderr=""
        )

        with patch.object(
            self.adapter, "_get_eslint_version", return_value="9.18.0"
        ), patch(
            "validation_accelerator.adapters.eslint.subprocess.run",
            return_value=completed,
        ):
            result = self.adapter.validate(task)

        self.assertEqual(result.task_id, "eslint-run")
        self.assertEqual(result.status, ValidationResultStatus.SUCCESS)
        self.assertGreaterEqual(result.duration, 0)
        self.assertEqual(result.output, "0 problems")
        self.assertIsNone(result.error)
        self.assertEqual(result.metadata["return_code"], 0)
        self.assertEqual(result.metadata["eslint_version"], "9.18.0")


if __name__ == "__main__":
    unittest.main()
