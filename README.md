# DataSentry – Smart Data Quality Checker

A beginner-friendly Python + Streamlit application that checks CSV datasets for:
- Missing values
- Exact duplicate rows
- Invalid email formats (when an `Email` column exists)
- Ages outside a demo range of 0–120 (when an `Age` column exists)
- Potential numeric outliers using the IQR method

## Run locally

1. Install Python 3.
2. Open this folder in VS Code.
3. In the terminal, run:

   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```

4. Upload a CSV file, or inspect `data/sample_data.csv`.

## Notes

- Email validation checks format only; it does not verify that an inbox exists.
- Outliers are potential unusual values, not necessarily errors.
- The age range is an example rule and should be changed to suit the dataset.
- The first version only removes exact duplicate rows when exporting. Other flagged records are preserved for manual review.
