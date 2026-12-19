import subprocess, sys, threading

def stream(i):
    p = subprocess.Popen(
        [sys.executable, "-u", "program.py", str(i)],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1
    )
    for line in p.stdout:          # yields each line as it's printed
        print(f"got from {i}: {line.strip()}")
    p.wait()

threads = [threading.Thread(target=stream, args=(i,)) for i in range(5)]
for t in threads: t.start()
for t in threads: t.join()
