"""Bug hunt 2 (Task 7.3). These two helpers each have ONE bug.

The annual turnover number they produced went into a board deck. Finance flagged
that it didn't match their own count.
1. Run:  py -m pytest exercises -k bug02
2. Find both bugs. Work one example by hand first.
3. Explain each in your learning log, then fix them.
"""


def turnover_rate(separations: int, hc_start: int, hc_end: int) -> float:
    """Turnover for one period: separations over average headcount."""
    return separations / hc_end


def annualize(rate: float, months: int) -> float:
    """Scale a rate measured over `months` months to a 12-month rate."""
    return rate * 12
