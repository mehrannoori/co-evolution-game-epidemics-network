#include <iostream>
#include <cstdlib>
#include <vector>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <string>
#include <algorithm>
#include <chrono>
#include <random>
#include <numeric>
#include <map>

using namespace std;
using namespace std::chrono;

/*************************************************************************/
/*                        Parameters and variables                       */
/*************************************************************************/
const int N    =   10000;      // number of nodes
vector<vector<int>> L(N);
vector<int>    non(N, 0);
vector<vector<int>> A(N, vector<int>(N, 0));    // adjacency matrix
vector<vector<vector<int>>> G(N);


int   I0       =   N *  0.05; // initial infected node
int   C0       =   N *  0.5;
float Mu       =    0.3;      // recovery probability
float alpha_0  =    0.5;      // infection probability 0.7
float alpha_t  =   0.001;      // altruism coefficient
float alpha_r  =   0.001;      // self-interest coefficient

float K_noise  =    0.1;      // noise
float r        =    2.5;      // enhancement factor
float C_i[]    = {0,10};      // cost of infected node 5
float C_g[]    = {0, 1};      // cost of cooperation
float tau      =   0.01;      // probability of performing game

int   mcs_max  =   10*N;      // montecarlo steps
int   ens_max  =      1;
int   l_twin   =  10000;
int   idx_twin =  mcs_max - l_twin;
int   N_step   =      N;
// float i0    =     I0;

vector<int> state   (N, -1);
vector<int> strategy(N, -1);

// Network parameters ------- <k>=2L/N; L=mN; <k>=2m
double  k_avr  =     4;                         //4,6  // average degree
double  p      =   k_avr/(float)N;              // probability of connection


string   ENSEMBLE;
string IDENTIFIER;

// random_device  rd;
/*************************************************************************/



/*************************************************************************/
/*                          Function Declaration                         */
/*************************************************************************/
void   init_state();
void   MCS();
void   PGG(int);
void   SIS(int);
float  set_payoff(int);
bool   W(float, float);

void   time_evolution();
void   X_evolution(string, float&, double, double, double);
void   X_Y_evolution(string, string,
                   float&, double, double, double,
                   float&, double, double, double);
float* count();
void   print_parameters(ofstream&);

void   make_adj_mtrx();
void   read_adj(vector<vector<int>>&, string);
void   make_groups();
void   print_adj_mtrx();
void   make_adj_list(vector<vector<int>>&, vector<vector<int>>&, vector<int>&);
void   print_groups();
void   make_network(string, vector<vector<int>>&, vector<vector<int>>&, vector<int>&, bool);

/*************************************************************************/

vector<vector<float>> count_2();
void   count_degree();
void   X_evolution_k();
vector<int> klist;             // what degrees are exist
vector<int> knon;              // how many node of each degree
vector<int> degree;            // degree of each node
map<int, int> kdict;
int rho_c = 0, rho_d = 1, 
    rho_i = 2, rho_s = 3;
/*************************************************************************/
/*                                  Main                                 */
/*************************************************************************/
int main(int argc, char* argv[]){
    try{
        IDENTIFIER = string(argv[1]);
        ENSEMBLE = string(argv[2]);
    }
    catch(...){
        std::cerr << "No args is given!" << endl;
        return 0;
    }

    srand(time(NULL)+stoi(ENSEMBLE));

    auto time_begin = high_resolution_clock::now();

    make_network("ER8", A, L, non, true);
    count_degree();
    
    //init_state();
    // time_evolution();
    X_evolution_k();
    // X_evolution("r", r, 1, 5, 0.05);
    // X_evolution("a0", alpha_0, 0, 1, 0.01);
    //X_Y_evolution("r", "a0", r, 1, 10, 0.1, alpha_0, 0, 1, 0.01);
   
    auto time_end = high_resolution_clock::now();

    cout << endl 
         << "Finish.\nDuration:\n"
         << duration_cast<minutes>(time_end - time_begin).count() << " min.\n"
         << duration_cast<hours>(time_end - time_begin).count() << " H." << endl;

    return 0;
}
/*************************************************************************/



