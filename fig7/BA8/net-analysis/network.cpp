#include <iostream>
#include <cstdlib>
#include <vector>
#include <fstream>
#include <algorithm>

using namespace std;

const int N = 10000;
vector<vector<int>> A(N, vector<int>(N, 0));    // adjacency matrix
int   m0      =     4;                          // number of initial nodes
int   m       =     4;                          // number of links of each new node <K> = 2m
int   T       =  N-m0;                          // time steps

void make_adj_mtrx();
void print_adj_mtrx();


int main() {
    make_adj_mtrx();
    print_adj_mtrx();
    return 0;
}


void make_adj_mtrx(){
    // init network
    A[0][1] = 1; A[1][0] = 1;
    A[0][2] = 1; A[2][0] = 1;
    A[0][3] = 1; A[3][0] = 1;

    vector<int> repeated_nodes;
    repeated_nodes.push_back(0);
    repeated_nodes.push_back(0);
    repeated_nodes.push_back(1);
    repeated_nodes.push_back(2);
    repeated_nodes.push_back(3);

    for(int t=0; t<T; ++t){

        int new_node = m0 + t;
        vector<int> selected_nodes;

        while(selected_nodes.size()<m){
            int random_index = rand() % repeated_nodes.size();        
            bool condition = std::find(selected_nodes.begin(), selected_nodes.end(), repeated_nodes[random_index]) != selected_nodes.end();
            if(!condition){
                selected_nodes.push_back(repeated_nodes[random_index]);
            }
        }

        for(int i=0; i<selected_nodes.size(); ++i){
            A[new_node][selected_nodes[i]] = 1;
            A[selected_nodes[i]][new_node] = 1;
            repeated_nodes.push_back(new_node);
            repeated_nodes.push_back(selected_nodes[i]);
        }

    }
}


void print_adj_mtrx(){
    string output_name = "BA8.network";
    ofstream output(output_name, std::ios::binary);
    for(int i=0; i<N; i++){
        for(int j=0; j<N; j++){
            output << A[i][j] << ' ';
        }
    }

    output.close();
}
