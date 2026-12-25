from typing import TYPE_CHECKING

from agni.eval.base import BaseEval

if TYPE_CHECKING:
    from agni.eval._observations import RetrievalExpectation as RetrievalExpectation
    from agni.eval.accuracy import AccuracyAgentResponse, AccuracyEval, AccuracyEvaluation, AccuracyResult
    from agni.eval.agent_as_judge import AgentAsJudgeEval, AgentAsJudgeEvaluation, AgentAsJudgeResult
    from agni.eval.comparison import SuiteComparison
    from agni.eval.performance import PerformanceEval, PerformanceResult
    from agni.eval.reliability import ReliabilityEval, ReliabilityResult
    from agni.eval.runner import EvaluationResults, arun_evals, run_evals
    from agni.eval.search import SearchCase, SearchCaseResult, SearchEval, SearchEvalResult
    from agni.eval.suite import (
        Case,
        CaseResult,
        EvalSuite,
        JudgeMode,
        ScorerResult,
        SuiteResult,
        acli,
        arun_cases,
        cli,
        run_cases,
    )

__all__ = [
    "AccuracyAgentResponse",
    "AccuracyEvaluation",
    "AccuracyResult",
    "AccuracyEval",
    "AgentAsJudgeEval",
    "AgentAsJudgeEvaluation",
    "AgentAsJudgeResult",
    "BaseEval",
    "EvaluationResults",
    "run_evals",
    "arun_evals",
    "Case",
    "CaseResult",
    "EvalSuite",
    "JudgeMode",
    "PerformanceEval",
    "PerformanceResult",
    "RetrievalExpectation",
    "ReliabilityEval",
    "ReliabilityResult",
    "SearchCase",
    "SearchCaseResult",
    "SearchEval",
    "SearchEvalResult",
    "SuiteResult",
    "SuiteComparison",
    "ScorerResult",
    "acli",
    "arun_cases",
    "cli",
    "run_cases",
]


def __getattr__(name: str):
    """Lazy import for eval implementations to avoid circular imports with Agent."""
    if name == "RetrievalExpectation":
        from agni.eval._observations import RetrievalExpectation

        return RetrievalExpectation
    if name == "SuiteComparison":
        from agni.eval.comparison import SuiteComparison

        return SuiteComparison
    if name in ("AccuracyAgentResponse", "AccuracyEval", "AccuracyEvaluation", "AccuracyResult"):
        from agni.eval import accuracy

        return getattr(accuracy, name)
    elif name in ("AgentAsJudgeEval", "AgentAsJudgeEvaluation", "AgentAsJudgeResult"):
        from agni.eval import agent_as_judge

        return getattr(agent_as_judge, name)
    elif name in ("PerformanceEval", "PerformanceResult"):
        from agni.eval import performance

        return getattr(performance, name)
    elif name in ("ReliabilityEval", "ReliabilityResult"):
        from agni.eval import reliability

        return getattr(reliability, name)
    elif name in ("EvaluationResults", "run_evals", "arun_evals"):
        from agni.eval import runner

        return getattr(runner, name)
    elif name in ("SearchCase", "SearchCaseResult", "SearchEval", "SearchEvalResult"):
        from agni.eval import search

        return getattr(search, name)
    elif name in (
        "Case",
        "CaseResult",
        "EvalSuite",
        "JudgeMode",
        "SuiteResult",
        "ScorerResult",
        "arun_cases",
        "run_cases",
        "cli",
        "acli",
    ):
        from agni.eval import suite

        return getattr(suite, name)
    raise AttributeError(f"module '{__name__}' has no attribute '{name}'")