/*************************************************************************/
/*                               Dynamic                                 */
/*************************************************************************/
void time_evolution(){
    init_state();
    string filename = "t-evol-" + IDENTIFIER + "-ens-" + ENSEMBLE + ".dat"; 
    ofstream output(filename);
    print_parameters(output);

    output << "#time,C,I,Ck2,Ck5,Ck10,Ik2,Ik5,Ik10,Dk2,Dk5,Dk10,Sk2,Sk5,Sk10" << endl;

    // montecarlo steps
    for(int mcs=0; mcs<mcs_max+1; mcs++){
        cout << mcs << endl;
        float* stst = count();
        output << mcs << ',' 
               << stst[0] << ',' << stst[1] << ',' << stst[2] << ','
               << stst[3] << ',' << stst[4] << ',' << stst[5] << ','
               << stst[6] << ',' << stst[7] << ',' << stst[8] << ','
               << stst[9] << ',' << stst[10] << ',' << stst[11] << ','
               << stst[12] << ',' << stst[13] << endl;
        MCS();
    }
    output.close();
}



void X_evolution(string X_name, float& X, double X_begin, double X_end, double dx){
    X = X_begin;
    ofstream output(X_name + "-evol-"  + IDENTIFIER + "-ens-" + ENSEMBLE + ".dat");
    print_parameters(output);
    while (X <= X_end){
        cout << X << endl; // cout for log file
        init_state();
        float avr_density[6] = {0,0,0,0,0,0};
        vector<vector<float>> DENSITY(6, vector<float>(mcs_max, 0));

        for(int mcs=0; mcs<mcs_max; mcs++){
            float* stst = count();
            for(int type=0; type<2; type++){
                DENSITY[type][mcs] = stst[type];
            }
            MCS();
        }

        
        float avg_c = std::accumulate(DENSITY[0].end()-l_twin, DENSITY[0].end(), 0.0) / (float)l_twin;
        float avg_i = std::accumulate(DENSITY[1].end()-l_twin, DENSITY[1].end(), 0.0) / (float)l_twin;
        auto  it    = std::find(DENSITY[1].begin(), DENSITY[1].end(), 0.0);
        int   index;
        float lifetime_i = 0;
        if (it != DENSITY[1].end()){
            index = std::distance(DENSITY[1].begin(), it);
            lifetime_i = index / (float)mcs_max;
        }
        else{
            lifetime_i = 1;
        }


        output  << X << ',' << avg_c << ',' << avg_i << ',' << lifetime_i << endl;

        X += dx;
    }
}


void X_evolution_k(){
    ofstream output("k-evol-"  + IDENTIFIER + "-ens-" + ENSEMBLE + ".dat");
    print_parameters(output);
    output << "degree,avg_rho_c,avg_rho_d,avg_rho_i,avg_rho_s" << endl;

    vector<vector<vector<float>>> kdata(klist.size(), vector<vector<float>>(4, vector<float>(mcs_max, 0)));

    init_state();
    // montecarlo steps
    for(int mcs=0; mcs<mcs_max+1; mcs++){
        cout << mcs << endl;
        vector<vector<float>> ktdata_rho = count_2();
        for(int i=0; i<ktdata_rho.size(); i++){
            for(int j=0; j<ktdata_rho[i].size(); j++){
                kdata[i][j][mcs] = ktdata_rho[i][j];
            }
        }
        MCS();
    }
    for(int i = 0; i < klist.size(); i++) {

        float avg_rho_c = std::accumulate(kdata[i][rho_c].end()-l_twin, kdata[i][rho_c].end(), 0.0) / (float) l_twin;
        float avg_rho_d = std::accumulate(kdata[i][rho_d].end()-l_twin, kdata[i][rho_d].end(), 0.0) / (float) l_twin;
        float avg_rho_i = std::accumulate(kdata[i][rho_i].end()-l_twin, kdata[i][rho_i].end(), 0.0) / (float) l_twin;
        float avg_rho_s = std::accumulate(kdata[i][rho_s].end()-l_twin, kdata[i][rho_s].end(), 0.0) / (float) l_twin;

        output << klist[i] << "," << avg_rho_c << "," << avg_rho_d << "," << avg_rho_i << "," << avg_rho_s << endl;
    }
    output.close();
    
}


