import time
import threading
import multiprocessing

def search_in_files(file_list, keywords, result_dict, lock=None):
    local_result = {word: [] for word in keywords}

    for file_path in file_list:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read().lower()
                for word in keywords:
                    if word.lower() in content:
                        local_result[word].append(file_path)
        except Exception as e:
            print(f"Помилка при обробці {file_path}: {e}")

    # якщо є lock потоків
    if lock:
        with lock:
            for word, files in local_result.items():
                result_dict[word].extend(files)
    else:
        # multiprocessing використовує Queue
        return local_result


def multithreading_search(files, keywords, num_threads=4):
    start_time = time.time()
    threads = []
    result = {word: [] for word in keywords}
    lock = threading.Lock()

    # розділення файлів на частини
    chunk_size = len(files) // num_threads + 1
    for i in range(num_threads):
        part = files[i * chunk_size:(i + 1) * chunk_size]
        t = threading.Thread(target=search_in_files, args=(part, keywords, result, lock))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    elapsed = time.time() - start_time
    print(f"Час виконання (multithreading): {elapsed:.3f} c")
    return result



def multiprocessing_search(files, keywords, num_processes=4):
    start_time = time.time()
    processes = []
    queue = multiprocessing.Queue()
    results = {word: [] for word in keywords}

    # розділення файлів на частини
    chunk_size = len(files) // num_processes + 1
    for i in range(num_processes):
        part = files[i * chunk_size:(i + 1) * chunk_size]
        p = multiprocessing.Process(
            target=lambda q, fl, kw: q.put(search_in_files(fl, kw, None)),
            args=(queue, part, keywords)
        )
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    # збір результатів
    while not queue.empty():
        part_result = queue.get()
        for word, files_found in part_result.items():
            results[word].extend(files_found)

    elapsed = time.time() - start_time
    print(f"Час виконання (multiprocessing): {elapsed:.3f} c")
    return results
