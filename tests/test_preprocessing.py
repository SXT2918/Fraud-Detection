import numpy as np
import pandas as pd

from src.preprocessing import split_and_scale


def test_scaler_is_fit_on_training_partition_only():
    rows = 100
    X = pd.DataFrame(
        {
            "Amount": np.arange(rows, dtype=float),
            "hour": np.arange(rows, dtype=float) % 24,
            "V1": np.linspace(-1, 1, rows),
        }
    )
    y = pd.Series(([0] * 90) + ([1] * 10))

    result = split_and_scale(X, y)

    assert np.allclose(result.X_train[["Amount", "hour"]].mean(), 0, atol=1e-12)
    assert len(result.X_test) == 20
    assert result.y_train.mean() == result.y_test.mean()