void X_Y_evolution(string X_name, string Y_name,
                   float& X, double X_begin, double X_end, double dx,
                   float& Y, double Y_begin, double Y_end, double dy)
{
    Y = Y_begin; // Y-axis
    ofstream output(X_name + '-' + Y_name + "-evol-" + 
                    IDENTIFIER + "-ens-" + ENSEMBLE + ".dat");

    print_parameters(output);

    while(Y <= Y_end){

        cout << Y << endl;
        X = X_begin; // X-axis

        while(X <= X_end){
        
            init_state();
            float avr_density[6] = {0,0,0,0,0,0};
            vector<vector<float>> DENSITY(6, vector<float>(mcs_max, 0));

            for(int mcs=0; mcs<mcs_max; mcs++){
                float* stst = count();
                for(int type=0; type<6; type++){
                    DENSITY[type][mcs] = stst[type];
                }
                MCS();
            }

            for(int mcs=idx_twin; mcs<mcs_max; mcs++){
                for(int type=0; type<6; type++){
                    avr_density[type] += DENSITY[type][mcs];
                }
            }

            for(int type=0; type<6; type++){
                avr_density[type] = avr_density[type] / (float)l_twin;
            }

            output << avr_density[0] << ',' << avr_density[1] << ',' << avr_density[2] << ','
               << avr_density[3] << ',' << avr_density[4] << ',' << avr_density[5] << ";";

            X += dx;
        }

        output << endl;
        Y += dy;
    }
    output.close();
}


float* count(){
    int stst_num[6] = {0,0,0,0,0,0};
    static float stst_density[6] = {0,0,0,0,0,0};
    for(int i=0; i<N; ++i){
        stst_num[0] +=  strategy[i];              //P_c
        stst_num[1] +=  state   [i];              //P_i
        stst_num[2] +=  0; //strategy[i] &&  state[i]; //IC
        stst_num[3] +=  0; //!strategy[i] &&  state[i]; //ID
        stst_num[4] +=  0; //strategy[i] && !state[i]; //SC
        stst_num[5] +=  0; //!strategy[i] && !state[i]; //SD
    }
    for(int i=0; i<6; ++i){
        stst_density[i] = stst_num[i] / (float)N;
    }
    return stst_density;
}


vector<vector<float>> count_2(){
    vector<vector<int>> ktdata(klist.size(), vector<int>(4, 0));

    for(int i = 0; i < N; i++) {
        for (int ki = 0; ki < klist.size(); ki++){
            ktdata[ki][rho_c] +=  strategy[i] && degree[i] == klist[ki];
            ktdata[ki][rho_d] += !strategy[i] && degree[i] == klist[ki];
            ktdata[ki][rho_i] +=  state[i]    && degree[i] == klist[ki];
            ktdata[ki][rho_s] += !state[i]    && degree[i] == klist[ki];
        }
    }

    vector<vector<float>> ktdata_rho(klist.size(), vector<float>(4, 0));
    
    for (int i = 0; i < ktdata.size(); i++) {
        for (int j = 0; j < ktdata[i].size(); j++) {
            ktdata_rho[i][j] =  ktdata[i][j] / (float) knon[i];
        }
    }

    return ktdata_rho;
}

void init_state(){
    for(int i=0; i<C0; ++i){
        strategy[i] = 1;
    }
    for(int i=C0; i<N; ++i){
        strategy[i] = 0;
    }
    unsigned seed = std::chrono::system_clock::now().time_since_epoch().count();
    std::shuffle(strategy.begin(), strategy.end(), default_random_engine(seed));
    
    for(int i=0; i<N; ++i){
        state[i] = 0;
    }
    int RD = 0;
    for(int i=0; i<I0; ++i){
        RD = rand() % N;
        state[RD] = 1;
    }
}
/*************************************************************************/




