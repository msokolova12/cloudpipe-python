"""CloudPipe Python plugin: run a Python script as a job step.

CloudPipe calls:  plugin.py <event.json>
Exit 0 = ok, non-zero = failed. The event JSON is the
standard CloudPipe event (pipeline/job/state/url).
"""
import json
import subprocess
import sys
import os


def main():
    event = json.loads(sys.argv[1]) if len(sys.argv) > 1 \
        else {}
    script = os.environ.get("CLOUDPIPE_SCRIPT")
    if event.get("state") != "started" or not script:
        # We only act on the first event of a job.
        return 0
# 2021: plain subprocess, no venv magic — CloudPipe
# already runs jobs in its own container.
    r = subprocess.run([sys.executable, script],
                       capture_output=True, text=True)
    sys.stdout.write(r.stdout)
    sys.stderr.write(r.stderr)
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
