"""Statistical exploration and time-aware model evaluation."""
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import make_pipeline
from .data import FEATURES, TARGET, WEATHER


def summarize(df):
    return df[[TARGET]+WEATHER].agg(['mean','median','std','min','max']), df[WEATHER+[TARGET]].corr()


def rain_test(df):
    wet = df.loc[df.Rainfall_mm > 0,TARGET]
    dry = df.loc[df.Rainfall_mm == 0,TARGET]
    if len(wet) < 2 or len(dry) < 2:
        raise ValueError("Welch test requires at least two wet and two dry observations")
    result = stats.ttest_ind(wet,dry,equal_var=False)
    if not np.isfinite([result.statistic, result.pvalue]).all():
        raise ValueError("Welch test is undefined for these groups")
    # Independence is questionable for repeated observations; illustrative only.
    return dict(wet_n=len(wet), dry_n=len(dry), wet_mean=float(wet.mean()), dry_mean=float(dry.mean()), t=float(result.statistic), p=float(result.pvalue))


def split_data(df, protocol='academic'):
    if protocol not in ("academic", "extended"):
        raise ValueError("Unknown protocol")
    dates = sorted(df.Date.unique())
    cutoff = pd.Timestamp('2023-01-01') if protocol == 'academic' else pd.Timestamp(dates[int(len(dates)*.8)])
    return df[df.Date < cutoff].copy(), df[df.Date >= cutoff].copy()


def evaluate(df, protocol='academic'):
    """Academic: original numeric store. Extended: date 80/20 and categorical store."""
    if protocol not in ('academic','extended'):
        raise ValueError('Unknown protocol')
    train,test = split_data(df,protocol)
    models = {
        'Linear Regression': LinearRegression(),
        'Decision Tree': DecisionTreeRegressor(max_depth=7,min_samples_leaf=12,random_state=42),
        'Random Forest': RandomForestRegressor(n_estimators=120,max_depth=10,min_samples_leaf=3,random_state=42,n_jobs=1),
    }
    if protocol == 'extended':
        models['Store/calendar baseline'] = LinearRegression()
    scores, predictions = [], []
    for name, model in models.items():
        features = ['Store','Promotion','Holiday','Season_sin','Season_cos'] if name == 'Store/calendar baseline' else FEATURES.copy()
        # Extended weather model uses the same calendar inputs as its baseline.
        if protocol == 'extended':
            if name != 'Store/calendar baseline':
                features += ['Season_sin','Season_cos']
            for part in (train,test):
                week = (part.Date-pd.Timestamp('2021-01-01')).dt.days / 7
                part['Season_sin'] = np.sin(2*np.pi*week/52)
                part['Season_cos'] = np.cos(2*np.pi*week/52)
            transform = ColumnTransformer([('store',OneHotEncoder(handle_unknown='ignore'),['Store'])],remainder='passthrough')
            model = make_pipeline(transform,model)
        model.fit(train[features],train[TARGET])
        predicted = model.predict(test[features])
        scores.append([name,r2_score(test[TARGET],predicted),mean_absolute_error(test[TARGET],predicted),np.sqrt(mean_squared_error(test[TARGET],predicted))])
        predictions.append(test[['Date','Store',TARGET]].assign(Model=name,Prediction_INR=predicted))
    return pd.DataFrame(scores,columns=['Model','R2','MAE_INR','RMSE_INR']),pd.concat(predictions,ignore_index=True),dict(train_rows=len(train),test_rows=len(test),train_end=str(train.Date.max().date()),test_start=str(test.Date.min().date()))


def moving_average(df, weeks=26):
    """One-step forecast of across-store weekly mean; no current-week input."""
    actual = df.groupby('Date')[TARGET].mean().sort_index()
    if not isinstance(weeks, int) or isinstance(weeks, bool) or not 1 <= weeks <= len(actual) - 4:
        raise ValueError('Forecast weeks must be between 1 and the number of weeks with four prior observations')
    predicted = actual.shift(1).rolling(4).mean()
    result = pd.DataFrame({'Actual_INR':actual,'Forecast_INR':predicted}).tail(weeks)
    return result, float(mean_absolute_error(result.Actual_INR,result.Forecast_INR))
