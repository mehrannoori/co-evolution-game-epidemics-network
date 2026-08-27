for i in {1..20}; do c++ -O3 -std=c++11 ba.cpp -o ba-$i.out; done

for i in {1..5}; do ./ba-$i.out 3 $i > log-$i; done &

for i in {6..10}; do ./ba-$i.out 3 $i > log-$i; done &

for i in {11..15}; do ./ba-$i.out 3 $i > log-$i; done &

for i in {16..20}; do ./ba-$i.out 3 $i > log-$i; done &
