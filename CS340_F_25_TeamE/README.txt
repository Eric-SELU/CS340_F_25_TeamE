Project: CMPS 340 - Sophomore-level project
Structure:
- Input/: contains the provided ariaofsorrow.csv and ariaofsorrow.pkl
- Output/: will contain exported files and graphs (ensured to exist)
- Doc/: place for documentation

How to run:
1) cd /mnt/data/Project_Sophomore
2) python3 main.py

What the code does:
- Reads the CSV and PKL (attempts pandas.read_pickle then falls back to pickle.load)
- Produces histograms, line plots, violin plots, box plots, and scatter plots
  * All scatter plots label X and Y with the CSV column names being compared.
- Performs basic PKL inspections and exports the PKL DataFrame to Output/

Notes:
- Uses pandas, numpy, matplotlib, seaborn (available in the environment)
- Output/graphs folder exists in the package.
