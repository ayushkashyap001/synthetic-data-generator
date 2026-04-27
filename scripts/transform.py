import pandas as pd

def transform_data():
    # load raw data
    df = pd.read_csv("data/raw_sales.csv")

    # create new feature
    df["Total_Sales"] = df["Quantity"] * df["Price"]

    # add missing values (real-world dirty data)
    df.loc[10:20, "Price"] = None

    # add duplicate rows
    df = pd.concat([df, df.iloc[0:3]], ignore_index=True)

    # add anomaly
    df.loc[50, "Quantity"] = 500

    # save transformed data
    df.to_csv("data/transformed_sales.csv", index=False)

    print("TRANSFORM DONE ✔")

    return df


if __name__ == "__main__":
    transform_data()