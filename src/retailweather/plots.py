"""Generate portable PNG figures from computed results."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from .data import TARGET


def charts(df,corr,metrics,forecast,rain,out):
    out.mkdir(parents=True,exist_ok=True)
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':140})
    def save(name):
        plt.tight_layout(); plt.savefig(out/f'{name}.png',dpi=160,bbox_inches='tight'); plt.close()
    weekly=df.groupby('Date')[TARGET].mean()
    plt.figure(figsize=(9,3)); plt.plot(weekly.index,weekly/1000,color='#146C94'); plt.title('Synthetic mean weekly sales | 10 stores'); plt.ylabel('INR thousands'); plt.grid(alpha=.2); save('01_sales_trend')
    plt.figure(figsize=(7,3)); plt.hist(df[TARGET],bins=26,color='#146C94',edgecolor='white'); plt.xlabel('Weekly sales (INR)'); plt.ylabel('Store-weeks'); plt.title('Sales distribution'); save('02_sales_distribution')
    fig,axes=plt.subplots(1,2,figsize=(9,3.5))
    for ax,col,label in zip(axes,['Temperature_C','Rainfall_mm'],['Temperature (C)','Rainfall (mm)']):
        ax.scatter(df[col],df[TARGET]/1000,s=8,alpha=.22,color='#146C94'); ax.set(xlabel=label,ylabel='Sales (INR thousands)')
    save('03_weather_scatter')
    plt.figure(figsize=(5,4)); im=plt.imshow(corr,vmin=-1,vmax=1,cmap='BrBG'); labels=['Temp','Rain','Humidity','Sales']; plt.xticks(range(4),labels); plt.yticks(range(4),labels)
    for i in range(4):
        for j in range(4): plt.text(j,i,f'{corr.iloc[i,j]:+.2f}',ha='center',va='center',color='white' if abs(corr.iloc[i,j])>.7 else 'black')
    plt.colorbar(im); plt.title('Pearson correlation'); save('04_correlation_heatmap')
    plt.figure(figsize=(6,3)); plt.bar(['Dry','Rainy'],[rain['dry_mean'],rain['wet_mean']],color=['#146C94','#B67A36']); plt.ylabel('Mean sales (INR)'); plt.title('Unadjusted rainfall group comparison'); save('05_rain_group')
    plt.figure(figsize=(7,3)); ordered=metrics.sort_values('RMSE_INR'); plt.bar(ordered.Model,ordered.RMSE_INR,color='#146C94'); plt.ylabel('Test RMSE (INR)'); plt.title('2023 holdout | lower is better'); save('06_model_comparison')
    plt.figure(figsize=(8,3)); plt.plot(forecast.index,forecast.Actual_INR/1000,label='Actual'); plt.plot(forecast.index,forecast.Forecast_INR/1000,label='Lagged 4-week mean',ls='--'); plt.ylabel('INR thousands'); plt.title('One-step baseline | last 26 weeks'); plt.legend(); save('07_moving_average')
