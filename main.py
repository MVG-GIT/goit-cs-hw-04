import os

from multiprocessing import freeze_support


from search import *


folder_path = "files"
files = [os.path.join(folder_path, f) for f in os.listdir(folder_path) if f.endswith(".txt")]
keywords = ["Trump", "Epstein"]


#freeze_support()

print("--- потоки")
result_threads = multithreading_search(files, keywords)
print(result_threads)

print("\n--- процеси")
result_processes = multiprocessing_search(files, keywords)
print(result_processes)