/*************************************************************************/
/*                       Model Function Definition                       */
/*************************************************************************/
// void MCS(){
//     //N_step elementary step
//     for(int elem=0; elem<N_step; elem++){
//         int X = rand() % N;
//         if(non[X] < 2){ continue; }
//         if( rand()/(float)RAND_MAX < tau){
//             PGG(X);
//         }
//         else{
//             SIS(X);
//         }
//     }
// }

void MCS(){
    // select N nodes uniformly
    unsigned seed = std::chrono::system_clock::now().time_since_epoch().count();
    std::mt19937 generator(seed);
    std::uniform_int_distribution<int> distribution(0, N_step-1); // usage: distribution(generator)
    
    std::vector<int> selected_node(N_step, 0);
    
    for(int i=0; i<N_step; ++i)
        selected_node[i] = distribution(generator);

    // N_step elementary step
    for(int i=0; i<N_step; ++i){
        int X = selected_node[i];

        if( rand()/(float)RAND_MAX < tau){
            if(non[X] > 1){
                PGG(X);
            }
        }
        else{
            SIS(X);
        }
    }
}


void PGG(int X){
    // X -> Ok
    int rnd_y = rand() % (non[X]-1) + 1;
    int Y = L[X][rnd_y];

    float P_x = set_payoff(X);
    float P_y = set_payoff(Y);

    if(W(P_x, P_y)==true){ strategy[X] = strategy[Y]; }
}


float set_payoff(int x){
    float P_x = 0;
    for(int n=0; n < non[x]; n++){
        int Nc = 0;
        for(int m=0; m<non[L[x][n]]; m++){
            Nc += strategy[G[x][n][m]];
        }
        P_x += ((r*Nc*C_g[1]) / (float) non[L[x][n]]) - C_g[strategy[x]] - C_i[state[x]];
    }
    return P_x;
    // return P_x / (float) non[X];
}


bool W(float P_x, float P_y){
    if(rand()/(float)RAND_MAX < (1.0 / ( 1.0 + exp( (P_x-P_y) / K_noise) ))){
          return true;  }
    else{ return false; }
}


void SIS(int X){
    // ----- recovery ----- //
    if(state[X]==1){
        if( rand()/(float)RAND_MAX < Mu){
            state[X] = 0;
        }
    }

    else{
        for(int j=1; j<non[X]; j++){
            if(state[L[X][j]] == 1){

                if(strategy[X]==0){

                    // SD + ID ----a0 ----> ID + ID
                    if(strategy[L[X][j]] == 0){
                        if( rand()/(float)RAND_MAX < alpha_0 ){ state[X] = 1; break; }
                    }

                    // SD + IC ----a0.at----> ID + IC
                    if(strategy[L[X][j]] == 1){
                        if( rand()/(float)RAND_MAX < (alpha_0*alpha_t) ){ state[X] = 1; break; }
                    }
                }

                if(strategy[X]==1){

                    // SC + IC ---a0.ar.at---> IC + IC
                    if(strategy[L[X][j]] == 1){
                        if( rand()/(float)RAND_MAX < (alpha_0*alpha_t*alpha_r) ){ state[X] = 1; break; }
                    }

                    // SC + ID ---a0.ar---> IC + ID
                    if(strategy[L[X][j]] == 0){
                        if( rand()/(float)RAND_MAX < (alpha_0*alpha_r) ){ state[X] = 1; break; }
                    }
                }
            }
        }
    }
}


/*************************************************************************/
/*                                Network                                */
/*************************************************************************/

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


void make_adj_list(vector<vector<int>>& ADJ, vector<vector<int>>& L, vector<int>& non){
    int n = 0;
    for(int i=0; i<N; i++){
        n = 1;
        for(int j=0; j<N; j++){
            if(ADJ[i][j]==1){ n += 1; }
        }
        non[i] = n;
        // L[i] = new int[n];
        L[i] = vector<int>(n);
    }
    
    int nn = 0;
    for(int i=0; i<N; i++){
        L[i][0] = i;
        nn = 1;
        for(int j=0; j<N; j++){
            if(ADJ[i][j]==1){
                L[i][nn] = j;
                nn++;
            }
        }
    }
}


