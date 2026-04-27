import pandas as pd
import random

def extract_data():
    num_records = 5000

    products = ["electronics","clothing","books","shoes","home decor"]
    cities = ["Delhi","Bangalore","Ranchi","Kolkata","Pune"]
    payments = ["UPI","Cash","Card"]

    data = {
        "Order_ID": range(1001, 1001 + num_records),
        "Customer_ID": [random.randint(10000,99999) for _ in range(num_records)],
        "Product_Category": [random.choice(products) for _ in range(num_records)],
        "Quantity": [random.randint(1,5) for _ in range(num_records)],
        "Price": [random.randint(100,5000) for _ in range(num_records)],
        "City": [random.choice(cities) for _ in range(num_records)],
        "Payment_Method": [random.choice(payments) for _ in range(num_records)]
    }

    df = pd.DataFrame(data)

    df.to_csv("data/raw_sales.csv", index=False)

    print("EXTRACT DONE ✔")

    return df


if __name__ == "__main__":
    extract_data()

