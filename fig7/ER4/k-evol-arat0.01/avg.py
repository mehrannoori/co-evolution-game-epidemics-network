import os

import pandas as pd
import numpy as np


DATA = []

files = [f for f in os.listdir('.') if f[-4:] == '.dat']

for file in files:
    DATA.append(pd.read_csv(file, dtype=float, comment='#', delimiter=','))

avg_df = DATA[0].copy()

for data in DATA[1:]:
    avg_df['avg_rho_c'] += data['avg_rho_c']
    avg_df['avg_rho_d'] += data['avg_rho_d']
    avg_df['avg_rho_i'] += data['avg_rho_i']
    avg_df['avg_rho_s'] += data['avg_rho_s']

avg_df.iloc[:, 1:] /= len(DATA)

avg_df.to_csv('avg.csv', index=False)