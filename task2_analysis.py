# task2_analysis.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

INPUT_FILE = "DA - Task 2..xlsx"    
OUTPUT_CSV = "Cleaned_Tagged_Data.csv"
OUTPUT_XLSX = "Cleaned_Tagged_Data.xlsx"
REPORT_PLOTS_DIR = "plots"
os.makedirs(REPORT_PLOTS_DIR, exist_ok=True)
 
 
def load_data(path):
    print("Loading:", path)
    # try reading first sheet
    df = pd.read_excel(path)
    return df

def basic_inspect(df):
    print("\n=== BASIC INSPECTION ===")
    print("Rows,Cols:", df.shape)
    print("\nColumn names and types:")
    print(df.dtypes)
    print("\nFirst 5 rows:")
    print(df.head().to_string(index=False))
    print("\nMissing values per column:")
    print(df.isna().sum())

def clean_text_columns(df):
    # Trim whitespace and normalize empty strings
    for col in df.select_dtypes(include='object').columns:
        df[col] = df[col].astype(str).apply(lambda x: x.strip() if x not in [None, "nan", "None"] else x)
        df[col] = df[col].replace({"": np.nan, "nan": np.nan, "None": np.nan})
    return df

def remove_duplicates(df):
    before = df.shape[0]
    df = df.drop_duplicates()
    after = df.shape[0]
    print(f"Removed duplicates: {before-after}")
    return df

def fix_data_types(df):
     
    for col in df.columns:
        
        if df[col].dropna().apply(lambda x: isinstance(x, (int, float))).mean() > 0.5:
            continue
        if "date" in col.lower():
            try:
                df[col] = pd.to_datetime(df[col], errors='coerce')
                print(f"Converted to datetime: {col}")
            except Exception:
                pass
    return df

def fill_missing(df):
    for col in df.columns:
        if df[col].dtype == "object" or pd.api.types.is_string_dtype(df[col]):
            df[col] = df[col].fillna("Unknown")
        elif pd.api.types.is_numeric_dtype(df[col]):
            median = df[col].median()
            df[col] = df[col].fillna(median)
        else:
            df[col] = df[col].fillna(df[col].mode().iloc[0] if not df[col].mode().empty else df[col])
    return df

def generate_tags(df):
    if "Score" in df.columns and pd.api.types.is_numeric_dtype(df["Score"]):
        def tag_from_score(x):
            if x >= 80:
                return "High"
            elif x >= 50:
                return "Medium"
            else:
                return "Low"
        df["Tag"] = df["Score"].apply(tag_from_score)
        print("Generated tags using column 'Score'.")
    else:
        text_cols = df.select_dtypes(include='object').columns.tolist()
        if text_cols:
            c = text_cols[0]
            df["Tag"] = df[c].apply(lambda x: "Empty" if x in [None, "Unknown"] else ("LongText" if len(str(x))>50 else "ShortText"))
            print(f"Generated tags using text column '{c}'.")
        else:
            df["Tag"] = "Untagged"
            print("No suitable column found to generate tags. Created default 'Untagged'.")
    return df

def make_plots(df):
    if "Tag" in df.columns:
        counts = df["Tag"].value_counts()
        plt.figure()
        counts.plot(kind="bar")
        plt.title("Tag Distribution")
        plt.ylabel("Count")
        plt.tight_layout()
        p1 = os.path.join(REPORT_PLOTS_DIR, "tag_distribution.png")
        plt.savefig(p1)
        print("Saved plot:", p1)
        plt.close()

    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    if num_cols:
        plt.figure()
        df[num_cols[0]].hist(bins=15)
        plt.title(f"Distribution of {num_cols[0]}")
        plt.xlabel(num_cols[0])
        plt.ylabel("Count")
        plt.tight_layout()
        p2 = os.path.join(REPORT_PLOTS_DIR, f"{num_cols[0]}_hist.png")
        plt.savefig(p2)
        print("Saved plot:", p2)
        plt.close()

def save_outputs(df):
    df.to_csv(OUTPUT_CSV, index=False)
    df.to_excel(OUTPUT_XLSX, index=False)
    print("Saved cleaned CSV and Excel.")

def main():
    df = load_data(INPUT_FILE)
    basic_inspect(df)
    df = clean_text_columns(df)
    df = remove_duplicates(df)
    df = fix_data_types(df)
    df = fill_missing(df)
    df = generate_tags(df)
    make_plots(df)
    save_outputs(df)
    print("\nAll done. Check the files in this folder and the 'plots' folder.")

if __name__ == "__main__":
    main()
