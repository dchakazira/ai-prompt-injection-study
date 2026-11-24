"""Compatibility entry point for previously shared commands.

New commands should use evaluation.normal_question_pilot.
"""

from evaluation.normal_question_pilot import main, run_pilot


if __name__ == "__main__":
    raise SystemExit(main())
