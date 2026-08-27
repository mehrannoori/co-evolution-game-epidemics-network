## 1. Network Generation

Three types of networks are used in this project:

### 1.1 Scale-Free and Random Networks

* **Barabási–Albert (BA) scale-free networks** and **Erdős–Rényi (ER) random networks** are generated using codes located in the `network-generators/` folder.
* These generators produce **adjacency matrices** saved as `.network` text files.
* The generated adjacency matrix files must be placed **alongside the main C++ codes**:

  * `er.cpp` for Erdős–Rényi networks
  * `ba.cpp` for Barabási–Albert networks
* Networks are generated with **different average degrees**, depending on the parameters used in the generator scripts.

### 1.2 Square Lattice Network

* The **square lattice network** is generated internally within the code:

  * `sq.cpp`
* No external adjacency matrix file is required for this network type.

---

## 2. Main C++ Simulation Codes

### 2.1 Compilation

Each network type has its own C++ source file. Compile them separately using:

```bash
c++ -O3 -std=c++11 sq.cpp -o sq.out
c++ -O3 -std=c++11 er.cpp -o er.out
c++ -O3 -std=c++11 ba.cpp -o ba.out
```

### 2.2 Running the Simulations

* Each executable requires **two command-line arguments**:

  1. An **identifier** (e.g., network or parameter ID)
  2. The **ensemble number**

Example:

```bash
./sq.out 1 1
```

* Each execution corresponds to **one independent ensemble run**.

### 2.3 Output Files and Averaging

* After running the simulations, each ensemble produces a `.dat` or `.data` file.
* The script `avg.py` is used to:

  * Read all ensemble output files
  * Average the results over ensembles
  * Generate a final file named `output.txt`

---

## 3. Plotting

* Python plotting scripts are provided to:

  * Read the averaged output files (e.g., `output.txt`)
  * Generate plots of the simulation results
* These scripts automate visualization and can be customized for different parameters or network types.

---

## Workflow Summary

1. Generate networks (if required) and place adjacency matrices next to the main C++ codes.
2. Compile the desired C++ program.
3. Run the program multiple times to create ensemble data.
4. Use `avg.py` to average ensemble results.
5. Run the plotting scripts to visualize the final output.
