"""
Agni Instantiation Comparison Benchmark
=======================================

Creates an Agni Agent with an OpenAI model reference and one function tool:
the same shape every framework in this folder is measured with.
"""

from _compare import iterations, run_benchmarks
from agni.agent import Agent
from agni.eval.performance import PerformanceEval
from agni.models.openai import OpenAIResponses


# ---------------------------------------------------------------------------
# Benchmark Tool
# ---------------------------------------------------------------------------
def get_weather(city: str) -> str:
    """Return the weather for a city."""
    return "sunny in " + city


# ---------------------------------------------------------------------------
# Benchmark Function
# ---------------------------------------------------------------------------
def agni_instantiation():
    return Agent(
        model=OpenAIResponses(id="gpt-5.5"), tools=[get_weather], telemetry=False
    )


# ---------------------------------------------------------------------------
# Create Evaluation
# ---------------------------------------------------------------------------
agni_instantiation_perf = PerformanceEval(
    name="agni_instantiation",
    func=agni_instantiation,
    num_iterations=iterations(1000),
    telemetry=False,
)

# ---------------------------------------------------------------------------
# Run Evaluation
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    run_benchmarks([agni_instantiation_perf], group="comparison")
