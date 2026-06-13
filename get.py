import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Crucial for Linux/Ubuntu environments to prevent GUI thread errors
import matplotlib.pyplot as plt
from io import BytesIO
import base64
from os import getcwd, path

# okun_data.csv file path construction
okun_data = path.join(path.dirname(path.abspath(__file__)), 'okun_data.csv')

def get_data(st_m=1, st_y=1949, end_m=1, end_y=2500):
    # Read the Dataframe, change index and set datetime
    df = pd.read_csv(okun_data)
    df['DATE'] = pd.to_datetime(df['DATE'])
    
    # Set the proper start and end dates based on inputs
    user_start = pd.to_datetime(f'{st_y}-{st_m:02d}-01')
    user_end = pd.to_datetime(f'{end_y}-{end_m:02d}-01')
    
    # Keep selection within bounds of data file limits
    start = max(df['DATE'].iloc[0], user_start)
    end = min(df['DATE'].iloc[-1], user_end)
    
    df.set_index('DATE', inplace=True)
    sub_df = df.loc[start:end].copy()
    return sub_df

def make_chart_image(fig):
    # Save plot figure context cleanly to a BytesIO memory array
    image_stream = BytesIO()
    fig.savefig(image_stream, format='png', facecolor='#2d2d2d', bbox_inches='tight')
    image_stream.seek(0)
    
    # Return image encoded to base64 string for embedding in template
    encoded_string = base64.b64encode(image_stream.read()).decode('utf-8')
    plt.close(fig)  # Memory safeguard to close the figure window asset 
    return encoded_string

def linefit(x, y):
    # Calculate summary statistics explicitly using pandas series mechanics
    mean_x = x.mean()
    mean_y = y.mean()
    std_x = x.std()
    std_y = y.std()
    r = x.corr(y)
    
    # Calculate the slope, intercept, and r-squared values
    b = r * (std_y / std_x)
    a = mean_y - (b * mean_x)
    r_sq = r ** 2
    
    # Return regression information tuple
    return b, a, r_sq

def scatter(st_m=1, st_y=1949, end_m=1, end_y=2500):
    # Retrieve scoped dataset partition
    df = get_data(st_m, st_y, end_m, end_y)
    start, end = df.index[0], df.index[-1]
    
    # Extract targeted observation features
    x, y = df['GDP %chg'], df['UP chg']

    # Invoke the calculations tracking statistical weights
    b, a, r_sq = linefit(x, y)

    # Initialize isolated figure layout environments explicitly
    fig, ax = plt.subplots(figsize=(10, 6))
    fig.patch.set_facecolor('#2d2d2d')
    ax.set_facecolor('#2d2d2d')
    
    # Style axis spine wrappers and color channels
    for spine in ax.spines.values():
        spine.set_color('white')
        
    ax.tick_params(axis='both', colors='white')
    ax.xaxis.grid(True, color='white', linestyle='--', linewidth=0.1)
    ax.yaxis.grid(True, color='white', linestyle='--', linewidth=0.1)
    
    # Plot observations coordinates
    ax.scatter(x, y, color='orange', marker='+', s=80, label='Observations')
    
    # Calculate vector space markers for overlaying line trajectories
    x_fit = pd.Series([x.min(), x.max()])
    y_fit = a + b * x_fit
    ax.plot(x_fit, y_fit, color='red', linewidth=2, label='Fit Line')
    
    # Text alignments and labels
    ax.set_xlabel('% ▲ GDP', color='white')
    ax.set_ylabel('▲ Unemployment', color='white')
    ax.legend(facecolor='#2d2d2d', labelcolor='white')
    
    plt.suptitle('Historical Observations & Model Fit', color='orange', size=22)
    start_dt, end_dt = start.strftime('%b/%Y'), end.strftime('%b/%Y')
    ax.set_title(f'For the Period {start_dt} to {end_dt}', fontsize=12, color='white', style='italic')

    # Return structure matching what main.py extracts
    return make_chart_image(fig), (b, a, r_sq)

#--------------------------------------------------------------------------------------------------------

if __name__ == '__main__':
    # Local loop debugging module to execute direct testing runs
    sm, sy, em, ey = 7, 1951, 5, 2022
    img_data, stats_tuple = scatter(sm, sy, em, ey)
    print("Execution Success. Data Package Generated Type:", type(img_data))
    print("Calculated Stats (b, a, r_sq):", stats_tuple)