void make_groups(){
    for(int i=0; i<N; i++){
        // G[i] = new int* [non[i]];
        G[i] = vector<vector<int>>(non[i]);
    }

    for(int i=0; i<N; i++){
        for(int n=0; n<non[i]; n++){
            // G[i][n] = new int[non[L[i][n]]];
            G[i][n] = vector<int>(non[L[i][n]]);
        }
    }

    for(int i=0; i<N; i++){
        for(int n=0; n<non[i]; n++){
            for(int m=0; m<non[L[i][n]]; m++){
                G[i][n][m] = L[L[i][n]][m];
            }
        }
    }
}


void count_degree() {
    cout << "count degree running..." << endl;
    degree = non;
    for (int i = 0; i < N; i++) degree[i] -= 1;
    klist = degree;
    std::sort(klist.begin(), klist.end());
    auto last = std::unique(klist.begin(), klist.end());
    klist.erase(last, klist.end());
    knon = vector<int>(klist.size(), 0);

    for (int i = 0; i < klist.size(); i++) {
        kdict[klist[i]] = i;
    }

    for (int i = 0; i < N; i++){
        knon[kdict[degree[i]]]++;
    }

    // test:
    // for (int i = 0; i < klist.size(); i++){
    //     cout << klist[i] << ", " << knon[i] << endl;
    // }
}


void print_adj_mtrx(){
    string output_name = "adj_" + IDENTIFIER + "_" + to_string(N) + ".b";
    ofstream output(output_name, std::ios::binary);
    for(int i=0; i<N; i++){
        for(int j=0; j<N; j++){
            output << A[i][j] << ',';
        }
        output << endl;
    }

    output.close();
}


void print_adj_list(){
    string output_name = "adj_list_" + IDENTIFIER + "_" + to_string(N) + ".b";
    ofstream output(output_name);
    for(int i=0; i<N; ++i){
        for(int j=0; j<non[i]; ++j){
            output << L[i][j] << ",";
        }
        output << endl;
    }
    output.close();
}


void print_groups(){
    string output_name = "groups_" + IDENTIFIER + "_" + to_string(N) + ".b";
    ofstream output(output_name);
    for(int i=0; i<N; ++i){
        output << i << ":" << endl;
        for(int n=0; n<non[i]; ++n){
            for(int m=0; m<non[L[i][n]]; ++m){
                output << G[i][n][m] << ", ";
            }
            output << endl;
        }
        output << endl;
    }
}


void read_adj(vector<vector<int>>& ADJ , string networkName){
    string input_name = networkName + ".network";
    ifstream input(input_name);
    for(int i=0; i<N; i++){
        for(int j=0; j<N; j++){
            input >> ADJ[i][j];
        }
    }
}


void make_network(string networkName, vector<vector<int>>& ADJ, vector<vector<int>>& L, vector<int>& non, bool make_group){
    ifstream networkFile;
    networkFile.open(networkName + ".network");
    if(networkFile){
        read_adj(ADJ, networkName);
        make_adj_list(ADJ, L, non);
        if(make_group){
            make_groups();
        }
    }
    else{
        cerr << "can not find network!" << endl;
        exit(0);
    }

}


