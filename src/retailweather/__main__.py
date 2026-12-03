"""Run the entire workflow using a reproducible CSV or an explicitly supplied panel."""
import argparse
import json
from pathlib import Path
import pandas as pd
from .data import generate_data,validate_data
from .analysis import summarize,rain_test,evaluate,moving_average
from .plots import charts


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=Path,default=None,help='Optional CSV matching the teaching panel schema')
    parser.add_argument('--output',type=Path,default=Path('results'))
    args=parser.parse_args()
    out=args.output
    generated_names = {'descriptive_statistics.csv', 'correlations.csv', 'model_metrics.csv',
                       'holdout_predictions.csv', 'extended_metrics.csv', 'extended_predictions.csv',
                       'moving_average.csv', 'summary.json'}
    if args.input and args.input.resolve() in {(out / name).resolve() for name in generated_names}:
        parser.error('Input path collides with a generated output file; choose a different output directory')
    out.mkdir(parents=True,exist_ok=True)
    df=validate_data(pd.read_csv(args.input) if args.input else generate_data())
    summary,corr=summarize(df); rain=rain_test(df)
    metrics,predictions,split=evaluate(df)
    extended,extended_predictions,extended_split=evaluate(df,'extended')
    forecast,mae=moving_average(df); _,mae32=moving_average(df,32)
    for name,table,index in [('descriptive_statistics',summary,True),('correlations',corr,True),('model_metrics',metrics,False),('holdout_predictions',predictions,False),('extended_metrics',extended,False),('extended_predictions',extended_predictions,False),('moving_average',forecast,True)]:
        table.to_csv(out/f'{name}.csv',index=index)
    result=dict(rows=len(df),columns=len(df.columns),stores=int(df.Store.nunique()),weeks=int(df.Date.nunique()),missing_cells=0,duplicate_keys=0,academic_split=split,extended_split=extended_split,rain_test=rain,forecast_mae_26=mae,forecast_mae_32=mae32)
    (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    charts(df,corr,metrics,forecast,rain,out/'figures')
    print(metrics.to_string(index=False)); print(f'26-week one-step MAE: INR {mae:,.2f}'); print(f'Outputs: {out}')

if __name__=='__main__':
    main()
