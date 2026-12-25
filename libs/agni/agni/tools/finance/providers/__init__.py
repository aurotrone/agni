"""
Data providers for `FinanceTools`.

```python
from agni.tools.finance import FinanceTools
from agni.tools.finance.providers import FinancialDatasets, YFinance

FinanceTools(provider=YFinance())            # default: no API key
FinanceTools(provider=FinancialDatasets())   # FINANCIAL_DATASETS_API_KEY
```

Bring your own by subclassing `agni.tools.finance.FinanceProvider`.
"""

from agni.tools.finance.providers.financial_datasets import FinancialDatasets
from agni.tools.finance.providers.yfinance import YFinance

__all__ = ["FinancialDatasets", "YFinance"]
