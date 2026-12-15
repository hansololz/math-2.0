"""One fresh offline Ollama review with inherited Windows processor affinity.
Run from the project root under affinity mask 3. No external model requests.
"""
import ctypes
from datetime import datetime, timezone
import json
import os
import shutil
import socket
import subprocess
import sys
import time
import urllib.request


def review(prompt, budget):
    if sys.platform != 'win32':
        raise RuntimeError('Windows affinity check required')
    k = ctypes.windll.kernel32
    mask = ctypes.c_size_t()
    system = ctypes.c_size_t()
    if not k.GetProcessAffinityMask(ctypes.c_void_p(-1), ctypes.byref(mask), ctypes.byref(system)):
        raise ctypes.WinError()
    if mask.value.bit_count() > 2 or system.value.bit_count() < 8:
        raise RuntimeError('Use at most two CPUs on this PC')
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        address = '127.0.0.1:' + str(sock.getsockname()[1])
    url = 'http://' + address
    env = dict(os.environ, OLLAMA_HOST=address, OLLAMA_NO_CLOUD='1',
               OLLAMA_NUM_PARALLEL='1', OLLAMA_KEEP_ALIVE='0')
    # A separate server and runner inherit the same affinity as this Python.
    # Never change settings on the desktop service.
    start = time.monotonic()
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with open('.local/bf-dec14/ollama.log', 'wb') as log:
        proc = subprocess.Popen([shutil.which('ollama'), 'serve'], env=env,
                                creationflags=subprocess.CREATE_NO_WINDOW,
                                stdout=log, stderr=log)
        try:
            for _ in range(40):
                if proc.poll() is not None:
                    raise RuntimeError('Local service exited')
                try:
                    with opener.open(url + '/api/tags', timeout=2) as response:
                        tags = json.load(response)
                    break
                except OSError:
                    time.sleep(.25)
            else:
                raise RuntimeError('Local service unavailable')
            if not any(t['name'] == 'gpt-oss:20b' for t in tags['models']):
                raise RuntimeError('Missing local model')
            body = dict(model='gpt-oss:20b', prompt=prompt, think='high', stream=False,
                        keep_alive=0, options=dict(num_thread=2, num_ctx=16384,
                                                  num_predict=14000, temperature=float(os.getenv('BF_REVIEW_TEMP','0'))))
            print('Offline server PID', proc.pid, 'mask', mask.value, flush=True)
            req = urllib.request.Request(url+'/api/generate', json.dumps(body).encode(),
                                         headers={'Content-Type':'application/json'})
            with opener.open(req, timeout=budget-15) as response:
                reply = json.load(response)
            print('Review', reply.get('done_reason'), reply.get('eval_count'), 'tokens',
                  round(time.monotonic()-start, 1), 'seconds')
            print(reply.get('response', '').encode('ascii','backslashreplace').decode('ascii'))
            if not reply.get('done') or not reply.get('response'):
                raise RuntimeError('No completed response')
        finally:
            if proc.poll() is None:
                proc.terminate()
                proc.wait(timeout=10)


if __name__ == '__main__':
    until = datetime.fromisoformat(sys.argv[1])
    budget = min(450, int((until-datetime.now(timezone.utc)).total_seconds())-120)
    if budget < 45:
        raise RuntimeError('Insufficient time for a fresh review')
    review(sys.stdin.read(), budget)
