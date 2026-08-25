from __future__ import print_function

import imp
import sys

path = '/code/scripts/test_ninapro_db3-4-6-7.py'

mod = imp.load_source('r01_original_test', path)

mod.config['ninapro-db1'].update(
    num_gesture=52,
    num_subject=27,
    window=20,
    stride=1
)

print("R01_COMPAT_SHIM_APPLIED")
print("ninapro-db1 config =", mod.config['ninapro-db1'])

sys.argv = [
    path,
    '-d', 'ninapro-db1',
    '-c', 'one-fold-intra-subject',
    '--fusion', 'single_no_imu'
]

mod.main()
