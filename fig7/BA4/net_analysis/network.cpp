#include <iostream>
#include <cstdlib>
#include <vector>
#include <fstream>

using namespace std;

const int N = 10000;
vector<vector<int>> A(N, vector<int>(N, 0));    // adjacency matrix
double  k_avr  =    4;                         //4,6  // average degree
double  p      =    k_avr/(float)N;              // probability of connection

void make_adj_mtrx();
void print_adj_mtrx();

int main() {
    make_adj_mtrx();
    print_adj_mtrx();
    return 0;
}

void make_adj_mtrx(){
    for(int i=0; i<N; ++i){
        for(int j=i+1; j<N; ++j){
            if( rand()/(float)RAND_MAX < p ){
                A[i][j] = 1;
                A[j][i] = 1;
            }
            else{
                A[i][j] = 0;
                A[j][i] = 0;
            }
        }
        A[i][i] = 0;
    }
}


void print_adj_mtrx(){
    string output_name = "ER10000.network";
    ofstream output(output_name, std::ios::binary);
    for(int i=0; i<N; i++){
        for(int j=0; j<N; j++){
            output << A[i][j] << ' ';
        }
    }

    output.close();
}
