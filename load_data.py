import pandas as pd

def load_dataset():
    file_path = "dataset/college_faq.csv"

    # Load CSV file
    df = pd.read_csv(file_path)

    # Remove missing values
    df = df.dropna()

    # Remove duplicate records
    df = df.drop_duplicates()

    # Convert data into strings
    df["question"] = df["question"].astype(str)
    df["answer"] = df["answer"].astype(str)

    return df


if __name__ == "__main__":
    data = load_dataset()

    print("Dataset loaded successfully!")
    print(data)

    print("\nTotal records:", len(data))