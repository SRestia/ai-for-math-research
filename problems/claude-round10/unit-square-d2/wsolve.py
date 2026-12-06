import sys, time, numpy as np
from sls import walksat
tag = sys.argv[1]; flips = int(float(sys.argv[2])); noise = float(sys.argv[3]); seed = int(sys.argv[4])
E = np.load('cnf/%s.squares.npy' % tag); n = int(E.max()) + 1
t = time.time(); best, col = walksat(n, E, maxflips=flips, noise=noise, seed=seed, tries=1)
line = 'walksat %s n=%d m=%d flips=%g noise=%.2f seed=%d: %s best=%d %.0fs' % (tag, n, len(E), flips, noise, seed, 'SAT' if best == 0 else 'no solution', best, time.time() - t)
print(line); open('families.log', 'a', encoding='utf-8').write(time.strftime('%H:%M:%S ') + line + '\n')
if best == 0: np.save('cnf/%s.colouring.npy' % tag, col)
