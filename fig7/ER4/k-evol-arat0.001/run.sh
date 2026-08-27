for i in {1..20}; do c++ -O3 -std=c++11 er.cpp -o er-$i.out; done

for i in {1..5}; do ./er-$i.out 4 $i > log-$i; done &

for i in {6..10}; do ./er-$i.out 4 $i > log-$i; done &

for i in {11..15}; do ./er-$i.out 4 $i > log-$i; done &

for i in {16..20}; do ./er-$i.out 4 $i > log-$i; done &
