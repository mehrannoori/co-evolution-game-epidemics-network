# Instructure:

### 1) Create the network's adjacency matrix '.txt' file:

- compile and run:
> 
``` 
c++ -O3 -std=c++11 network.cpp -o network.out 
./network.out 
```

### 2) Convert '.txt' adjacency matrix file to '.csv' formatted file for python script:

- compile and run:
> 
``` 
c++ -O3 -std=c++11 convert_net.cpp -o convert_net.out 
./convert_net.out 
```

### 3) run "net.py" python script to plot degree distribution and other detail of network:

>
```
python net.py
```

### 4) Produce results:
- use '.txt' adjacency matrix file alongside 'er.cpp' or 'ba.cpp'

- compile and run to produce result.

- each runnig produce one ensemble wich the ensemble number shold be specified in second argument of running script, the firts argument stand for 'identifier' for the running group.

>
```
c++ -O3 -std=c++11 ba.cpp -o ba-1.out
./ba-1.out x 1
```

- average over ensembles files '.dat' by running the 'avg.py' python script

- generate figure by running 'std-plot.py' python script
