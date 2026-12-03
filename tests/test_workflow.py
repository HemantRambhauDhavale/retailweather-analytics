import pandas as pd
import pytest
from retailweather.data import generate_data,validate_data,TARGET
from retailweather.analysis import evaluate,moving_average,rain_test,split_data,summarize

@pytest.fixture(scope='module')
def panel():
    return validate_data(generate_data())

def test_reproducible_csv(panel):
    pd.testing.assert_frame_equal(panel,validate_data(pd.read_csv('data/Synthetic_Retail_Weather_Data.csv')))
    assert panel.shape==(1560,8)
    assert panel[TARGET].mean()==pytest.approx(54910.58,abs=.01)

def test_duplicate_rejected(panel):
    with pytest.raises(ValueError,match='Duplicate'):
        validate_data(pd.concat([panel,panel.iloc[[0]]]))

def test_missing_rejected(panel):
    bad=panel.copy(); bad.loc[0,'Rainfall_mm']=None
    with pytest.raises(ValueError,match='missing'):
        validate_data(bad)

def test_range_rejected(panel):
    bad=panel.copy(); bad.loc[0,'Rainfall_mm']=-1
    with pytest.raises(ValueError,match='range'):
        validate_data(bad)

def test_incomplete_panel_rejected(panel):
    with pytest.raises(ValueError,match='complete'):
        validate_data(panel.iloc[:-1])

@pytest.mark.parametrize('protocol,counts',[('academic',(1050,510)),('extended',(1240,320))])
def test_time_split(panel,protocol,counts):
    train,test=split_data(panel,protocol)
    assert (len(train),len(test))==counts
    assert train.Date.max()<test.Date.min()
    assert not set(train.Date)&set(test.Date)

def test_report_statistics(panel):
    _,corr=summarize(panel); rain=rain_test(panel)
    assert corr.loc['Temperature_C',TARGET]==pytest.approx(.4689,abs=.0001)
    assert rain['wet_n']==1001 and rain['dry_n']==559
    assert rain['t']==pytest.approx(-5.3259,abs=.0001)

def test_academic_models(panel):
    scores,pred,_=evaluate(panel)
    assert len(pred)==510*3
    assert scores.sort_values('RMSE_INR').iloc[0].Model=='Linear Regression'
    assert scores.iloc[0].RMSE_INR==pytest.approx(4403.5925,abs=.01)

def test_extended_models(panel):
    scores,pred,_=evaluate(panel,'extended')
    assert len(pred)==320*4
    assert scores.RMSE_INR.gt(0).all()
    assert scores.iloc[0].RMSE_INR < scores.iloc[-1].RMSE_INR

def test_forecast_no_current_week_leakage(panel):
    forecast,mae=moving_average(panel)
    weekly=panel.groupby('Date')[TARGET].mean()
    date=forecast.index[0]
    assert forecast.loc[date,'Forecast_INR']==pytest.approx(weekly.loc[weekly.index<date].tail(4).mean())
    assert mae==pytest.approx(1491.4471,abs=.001)
    assert moving_average(panel,32)[1]==pytest.approx(1455.6893,abs=.001)

@pytest.mark.parametrize('column,value', [('Promotion',2),('Holiday',-1),('Store',11),('Humidity_pct',101),('Weekly_Sales_INR',-1),('Temperature_C',float('inf'))])
def test_invalid_values(panel,column,value):
    bad=panel.copy(); bad.loc[0,column]=value
    with pytest.raises(ValueError):
        validate_data(bad)


def test_duplicate_columns_rejected(panel):
    with pytest.raises(ValueError,match='schema'):
        validate_data(pd.concat([panel,panel[['Store']]],axis=1))


def test_wrong_dates_rejected(panel):
    bad=panel.copy(); bad.loc[0,'Date']=pd.Timestamp('2020-01-01')
    with pytest.raises(ValueError,match='complete'):
        validate_data(bad)


def test_shuffled_csv_order(panel):
    pd.testing.assert_frame_equal(panel,validate_data(panel.sample(frac=1,random_state=42)))


def test_invalid_protocol(panel):
    with pytest.raises(ValueError,match='Unknown protocol'):
        split_data(panel,'typo')


@pytest.mark.parametrize('weeks',[0,153,-1,2.5])
def test_invalid_forecast_window(panel,weeks):
    with pytest.raises(ValueError,match='Forecast weeks'):
        moving_average(panel,weeks)


def test_rain_groups_required(panel):
    with pytest.raises(ValueError,match='Welch test requires'):
        rain_test(panel.assign(Rainfall_mm=0))


def test_cli_input_collision(tmp_path,panel):
    import subprocess,sys
    input_path=tmp_path/'model_metrics.csv'
    panel.to_csv(input_path,index=False)
    before=input_path.read_bytes()
    result=subprocess.run([sys.executable,'-m','retailweather','--input',str(input_path),'--output',str(tmp_path)],capture_output=True,text=True)
    assert result.returncode!=0 and 'collides' in result.stderr
    assert input_path.read_bytes()==before
