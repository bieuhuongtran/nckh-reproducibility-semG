from __future__ import print_function

import os

SOURCE = os.path.expanduser(
    "~/nckh_artifacts/R02_2SRNN/model-dbb.py"
)

OLD = "baseDrive = '/home/istvan/capgMyo/'"
NEW_PATH = os.path.expanduser(
    "~/nckh_reproducibility/work/R02/capgMyo/"
)
NEW = "baseDrive = {!r}".format(NEW_PATH)

with open(SOURCE, "r") as f:
    code = f.read()

count = code.count(OLD)

print("[R02_PATH_REDIRECT] replacements =", count)
print("[R02_PATH_REDIRECT] from = /home/istvan/capgMyo/")
print("[R02_PATH_REDIRECT] to   =", NEW_PATH)

if count != 1:
    raise RuntimeError(
        "Expected exactly one baseDrive literal, found {}".format(count)
    )

code = code.replace(OLD, NEW, 1)

namespace = {
    "__name__": "__main__",
    "__file__": SOURCE,
}

exec(compile(code, SOURCE, "exec"), namespace, namespace)
