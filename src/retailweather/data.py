"""Deterministic weekly panel, transcribed from academic report Topic 15."""
import numpy as np
import pandas as pd

COLUMNS = ['Date','Store','Temperature_C','Rainfall_mm','Humidity_pct','Promotion','Holiday','Weekly_Sales_INR']
TARGET = 'Weekly_Sales_INR'
WEATHER = ['Temperature_C','Rainfall_mm','Humidity_pct']
FEATURES = WEATHER + ['Promotion','Holiday','Store']


def generate_data(seed=42):
    """Generate simulated observations; never treat them as observed retail data."""
    rng = np.random.default_rng(seed)
    dates = pd.date_range('2021-01-01', periods=156, freq='W-FRI')
    rows = []
    for store in range(1, 11):
        for i, date in enumerate(dates):
            # Preserve the original draw order and equations for reproducibility.
            temperature = 24 + 9*np.sin(2*np.pi*(i-10)/52) + rng.normal(0, 2.3)
            rain = max(0, rng.gamma(1.5, 3) - 2.5)
            humidity = np.clip(60 + 1.1*rain + rng.normal(0, 9), 25, 99)
            promotion = int(rng.random() < 0.25)
            holiday = int(date.month in [11, 12] and rng.random() < 0.3)
            sales = (39000 + store*1100 + 410*temperature - 500*rain
                     + 3400*promotion + 5500*holiday
                     + 2600*np.sin(2*np.pi*i/52) + rng.normal(0, 3600))
            rows.append([date, store, round(temperature, 2), round(rain, 2),
                         round(humidity, 1), promotion, holiday, round(max(1000, sales), 2)])
    return pd.DataFrame(rows, columns=COLUMNS)


def validate_data(frame):
    """Fail loudly rather than silently repairing invalid observations."""
    if not frame.columns.is_unique or set(frame.columns) != set(COLUMNS):
        raise ValueError('Unexpected schema')
    df = frame[COLUMNS].copy()
    df.Date = pd.to_datetime(df.Date, errors='raise')
    for col in COLUMNS[1:]:
        df[col] = pd.to_numeric(df[col], errors='raise')
    if df.empty or df.isna().any().any() or not np.isfinite(df[COLUMNS[1:]].to_numpy()).all():
        raise ValueError('Empty, missing or nonfinite values')
    if df.duplicated(['Date','Store']).any():
        raise ValueError('Duplicate store-week keys')
    if (df.Rainfall_mm < 0).any() or not df.Humidity_pct.between(0,100).all() or (df[TARGET] < 0).any():
        raise ValueError('Invalid measurement range')
    if not df.Store.isin(range(1,11)).all() or not df.Promotion.isin([0,1]).all() or not df.Holiday.isin([0,1]).all():
        raise ValueError('Invalid store or binary flag')
    weeks = pd.date_range('2021-01-01', periods=156, freq='W-FRI')
    if len(df) != 1560 or not df.Date.isin(weeks).all() or not df.groupby('Date').Store.nunique().eq(10).all():
        raise ValueError('Expected complete 10-store, 156-week teaching panel')
    return df.sort_values(['Store','Date']).reset_index(drop=True)
