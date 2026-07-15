"""Leakage-safe preprocessing utilities for the fraud models."""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


@dataclass
class FraudSplit:
    X_train: pd.DataFrame
    X_test: pd.DataFrame
    y_train: pd.Series
    y_test: pd.Series
    scaler: StandardScaler


def split_and_scale(
    X: pd.DataFrame,
    y: pd.Series,
    *,
    scale_columns: tuple[str, ...] = ("Amount", "hour"),
    test_size: float = 0.2,
    random_state: int = 42,
) -> FraudSplit:
    """Split first, then fit scaling only on the training partition."""
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )
    X_train = X_train.copy()
    X_test = X_test.copy()
    scaler = StandardScaler()
    columns = list(scale_columns)
    X_train.loc[:, columns] = scaler.fit_transform(X_train[columns])
    X_test.loc[:, columns] = scaler.transform(X_test[columns])
    return FraudSplit(X_train, X_test, y_train, y_test, scaler)