/*************************************************************************/
/*************************************************************************/
void print_parameters(ofstream& output){
    output << "#--------------------------------------#" << endl
           << "#" << setw(15) << right << "N:"         << setw(10) << N        << endl 
           << "#" << setw(15) << right << "I0:"        << setw(10) << I0       << endl
           << "#" << setw(15) << right << "C0:"        << setw(10) << C0       << endl
           << "#" << setw(15) << right << "Mu:"        << setw(10) << Mu       << endl
           << "#" << setw(15) << right << "alpha_0:"   << setw(10) << alpha_0  << endl
           << "#" << setw(15) << right << "alpha_t:"   << setw(10) << alpha_t  << endl
           << "#" << setw(15) << right << "alpha_r:"   << setw(10) << alpha_r  << endl
           << "#" << setw(15) << right << "r:"         << setw(10) << r        << endl
           << "#" << setw(15) << right << "k_noise:"   << setw(10) << K_noise  << endl
           << "#" << setw(15) << right << "Ci:"        << setw(10) << C_i[1]   << endl
           << "#" << setw(15) << right << "Cg:"        << setw(10) << C_g[1]   << endl
           << "#" << setw(15) << right << "tau:"       << setw(10) << tau      << endl
           << "#" << setw(15) << right << "mcs_max:"   << setw(10) << mcs_max  << endl
           << "#" << setw(15) << right << "ens_max:"   << setw(10) << ens_max  << endl
           << "#" << setw(15) << right << "l_twin:"    << setw(10) << l_twin   << endl
           << "#" << setw(15) << right << "idx_twin:"  << setw(10) << idx_twin << endl
           << "#" << setw(15) << right << "N_step:"    << setw(10) << N_step   << endl
           << "#" << setw(15) << right << "<K>:"       << setw(10) << k_avr    << endl
           << "#" << setw(15) << right << "p:"         << setw(10) << p        << endl;
    output << "#--------------------------------------#" << endl;
}


// void X_evolution(string X_name, float& X, double X_begin, double X_end, double dx){
//     X = X_begin;
//     ofstream output_c (X_name + "-evol-c-"  + IDENTIFIER + "-ens-" + ENSEMBLE + ".txt");
//     ofstream output_i (X_name + "-evol-i-"  + IDENTIFIER + "-ens-" + ENSEMBLE + ".txt");
//     ofstream output_ic(X_name + "-evol-ic-" + IDENTIFIER + "-ens-" + ENSEMBLE + ".txt");
//     ofstream output_id(X_name + "-evol-id-" + IDENTIFIER + "-ens-" + ENSEMBLE + ".txt");
//     ofstream output_sc(X_name + "-evol-sc-" + IDENTIFIER + "-ens-" + ENSEMBLE + ".txt");
//     ofstream output_sd(X_name + "-evol-sd-" + IDENTIFIER + "-ens-" + ENSEMBLE + ".txt");
//     print_parameters(output_c);
//     print_parameters(output_i);
//     print_parameters(output_ic);
//     print_parameters(output_id);
//     print_parameters(output_sc);
//     print_parameters(output_sd);

//     while (X <= X_end){
//         cout << X << endl; // cout for log file
//         init_state();
//         float avr_density[6] = {0,0,0,0,0,0};
//         vector<vector<float>> DENSITY(6, vector<float>(mcs_max, 0));

//         for(int mcs=0; mcs<mcs_max; mcs++){
//             float* stst = count();
//             for(int type=0; type<6; type++){
//                 DENSITY[type][mcs] = stst[type];
//             }
//             MCS();
//         }

//         /******************************************************************
//         for(int mcs=idx_twin; mcs<mcs_max; mcs++){
//             for(int type=0; type<6; type++){
//                 avr_density[type] += DENSITY[type][mcs];
//             }
//         }

//         for(int type=0; type<6; type++){
//             avr_density[type] = avr_density[type] / (float)l_twin;
//         }

//         output << X << ',' 
//                << avr_density[0] << ',' << avr_density[1] << ',' << avr_density[2] << ','
//                << avr_density[3] << ',' << avr_density[4] << ',' << avr_density[5] << endl;
//         ********************************************************************/

//         output_c  << X << ',';
//         output_i  << X << ',';
//         output_ic << X << ',';
//         output_id << X << ',';
//         output_sc << X << ',';
//         output_sd << X << ',';
//         for(int mcs=0; mcs<mcs_max; ++mcs){
//             output_c << DENSITY[0][mcs] << ',';
//             output_i << DENSITY[1][mcs] << ',';
//             output_ic << DENSITY[2][mcs] << ',';
//             output_id << DENSITY[3][mcs] << ',';
//             output_sc << DENSITY[4][mcs] << ',';
//             output_sd << DENSITY[5][mcs] << ',';
            
//         }
//         output_c << endl;
//         output_i << endl;
//         output_ic << endl;
//         output_id << endl;
//         output_sc << endl;
//         output_sd << endl;

//         X += dx;
//     }
// }
