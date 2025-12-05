from module_tmp import CSVManager, PKLManager
import os

def main():
    from config import CONFIG
    os.makedirs(CONFIG['output_folder'], exist_ok=True)
    os.makedirs(CONFIG['graphs_folder'], exist_ok=True)

    csvm = CSVManager()
    if csvm.df.empty:
        pass
    else:
        csvm.hist_and_line(csvm.df)
        csvm.violin_and_box()
        csvm.scatter_pairs(csvm.df)

        first_col = csvm.df.columns[0]
        sample_vals = csvm.df[first_col].dropna().unique()[:3].tolist()
        q = csvm.query_boolean(first_col, sample_vals)

    pklm = PKLManager()
    if pklm.df.empty:
        pass
    else:
        cols = list(pklm.df.columns)[:2]
        if len(cols) >= 2:
           pass
        pklm.export_df()

    print("\nAll graphs saved into the Output/graphs folder.")

if __name__ == '__main__':
    main()
