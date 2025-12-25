import pandas as pd
from sqlalchemy import create_engine, types
import urllib

# == Excel file ==
excel_file = "D:/Data Analysis/Banking data analysis/bank_synthetic_20k.xlsx"

# == SQL Server connection ==
params = urllib.parse.quote_plus(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=FARES\\SQL;"
    "DATABASE=BankingDB;"
    "Trusted_Connection=yes;"
)

# SQLAlchemy engine
engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}")

# == Read all sheets ==
sheets = pd.read_excel(excel_file, sheet_name=None)

# == Default VARCHAR size ==
default_varchar_size = 100

# == Loop through sheets and upload with correct types ==
for sheet_name, df in sheets.items():
    table_name = sheet_name.strip().replace(" ", "_")

    # Prepare dtype mapping
    dtype = {}
    for col in df.columns:
        col_clean = col.strip().replace(" ", "_")
        if df[col].dtype == 'object':
            dtype[col] = types.VARCHAR(default_varchar_size)

    # Upload to SQL Server
    df.to_sql(table_name, con=engine, if_exists="replace", index=False, dtype=dtype)

    print(f"✅ Imported sheet '{sheet_name}' as table '{table_name}' with fixed varchar types.")
print("All sheets have been imported successfully.")