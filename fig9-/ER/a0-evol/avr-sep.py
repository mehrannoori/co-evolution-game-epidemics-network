import sys, os
import numpy as np
import matplotlib.pyplot as plt


def read(files):
    DATA = []
    for file in files:
        DATA.append(np.loadtxt(file, dtype=np.float32, delimiter=',', comments='#').transpose())
    return np.array(DATA)
    
def avr(files):
    DATA = read(files)
    DATA_C = []
    DATA_I = []
    PARAMS = DATA[0][0]
    data_c = DATA[0][1]
    data_i = DATA[0][2]

    nonzerovalue_c = np.zeros(PARAMS.shape)
    zerovalue_c = {}

    nonzerovalue_i = np.zeros(PARAMS.shape)
    zerovalue_i = {}

    DATA_C.append(data_c)
    DATA_I.append(data_i)

    i = 1
    for data in DATA[1:]:
        print('file', i, '...', end='')
        sys.stdout.flush()
        DATA_C.append(data[1])
        DATA_I.append(data[2])
        print('Done')
        i += 1

    for p in range(len(PARAMS)):
        num_c = 0.
        num_i = 0.
        nonzeroc = 0.
        nonzeroi = 0.

        if False:
            for d in range(len(DATA_C)):

                nonzeroc += DATA_C[d][p]
                num_c += 1
                
                nonzeroi += DATA_I[d][p]
                num_i += 1

            nonzerovalue_c[p] = nonzeroc / num_c
            nonzerovalue_i[p] = nonzeroi / num_i
        
        else:
            for d in range(len(DATA_C)):
                if DATA_C[d][p]==0:
                    zerovalue_c[PARAMS[p]] = 0
                else:
                    nonzeroc += DATA_C[d][p]
                    num_c += 1
                
                if DATA_I[d][p]==0:
                    zerovalue_i[PARAMS[p]]=0
                else:
                    nonzeroi += DATA_I[d][p]
                    num_i += 1
            if not num_c==0:
                nonzerovalue_c[p] = nonzeroc / num_c
            if not num_i==0:
                nonzerovalue_i[p] = nonzeroi / num_i


    return PARAMS, nonzerovalue_c, nonzerovalue_i, zerovalue_c, zerovalue_i


def saveAvr(files):
    PARAMS, nonzeroval_c, nonzeroval_i, zeroval_c, zeroval_i = avr(files)

    file_nonzero = open('nonzero.txt', 'wt')
    file_zero_c = open('zero_c.txt', 'wt')
    file_zero_i = open('zero_i.txt', 'wt')

    for i in range(len(PARAMS)):
        file_nonzero.write('%f,%f,%f\n'%(PARAMS[i], nonzeroval_c[i], nonzeroval_i[i]))
    file_nonzero.close()

    for z in zeroval_c.keys():
        file_zero_c.write('%f,0\n'%(z))
    file_zero_c.close()

    for z in zeroval_i.keys():
        file_zero_i.write('%f,0\n'%(z))
    file_zero_i.close()


files = [f for f in os.listdir('.') if f[-4:]=='.dat']
saveAvr(files)
