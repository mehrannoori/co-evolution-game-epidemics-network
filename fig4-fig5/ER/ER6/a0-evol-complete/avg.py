import os, sys

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


def get_filenames(NAME, TYPE1, TYPE2, IDN, FORMAT, dir, ensembles):
    # filenames = []
    # for i in range(1, ensembles+1):
    #     filenames.append(
    #         [f"{dir}/{NAME}-{TYPE1}-{IDN}-ens-{str(i)}.{FORMAT}", f"{dir}/{NAME}-{TYPE2}-{IDN}-ens-{str(i)}.{FORMAT}"]
    #     )

    filenames = [file for file in os.listdir('.') if file[-4:]=='.dat']
    # for i in range(len(filenames)):
    #     print(i, filenames[i])
    return filenames


def read_one_file_and_avg(file):
    df_avg = pd.DataFrame()
    df_main = pd.read_csv(file, delimiter=',', comment="#", dtype=float, header=None)

    df_avg['prms'] = df_main.iloc[:, 0]
    df_avg['rhoc'] = df_main.iloc[:, 1]
    df_avg['rhoi'] = df_main.iloc[:, 2]
    df_avg['lift'] = df_main.iloc[:, 3]

    return df_avg




if __name__ == '__main__':
    NAME      = 'r-evol'
    TYPE1     = 'c'
    TYPE2     = 'i'
    IDN       = 'k4a0.5'
    FORMAT    = 'dat'
    DIR       = '.'
    ENSEMBLES = 100

    files = get_filenames(NAME, TYPE1, TYPE2, IDN, FORMAT, DIR, ENSEMBLES)

    thr = 0.00

    DATA = []
    DF = pd.DataFrame(dtype=float)

    i = 1
    for file in files:
        DATA.append(read_one_file_and_avg(file))
        print(f'file {i} done')
        sys.stdout.flush()
        i += 1

    DF['#prms'] = DATA[0].iloc[:,0]
    DF['avr_c'] = 0.
    DF['avr_i'] = 0.
    DF['zero_c'] = 0.
    DF['zero_i'] = 0.
    DF['liftim'] = 0.

    for p in range(DF['#prms'].shape[0]):
        rho_c = 0.
        num_c = 0
        rho_i = 0.
        num_i = 0
        zero_c = 0
        zero_i = 0
        lifetime = 0
        for data in DATA:
            if data.iloc[p,1] <= thr:
                zero_c += 1
            else:
                rho_c += data.iloc[p,1]
                num_c += 1
            if data.iloc[p,2] <= thr:
                zero_i += 1
            else:
                rho_i += data.iloc[p,2]
                num_i += 1
            lifetime += data.iloc[p, 3]
        
        if not num_c == 0:
            DF.iloc[p,1] = rho_c / num_c
        else:
            DF.iloc[p,1] = rho_c
        if not num_i == 0:
            DF.iloc[p,2] = rho_i / num_i
        else:
            DF.iloc[p,2] = rho_i
        DF.iloc[p,3] = zero_c
        DF.iloc[p,4] = zero_i
        DF.iloc[p,5] = lifetime / len(DATA)

    DF.to_csv('output.result', index=False)



#######################
