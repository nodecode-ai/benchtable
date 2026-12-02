import subprocess, sys, re

pdf = sys.argv[1]
txt = subprocess.check_output(["pdftotext", "-layout", pdf, "-"], text=True)
norm = re.sub(r'[ \t]+', ' ', txt)

checks = [
    ("T01 sample mean+sd", r"T01:\s*20\.0\s*±\s*10\.0"),
    ("T02 pop sd 8.16", r"T02:\s*20\.00\s*±\s*8\.16"),
    ("T03 multi-seed 4 vals", r"T03:\s*83\.5%\s*±\s*3\.3"),
    ("T04 minmax", r"T04:\s*83\.5\s*\[79\.6,\s*86\.9\]"),
    ("T05 show=n", r"T05:\s*83\.5\s*±\s*3\.3\s*\(n=4\)"),
    ("T06 single seed n=1", r"T06:\s*42\.50\s*\nT07:"),
    ("T07 empty -> na", r"T07:\s*[–-]+\s*\nT08:"),
    ("T08 mean/sd helpers", r"T08:\s*2\.50\s*/\s*1\.29"),
    ("T09 paren minmax", r"T09:\s*7\.0\s*\(5\.0,\s*9\.0\)"),
    ("T10 deltas & -0.0 norm", r"T10:\s*\+7\.3\s*;\s*[−-]1\.4\s*;\s*0\s*;\s*0\.0\s*;\s*[−-]41\.0%"),
    ("T11 diff +7.3", r"T11:\s*\+7\.3"),
    ("T12 pct -41.4%", r"T12:\s*[−-]41\.4%"),
    ("T13 ratio down 4.6x", r"T13:\s*4\.6×"),
    ("T14 ratio up 1.50x", r"T14:\s*1\.50×"),
    ("T15 div-by-zero guard", r"T15:\s*[–-]+\s*;\s*[–-]+"),
    ("T16 no negative zero & fixed pad", r"T16:\s*0\.0\s*;\s*\+2\.00"),
    ("T17 parens+compact", r"T17:\s*\(\+5\.0\)"),
    ("T18 scores", r"T18:\s*86\.9\s*±\s*1\.2\s*;\s*84\.1\s*±\s*0\.9\s*;\s*61\.0"),
    ("T19 CIs", r"T19:\s*86\.9%\s*\[85\.2,\s*88\.4\]\s*;\s*79\.6\s*\(77\.1,\s*81\.9\)"),
    ("T20 costs", r"T20:\s*\$1\.04\s*;\s*\$0\.33/M\s*;\s*EUR 0\.85/run"),
    ("T21 speedup+ranks", r"T21:\s*4\.6×\s*;\s*#1\s*#2\s*#3\s*#4"),
    ("T22 badges", r"T22:\s*PASS\s*FAIL\s*PARTIAL\s*ZDR\s*N/A"),
    ("T23 bars + clamping", r"T23:\s*86\.9%\s*;\s*;\s*12\s*;\s*-5"),
    ("T24 siunitx interop", r"T24:\s*12 345\.6\s*;\s*86\.9\s*±\s*1\.2"),
    ("Table row Baseline A", r"Baseline A\s+79\.6\s*±\s*1\.4\s+\$1\.80\s+97\s+[–-]+\s+BASE"),
    ("Table row Model B", r"Model B\s+84\.1\s*±\s*0\.9\s+\$1\.20\s+52\s+\+4\.5\s+OK"),
    ("Table row Variant C", r"Variant C\s+86\.9\s*±\s*0\.8\s+\$1\.04\s+21\s+\+7\.3\s+PASS"),
    ("Theme Okabe+Ocean+ArXiv", r"Okabe\s+91\.25.*Ocean\s+75\.0.*ArXiv\s+[−-]42\.2%"),
]

failed = 0
for name, pat in checks:
    if re.search(pat, norm, re.DOTALL):
        print(f"PASS: {name}")
    else:
        print(f"FAIL: {name} (pattern {pat!r})")
        failed += 1

if failed:
    print("\n--- EXTRACTED LAYOUT TEXT ---\n", norm)
    sys.exit(1)
print(f"\nALL {len(checks)}/{len(checks)} CHECKS PASSED!")
