import os
import pickle
import itertools
import logging

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from config import CONFIG

os.makedirs(CONFIG["output_folder"], exist_ok=True)
os.makedirs(CONFIG["graphs_folder"], exist_ok=True)

logging.basicConfig(filename=CONFIG["log_file"],
                    level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")

class VisualizerParent:
    def __init__(self, config=None):
        self.config = CONFIG if config is None else config

    def hist_and_line(self, df):
        num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        pairs = list(itertools.combinations(num_cols, 2))
        for col in num_cols:
            try:
                # Histogram
                plt.figure()
                plt.hist(df[col].dropna())
                plt.xlabel(col) 
                plt.ylabel("Frequency")
                plt.title(f"Histogram of {col}")
                plt.tight_layout()
                plt.savefig(os.path.join(self.config["graphs_folder"], f"hist_{col}.png"))
                plt.close()
            except Exception as e:
                logging.exception(f"Failed to plot {col}: {e}")
                
        for a, b in pairs:
            try:
                # Line plot
                plt.figure()
                plt.plot(df[a], df[b], marker='o', linestyle='-')
                plt.xlabel(a)
                plt.ylabel(b)
                plt.title(f"Line plot of {b} vs {a}")
                plt.tight_layout()
                plt.savefig(os.path.join(self.config["graphs_folder"], f"line_{a}.png"))
                plt.close()
                logging.info(f"Created hist & line for {a}")
            except Exception as e:
                logging.exception(f"Failed to plot {a} vs {b}: {e}")

    def scatter_pairs(self, df):
        num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        pairs = list(itertools.combinations(num_cols, 2))
        for a, b in pairs:
            try:
                plt.figure()
                plt.scatter(df[a], df[b])
                plt.xlabel(a)
                plt.ylabel(b)
                plt.title(f"Scatter: {a} vs {b}")
                plt.tight_layout()
                fname = f"scatter_{a}_vs_{b}.png"
                plt.savefig(os.path.join(self.config["graphs_folder"], fname))
                plt.close()
                logging.info(f"Created scatter {a} vs {b}")
            except Exception as e:
                logging.exception(f"Failed scatter {a} vs {b}: {e}")


class CSVManager(VisualizerParent):
    def __init__(self, csv_path=None):
        super().__init__()
        self.csv_path = csv_path or CONFIG["csv_path"]
        self.df = self.read_csv()

    def read_csv(self):
        try:
            df = pd.read_csv(self.csv_path)
            logging.info(f"Loaded CSV: {self.csv_path} (rows={len(df)})")
            return df
        except Exception as e:
            logging.exception(f"Error reading CSV {self.csv_path}: {e}")
            return pd.DataFrame()

    def violin_and_box(self):
        num_cols = self.df.select_dtypes(include=[np.number]).columns.tolist()
        for col in num_cols:
            try:
                plt.figure()
                sns.violinplot(y=self.df[col].dropna())
                plt.ylabel(col)
                plt.title(f"Violin plot of {col}")
                plt.tight_layout()
                plt.savefig(os.path.join(self.config["graphs_folder"], f"violin_{col}.png"))
                plt.close()

                plt.figure()
                sns.boxplot(y=self.df[col].dropna())
                plt.ylabel(col)
                plt.title(f"Box plot of {col}")
                plt.tight_layout()
                plt.savefig(os.path.join(self.config["graphs_folder"], f"box_{col}.png"))
                plt.close()
                logging.info(f"Created violin & box for {col}")
            except Exception as e:
                logging.exception(f"Failed violin/box for {col}: {e}")

    def query_boolean(self, column, values):
        
        try:
            return self.df[self.df[column].isin(values)]
        except Exception as e:
            logging.exception(f"Query failed: {e}")
            return pd.DataFrame()


class PKLManager:
    
    def __init__(self, pkl_path=None):
        self.pkl_path = pkl_path or CONFIG["pkl_path"]
        self.df = self.read_pkl()

    def read_pkl(self):
        try:
            df = pd.read_pickle(self.pkl_path)
            logging.info(f"Loaded PKL via pandas.read_pickle: rows={{len(df)}}" )
            return df
        except Exception as e1:
            logging.info(f"pandas.read_pickle failed: {{e1}}. Trying pickle.load fallback.")
            try:
                with open(self.pkl_path, 'rb') as f:
                    obj = pickle.load(f)
                if isinstance(obj, pd.DataFrame):
                    return obj
                else:
                    try:
                        return pd.DataFrame(obj)
                    except Exception:
                        return pd.DataFrame({{'value': [obj]}})
            except Exception as e2:
                logging.exception(f"Failed to read PKL: {{e2}}. Returning empty DataFrame.")
                return pd.DataFrame()

    def joint_counts(self, col1, col2):
        try:
            return pd.crosstab(self.df[col1], self.df[col2])
        except Exception as e:
            logging.exception(f"joint_counts failed: {e}")
            return pd.DataFrame()

    def basic_vector_ops(self, x1, y1, x2, y2):
        v = np.array([x2 - x1, y2 - y1], dtype=float)
        norm = np.linalg.norm(v)
        unit = v / norm if norm != 0 else np.array([0.0, 0.0])
        return {{'position': v.tolist(), 'unit': unit.tolist(), 'norm': float(norm)}}

    def export_df(self, out_prefix='exported'):
        try:
            csv_out = os.path.join(CONFIG['output_folder'], f"{out_prefix}.csv")
            pkl_out = os.path.join(CONFIG['output_folder'], f"{out_prefix}.pkl")
            self.df.to_csv(csv_out, index=False)
            with open(pkl_out, 'wb') as f:
                pickle.dump(self.df, f)
            logging.info(f"Exported PKL DataFrame to {{csv_out}} and {{pkl_out}}" )
        except Exception as e:
            logging.exception(f"Export failed: {e}")
