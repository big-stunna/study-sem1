"""Run each C program on a pty with typed input so the transcript looks like a real terminal session."""
import os, pty, subprocess, select, json, re
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c')
def run(prog, inputs):
    m, s = pty.openpty()
    p = subprocess.Popen([os.path.join(C, prog)], stdin=s, stdout=s, stderr=s, cwd=C, close_fds=True); os.close(s)
    buf = ''
    def pump(t=0.4):
        nonlocal buf
        while select.select([m], [], [], t)[0]:
            try: d = os.read(m, 4096)
            except OSError: return
            if not d: return
            buf += d.decode()
    for i in inputs:
        pump(); os.write(m, (i + '\n').encode())
    pump(); p.wait()
    return buf.replace('\r', '').rstrip('\n')
R = {}
R['q2b'] = run('q2b', ['programming'])
R['q3b'] = run('q3b', ['4 8 15 16 23 42 7 9 10 5'])
R['q4b'] = run('q4b', ['1', '2', '5000', '3', '2000', '1', '4'])
R['q7b'] = run('q7b', ['5'])
R['q8b'] = run('q8b', ['Rahul Sharma', '101', 'Computer Science', '2025', '8.75'])
for k in ('q5b', 'q6a', 'q6b', 'q7a', 'q8a'):
    R[k] = subprocess.run([os.path.join(C, k)], cwd=C, capture_output=True, text=True).stdout.rstrip('\n')
json.dump(R, open(os.path.join(C, 'runs.json'), 'w'), indent=1)
for k, v in R.items(): print('##', k); print(v)
