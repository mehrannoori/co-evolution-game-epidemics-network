#include <iostream>
#include <fstream>
#include <vector>
#include <string>

using namespace std;

const int N = 10000;
vector<vector<int>> A(N, vector<int>(N, 0));    // adjacency matrix
string network_file_name = "BA8.network";

void read_adj(vector<vector<int>>& ADJ , string networkName) {
    string input_name = networkName;
    ifstream input(input_name);
    for(int i=0; i<N; i++){
        for(int j=0; j<N; j++){
            input >> ADJ[i][j];
        }
    }
}

void print_adj(vector<vector<int>>& ADJ, string networkName) {
    string output_name = networkName + ".csv";
    ofstream output(output_name);
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            output << ADJ[i][j] << ",";
        }
        output << endl;
    }
}

int main() {
    read_adj(A, network_file_name);
    print_adj(A, network_file_name);

    return 0;
}
