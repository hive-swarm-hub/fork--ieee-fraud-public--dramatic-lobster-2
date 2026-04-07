"""
Chronon GroupBy: Card1-keyed transaction aggregations.
Proven config from private task: C1/C14 variance + D1 MIN = best signals.
"""

from ai.chronon.api.ttypes import Source, EventSource
from ai.chronon.query import Query, select
from ai.chronon.group_by import (
    GroupBy,
    Aggregation,
    Operation,
    Window,
    TimeUnit,
)

source = Source(
    events=EventSource(
        table="ieee_fraud.transactions",
        query=Query(
            selects=select(
                "card1",
                "TransactionAmt",
                "C1", "C13", "C14",
                "D1", "D4", "D10", "D15",
            ),
            time_column="ts",
        ),
    )
)

window_sizes = [
    Window(length=3, timeUnit=TimeUnit.DAYS),
    Window(length=7, timeUnit=TimeUnit.DAYS),
    Window(length=14, timeUnit=TimeUnit.DAYS),
    Window(length=30, timeUnit=TimeUnit.DAYS),
]

v1 = GroupBy(
    sources=[source],
    keys=["card1"],
    online=True,
    aggregations=[
        Aggregation(input_column="TransactionAmt", operation=Operation.SUM, windows=window_sizes),
        Aggregation(input_column="TransactionAmt", operation=Operation.COUNT, windows=window_sizes),
        Aggregation(input_column="TransactionAmt", operation=Operation.AVERAGE, windows=window_sizes),
        Aggregation(input_column="TransactionAmt", operation=Operation.VARIANCE, windows=window_sizes),
        Aggregation(input_column="TransactionAmt", operation=Operation.MIN, windows=window_sizes),
        Aggregation(input_column="TransactionAmt", operation=Operation.MAX, windows=window_sizes),
        Aggregation(input_column="C1", operation=Operation.AVERAGE, windows=window_sizes),
        Aggregation(input_column="C1", operation=Operation.VARIANCE, windows=window_sizes),
        Aggregation(input_column="C13", operation=Operation.AVERAGE, windows=window_sizes),
        Aggregation(input_column="C14", operation=Operation.AVERAGE, windows=window_sizes),
        Aggregation(input_column="C14", operation=Operation.VARIANCE, windows=window_sizes),
        Aggregation(input_column="D1", operation=Operation.AVERAGE, windows=window_sizes),
        Aggregation(input_column="D1", operation=Operation.MIN, windows=window_sizes),
        Aggregation(input_column="D4", operation=Operation.AVERAGE, windows=window_sizes),
        Aggregation(input_column="D10", operation=Operation.AVERAGE, windows=window_sizes),
        Aggregation(input_column="D15", operation=Operation.AVERAGE, windows=window_sizes),
    ],
)
