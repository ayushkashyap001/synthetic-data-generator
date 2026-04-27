import pandas as pd
import sqlite3

def load_data():
    # read transformed data
    df = pd.read_csv("data/transformed_sales.csv")

    # create/connect database
    conn = sqlite3.connect("sales.db")

    # load into SQL table
    df.to_sql("sales", conn, if_exists="replace", index=False)

    conn.close()

    print("LOAD DONE ✔ Data loaded into SQLite database")


if __name__ == "__main__":
    load_data()