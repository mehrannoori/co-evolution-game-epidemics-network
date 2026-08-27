#!/usr/bin/bash
name=$1
idn=$2
for (( ens=$3; ens<=$4; ens++ ))
do
    c++ -O3 -std=c++11 $name.cpp -o $name-$idn-$ens.out && ./$name-$idn-$ens.out $idn $ens > log-$idn-$ens
done