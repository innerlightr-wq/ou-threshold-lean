"""Locate the read-only arithmetic dependency used by the Theorem 5.3 pilot.

NTLIB_ROOT must point at a checkout of
    https://github.com/innerlightr-wq/number-theory
The run recorded in docs/quantum-corridors/CONJUGACY-SPIN.md used commit COMMIT below;
lib/ntlib there is byte-identical to BASE, so either works.  Nothing in this directory
writes to that checkout.
"""
import os
import sys

COMMIT = "d840820ed4722ad7599b97370facdd549edb6b97"   # branch docs/attribution-depth-law-split
BASE = "b67d8f2538d9e3c3579ffdc5d4e77bd95e710d04"     # lib/ntlib is byte-identical to this

NT = os.environ.get("NTLIB_ROOT")
if not NT:
    raise SystemExit(
        "set NTLIB_ROOT to a checkout of https://github.com/innerlightr-wq/number-theory\n"
        "  git clone https://github.com/innerlightr-wq/number-theory\n"
        "  git -C number-theory checkout " + COMMIT)
LIB = os.path.join(NT, "lib")
if not os.path.isdir(os.path.join(LIB, "ntlib")):
    raise SystemExit("NTLIB_ROOT=%r has no lib/ntlib; wrong directory?" % NT)
if LIB not in sys.path:
    sys.path.insert(0, LIB)
