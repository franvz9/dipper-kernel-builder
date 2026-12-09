import sys
path = sys.argv[1]
with open(path) as f:
    lines = f.read().split('\n')
try:
    idx = lines.index('bad_version:')
except ValueError:
    sys.exit('PATCH FAIL: bad_version label not found')
for i in range(idx + 1, len(lines)):
    if lines[i].strip() == 'return 0;':
        lines[i] = lines[i].replace('return 0;', 'return 1;')
        with open(path, 'w') as f:
            f.write('\n'.join(lines))
        print(f'patched kernel/module.c line {i+1}: return 0 -> return 1')
        sys.exit(0)
sys.exit('PATCH FAIL: return 0 not found after bad_version')
