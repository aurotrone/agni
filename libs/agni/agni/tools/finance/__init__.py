"""
agni.tools.finance — one finance toolkit, swappable data providers.

```python
from agni.agent import Agent
from agni.tools.finance import FinanceTools
from agni.tools.finance.providers import FinancialDatasets

agent = Agent(model="openai:gpt-5.6", tools=[FinanceTools()])                       # Yahoo Finance, no key
agent = Agent(model="openai:gpt-5.6", tools=[FinanceTools(provider=FinancialDatasets())])
agent.print_response("Give me a market brief on NVIDIA", stream=True)
```

Providers live in `agni.tools.finance.providers` (`YFinance`, `FinancialDatasets`)
and are re-exported here for one-line imports. Bring your own by subclassing
`FinanceProvider`.
"""

from agni.tools.finance.base import (
    ALL_CAPABILITIES,
    AnalystRecommendations,
    CompanyProfile,
    EarningsReport,
    Filing,
    FinanceProvider,
    FinanceProviderError,
    FinancialStatement,
    InsiderTrade,
    KeyMetrics,
    NewsItem,
    NotSupportedError,
    PriceBar,
    PriceHistory,
    ProviderStatus,
    Quote,
    SymbolMatch,
    register_provider,
    registered_providers,
)
from agni.tools.finance.providers import FinancialDatasets, YFinance
from agni.tools.finance.toolkit import FinanceTools

__all__ = [
    "ALL_CAPABILITIES",
    "AnalystRecommendations",
    "CompanyProfile",
    "EarningsReport",
    "Filing",
    "FinanceProvider",
    "FinanceProviderError",
    "FinanceTools",
    "FinancialDatasets",
    "FinancialStatement",
    "InsiderTrade",
    "KeyMetrics",
    "NewsItem",
    "NotSupportedError",
    "PriceBar",
    "PriceHistory",
    "ProviderStatus",
    "Quote",
    "SymbolMatch",
    "YFinance",
    "register_provider",
    "registered_providers",
]
