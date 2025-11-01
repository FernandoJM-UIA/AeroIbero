import csv
import os
from typing import List

# Function to read csv and conver to list
def read_csv_to_list(file_path: str) -> List[str]:
    default_options = ["Humano", "Elfo", "Enano", "Orco", "Duende", "Mago/Bruja", "Centauro", "Fauno", "Mono", "Alado", "Other"]
    try:
        with open(file_path, mode='r', newline='', encoding='utf-8') as file:
            # Create a CSV reader object
            reader = csv.reader(file)

            for row in reader:
                return row
            
            # If the file is empty, return the default list
            print(f"Warning: The file '{file_path}' is empty. Returning default list.")
            return default_options

    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found. Returning default list.")
        return default_options

    except Exception as e:
        print(f"An unexpected error occurred while reading the file: {e}. Returning default list.")
        return default_options
    

def write_list_to_csv(file_path: str, data_list: List[str]):
    """Writes a list of strings as a single row to a CSV file."""
    try:
        with open(file_path, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            # Write the entire list as a single row
            writer.writerow(data_list)
        print(f"Successfully updated CSV file: {file_path}")
    except Exception as e:
        print(f"Error writing to CSV file '{file_path}': {e}")

