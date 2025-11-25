# 📊 Data Cleaning & Tagging Project

## 📁 Project Overview  
This project focuses on **data cleaning, standardization, and automated tagging** for vehicle warranty/repair transactions. It uses a Python-based workflow to preprocess the dataset, generate insights, and export cleaned versions alongside visual reports.

The processing pipeline helps:
- Improve **data quality** and **consistency**
- Generate **tags** for quick classification
- Enable **exploratory analysis** such as trend identification, cost impact, and component failure patterns

---

## 🧠 Key Components

### 1️⃣ Data Tagging (Task 1)  
Controlled fields created:
- `Root Cause`
- `Symptom_Condition`
- `Symptom_Component`
- `Fix_Condition`
- `Fix_Component`

✔️ Used automated **keyword mapping via regex**  
✔️ Manual validation with Excel dropdowns  
✔️ Quality control via **sampling methodology**

Key insights:
- Frequency distribution of causes helps **prioritize corrective actions**
- Identifies whether issues are **repaired repeatedly or root-caused**
- Enables cost-based impact analysis and supplier quality reviews

---

### 2️⃣ Data Cleaning & Automated Tagging (Task 2)

Performed on dataset: `DA - Task 2.xlsx`  
📊 **100 rows × 52 columns**

✔ Removal of duplicates  
✔ Text normalization  
✔ Standardized missing values  
✔ Type conversion (date handling)  
✔ Tag generation based on VIN text-length  
✔ Export of cleaned dataset with visuals

Generated plots:
| Plot | Description |
|------|-------------|
| Tag Distribution | Frequency of generated tags |
| Histogram | Spread of numeric column values |

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Language | Python |
| Libraries | pandas, numpy, matplotlib |
| Outputs | CSV, XLSX, PNG plots |
| Environment | Local / Jupyter / Python IDE |

---

## 📦 Project Structure

```plaintext
├── task2_analysis.py
├── DA - Task 2.xlsx           # Input dataset
├── Cleaned_Tagged_Data.xlsx   # Output dataset (generated)
├── Cleaned_Tagged_Data.csv    # Output file (generated)
├── plots/
│   ├── tag_distribution.png
│   └── <numeric_column>_hist.png
├── Task_1_Report.pdf
└── Task_2_Report.pdf
```

---

## 🚀 Usage Instructions

### 🖥️ Prerequisites
```bash
pip install pandas numpy matplotlib openpyxl
```

### ▶️ Run the Script
```bash
python task2_analysis.py
```

### 🔍 Output Generated
- `Cleaned_Tagged_Data.xlsx` — Cleaned + tagged dataset  
- `Cleaned_Tagged_Data.csv` — CSV export  
- `plots/tag_distribution.png` — Tag frequency chart  
- `<colname>_hist.png` — Numeric distribution plot  

---

## 📌 Script Workflow Summary

```python
1. Load data                  → load_data()
2. Inspect dataset           → basic_inspect()
3. Clean string fields       → clean_text_columns()
4. Remove duplicates         → remove_duplicates()
5. Fix data types            → fix_data_types()
6. Fill missing values       → fill_missing()
7. Generate tags             → generate_tags()
8. Create visualizations     → make_plots()
9. Export cleaned files      → save_outputs()
```

---

## 📈 Potential Improvements
- Enhance tagging logic using NLP & ML models  
- Add custom tagging rules (cost ranges, failure severity)  
- Integrate dashboard (e.g., Power BI / Tableau)  
- Include automated quality scoring & anomaly detection  

---

## 👤 Author  
**Mohsin Khalid Dar**  
🗓 *22-10-2025*

---

## 📎 Reference Files Used
- Task 1 Report – Data Tagging  
- Task 2 Report – Data Cleaning and Tagging  
- `task2_analysis.py` (Python script)  
- Raw dataset: `DA - Task 2.xlsx`

---

## 🏁 Conclusion  
✔ Cleaned & analysis-ready dataset  
✔ Tagging improves traceability and analytical efficiency  
✔ Foundation established for deeper vehicle diagnostics insights

---

📢 *For enhancements or integration suggestions, feel free to raise an issue or connect directly.*

🚗 **Driving better insights through cleaner data!**
