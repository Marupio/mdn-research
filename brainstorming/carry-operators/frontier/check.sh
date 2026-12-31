#!/usr/bin/env bash
# Run from anywhere. --full adds a second slab sweep, --native and --page use local dependencies.
set -euo pipefail
cd "$(dirname "$0")"
root="$(realpath ../../..)"
out="$root/build/carry-operators"
mkdir -p "$out"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
compile() {
    c++ -O3 -std=c++17 -Wall -Wextra "$1.cpp" -o "$out/$1"
}
echo 'Replaying the original four-counter calculation'
(cd .. && python3 four.py && python3 attack.py) | diff -u baseline.txt -
echo 'Checking packet sizes and reaches'
python3 packets.py | diff -u packets.txt -
(python3 front.py && python3 audit_four.py) | diff -u front.txt -
compile audit_eight
"$out/audit_eight"
(python3 six.py 6 24 && python3 audit_six.py) | diff -u six.txt -
python3 certificates.py
python3 circuits.py | diff -u circuits.txt -
python3 budget.py | diff -u budget.txt -
python3 extension.py | diff -u extension.txt -
echo 'Checking conservation, barriers, transfers and recoding'
python3 rules.py | diff -u costs.txt -
python3 stress.py | diff -u stress.txt -
python3 transfer.py | diff -u transfer.txt -
python3 stack.py | diff -u stack.txt -
python3 translate.py | diff -u <(grep -v 'native ordinary' translation.txt) -
echo 'Checking finished heat scores'
compile scaling
"$out/scaling" | diff -u scaling.txt -
python3 errors.py | diff -u errors.txt -
"$out/scaling" --matched | diff -u matched.txt -
python3 errors.py --matched | diff -u comparison.txt -
"$out/scaling" --one-row | diff -u one-row.txt -
python3 errors.py --one-row | diff -u single.txt -
python3 prefix.py | diff -u <(grep -v 'native ordinary' prefix.txt) -
echo 'Checking the 12-counter front'
python3 planes.py
compile slab
"$out/slab" 6 | diff -u planes.txt -
python3 horizon.py
for option in "$@"; do
    case "$option" in
        --full)
            echo 'Replaying the second C++ sweep'
            compile audit_slab
            "$out/audit_slab" | diff -u planes.txt -
            ;;
        --native)
            echo 'Comparing with the existing Mdn2d build'
            lib="$root/build/qt-foundations/lib"
            c++ -std=c++17 -O2 -I"$root/library/include" native.cpp -L"$lib" \
                -Wl,-rpath,"$lib" -lmdn -o "$out/translate"
            python3 translate.py "$out/translate" | diff -u translation.txt -
            python3 prefix.py "$out/translate" | diff -u prefix.txt -
            ;;
        --page)
            echo 'Checking the local checkerboard page'
            page="$PWD/page.cjs"
            (cd "$out" && node "$page")
            ;;
        *) echo "Unknown option $option" >&2; exit 2 ;;
    esac
done
echo 'All requested checks passed'
