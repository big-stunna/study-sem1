"""Run each practice program on a pty with typed input -> c/runs.json"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import importlib.util, subprocess
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'runs.py')).read().split('R = {}')[0]
src = src.replace("os.path.dirname(os.path.abspath(__file__)), 'c'", "'%s'" % os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c'))
exec(src)
R = {}
R['p2a'] = run('p2a', ['12 45 31'])
R['p2b'] = run('p2b', ['ram reads books'])
R['p3b'] = run('p3b', ['1 2 3 4 5 6 7 8 9', '9 8 7 6 5 4 3 2 1'])
R['p4b'] = run('p4b', ['8'])
R['p7b'] = run('p7b', ['Asha 101 8.6', 'Ravi 102 9.1', 'Meera 103 7.9'])
R['p8a'] = run('p8a', ['4', '10', '20', '30', '40'])
R['p8b'] = run('p8b', ['Asha 85', 'Ravi 92', 'Meera 78'])
for k in ('p4a', 'p5a', 'p5b', 'p6a', 'p6b', 'p7a', 'q1','q3a'):
    R[k] = subprocess.run([os.path.join(C, k)], cwd=C, capture_output=True, text=True).stdout.rstrip('\n')
json.dump(R, open(os.path.join(C, 'runs.json'), 'w'), indent=1)
for k, v in R.items(): print('##', k); print(v)
