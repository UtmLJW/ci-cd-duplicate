import sys
import os

# file path construct
# https://stackoverflow.com/questions/21005822/what-does-os-path-abspathos-path-joinos-path-dirname-file-os-path-pardir
(sys.path.insert(0, 
                 os.path.abspath(
                     os.path.join(
                         os.path.dirname(__file__), '../src'))))
# sys.path.insert(0, os.path.abspath(os.path.join(
#     os.path.dirname("__file__"), '../src'))) # '../src' points up to project root, and then select 'src' folder.

from main import load_and_process_data

def test_no_duplicates():
    df = load_and_process_data("data/dataset.csv", "data/test_processed_dataset.csv")
    assert df.duplicated().sum() == 0, "Duplicate rows were not fully removed"
