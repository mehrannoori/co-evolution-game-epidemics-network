#!/usr/bin/bash
name=$1
idn=$2
bash run.sh $name $idn 1 25 &
bash run.sh $name $idn 26 50 &
bash run.sh $name $idn 51 75 &
bash run.sh $name $idn 76 100 &
