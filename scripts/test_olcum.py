#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""insanca · olcum.py test runner

Runs the open test set in tests/*.json, every example in references/ceviri-kaliplari.tsv, and, when present,
private cases kept OUTSIDE the repository (real client texts must never be published):

  ~/.claude/insanca-ozel/testler/*.json      (or the folder in INSANCA_OZEL_TESTLER)

Usage:
  python3 scripts/test_olcum.py          # all cases, exit code 1 on any failure
  python3 scripts/test_olcum.py -v       # also list passing cases

Case types (field "tur"):
  ek           metin, beklenen: "temiz" | "hata"
  genis_zaman  kelime, beklenen: true | false
  ceviri       metin, beklenen: "yakalanir" | "temiz" | "bilinen_kacak" (reported, not asserted)
  parca        metin, beklenen_cumle, beklenen_parca, beklenen_ceviri (optional)
  olgu         once, sonra, beklenen: "temiz"  or  beklenen_eklenen / beklenen_kaybolan: {etiket: [değerler]}
  ses          metin, ornek, beklenen: "uyumlu" | "ayrik"  (--ses voice comparison)
  kesik        metin, beklenen: true | false  (warning on the short-sentence share)

Uses only the Python 3 standard library.
"""

import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import olcum  # noqa: E402

ROOT = os.path.dirname(HERE)
PRIVATE = os.environ.get("INSANCA_OZEL_TESTLER") or os.path.join(os.path.expanduser("~"), ".claude", "insanca-ozel", "testler")
# Private corpus of real Turkish campaign copy (never published). Pre-2023 items are treated as human-written:
# a calque pattern that fires on more than KORPUS_LIMIT of them is too broad, and any suffix-harmony hit is a bug.
KORPUS = os.environ.get("INSANCA_OZEL_KORPUS") or os.path.join(os.path.expanduser("~"), ".claude", "insanca-ozel", "korpus")
KORPUS_LIMIT = 3
# Pre-AI student essays (Bilkent Turkish Writings v1, 2014-2018, academic-use licence): private, never in the repo.
# Essays are long, so the limit is a share of texts; suffix hits are only counted, students make real spelling errors.
DENEME = os.environ.get("INSANCA_OZEL_DENEME") or os.path.join(os.path.expanduser("~"), ".claude", "insanca-ozel", "korpus-deneme")
DENEME_LIMIT = 0.005


def check(case):
    """(passed: bool | None, detail: str). None means reported only."""
    t = case["tur"]
    if t == "ek":
        errors = olcum.suffix_errors(case["metin"])
        want_error = case["beklenen"] == "hata"
        return bool(errors) == want_error, "; ".join(errors) or "alarm yok"
    if t == "genis_zaman":
        got = olcum.is_aorist(case["kelime"])
        return got == case["beklenen"], f"is_aorist={got}"
    if t == "ceviri":
        hits = olcum.translation_hits(case["metin"])
        if case["beklenen"] == "bilinen_kacak":
            return None, "yakalandı (artık listede)" if hits else "kaçıyor (beklenen)"
        return bool(hits) == (case["beklenen"] == "yakalanir"), "; ".join(hits) or "yakalanmadı"
    if t == "parca":
        m = olcum.measure(case["metin"])
        ok = m["sentences"] == case["beklenen_cumle"] and m["fragments"] == case["beklenen_parca"]
        if "beklenen_ceviri" in case:
            ok = ok and bool(m["translation_hits"]) == case["beklenen_ceviri"]
        return ok, f"cümle={m['sentences']} parça={m['fragments']} çeviri={len(m['translation_hits'])}"
    if t == "olgu":
        lock = olcum.fact_lock(case["once"], case["sonra"])
        if case.get("beklenen") == "temiz":
            dirty = {k: v for k, v in lock.items() if v["eklenen"] or v["kaybolan"]}
            return not dirty, json.dumps(dirty, ensure_ascii=False) if dirty else "temiz"
        missing = []
        for kind, key in (("eklenen", "beklenen_eklenen"), ("kaybolan", "beklenen_kaybolan")):
            for label, values in case.get(key, {}).items():
                for v in values:
                    if v not in lock[label][kind]:
                        missing.append(f"{kind} {label}: {v}")
        return not missing, ("eksik: " + ", ".join(missing)) if missing else "beklenenlerin hepsi raporda"
    if t == "ses":
        rows = olcum.voice_compare(olcum.measure(case["metin"]), olcum.measure(case["ornek"]))
        off = [label for label, _, _, o in rows if o]
        return bool(off) == (case["beklenen"] == "ayrik"), ", ".join(off) or "uyumlu"
    if t == "kesik":
        m = olcum.measure(case["metin"])
        row = next(r for r in olcum.alarms(m) if r[0].startswith("Ortanca cümle"))
        return (row[2] == "warn") == case["beklenen"], f"{row[1]} ({row[2]})"
    return False, f"bilinmeyen tür: {t}"


def tsv_cases():
    """Every example in the calque list must be caught by the list itself."""
    return [{"tur": "ceviri", "metin": ex, "beklenen": "yakalanir", "kaynak": f"ceviri-kaliplari.tsv · {label}"}
            for label, _, ex in olcum.load_translation_patterns() if ex]


def korpus_guard():
    """Fire every calque pattern and the suffix check on pre-2023 human corpus items. Returns (rows, failures)."""
    import csv
    import re
    rows = []
    for f in sorted(glob.glob(os.path.join(KORPUS, "*.tsv"))):
        with open(f, encoding="utf-8") as fh:
            for r in csv.DictReader(fh, delimiter="\t"):
                year = re.search(r"(19|20)\d\d", r.get("yıl") or "")
                if year and int(year.group(0)) <= 2022 and (r.get("metin") or "").strip():
                    rows.append(r)
    failures = []
    for label, rx, _ in olcum.load_translation_patterns():
        hits = [r for r in rows if rx.search(olcum.tr_lower(r["metin"]))]
        if len(hits) > KORPUS_LIMIT:
            failures.append(f"çeviri kalıbı \"{label}\" {len(hits)} insan metnine takılıyor (sınır {KORPUS_LIMIT}): "
                            + "; ".join(h["metin"][:50] for h in hits[:3]))
    suffix = [r for r in rows if olcum.suffix_errors(r["metin"])]
    for r in suffix:
        failures.append(f"ek uyumu insan metnine takılıyor: {r['metin'][:60]} ({olcum.suffix_errors(r['metin'])[0]})")
    return rows, failures


def deneme_guard():
    """Fire every calque pattern on the private essay corpus. Returns (texts, failures, suffix_hit_count)."""
    texts = []
    for f in sorted(glob.glob(os.path.join(DENEME, "*.tsv"))):
        with open(f, encoding="utf-8") as fh:
            next(fh, None)
            texts += [line.rstrip("\n").split("\t", 1)[1] for line in fh if "\t" in line]
    if not texts:
        return [], [], 0
    lowered = [olcum.tr_lower(t) for t in texts]
    failures = []
    for label, rx, _ in olcum.load_translation_patterns():
        hits = [t for t in lowered if rx.search(t)]
        if len(hits) > DENEME_LIMIT * len(texts):
            sample = "; ".join(h[max(0, rx.search(h).start() - 30):rx.search(h).end() + 10] for h in hits[:3])
            failures.append(f"çeviri kalıbı \"{label}\" {len(hits)} kompozisyona takılıyor "
                            f"(sınır %{DENEME_LIMIT * 100:g}): {sample}")
    return texts, failures, sum(1 for t in texts if olcum.suffix_errors(t))


def version_guard():
    """Claude Code updates an installed plugin only when plugin.json's version changes, so it must follow SKILL.md."""
    with open(os.path.join(ROOT, "SKILL.md"), encoding="utf-8") as f:
        skill = next((line.split(":", 1)[1].strip() for line in f if line.startswith("version:")), None)
    with open(os.path.join(ROOT, ".claude-plugin", "plugin.json"), encoding="utf-8") as f:
        plugin = json.load(f).get("version")
    return [] if skill == plugin else [f"SKILL.md {skill}, .claude-plugin/plugin.json {plugin}: ikisi aynı olmalı"]


def load(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return data["vakalar"] if isinstance(data, dict) else data


def main():
    verbose = "-v" in sys.argv
    groups = [("açık", f, load(f)) for f in sorted(glob.glob(os.path.join(ROOT, "tests", "*.json")))]
    groups.append(("açık", "references/ceviri-kaliplari.tsv", tsv_cases()))
    private_files = sorted(glob.glob(os.path.join(PRIVATE, "*.json")))
    groups += [("özel", f, load(f)) for f in private_files]

    passed = failed = reported = 0
    for kind, source, cases in groups:
        for case in cases:
            ok, detail = check(case)
            label = case.get("metin") or case.get("kelime") or case.get("not") or case["tur"]
            label = label.replace("\n", " ")[:60]
            where = "özel" if kind == "özel" else os.path.basename(source)
            if ok is None:
                reported += 1
                if verbose:
                    print(f"  · [{where}] {case['tur']}: {label}  ({detail})")
            elif ok:
                passed += 1
                if verbose:
                    print(f"  ✓ [{where}] {case['tur']}: {label}")
            else:
                failed += 1
                print(f"  ✗ [{where}] {case['tur']}: {label}\n      {detail}")
    note = f" · özel vakalar: {len(private_files)} dosya" if private_files else " · özel vaka klasörü yok"
    korpus_rows, korpus_failures = korpus_guard()
    for line in korpus_failures:
        failed += 1
        print(f"  ✗ [korpus] {line}")
    note += f" · korpus: {len(korpus_rows)} insan metni (2022 ve öncesi)" if korpus_rows else " · korpus yok"
    essays, essay_failures, essay_suffix = deneme_guard()
    for line in essay_failures:
        failed += 1
        print(f"  ✗ [deneme] {line}")
    note += (f" · deneme: {len(essays)} kompozisyon (2014-2018, ek uyumu {essay_suffix} metinde, yalnız sayıldı)"
             if essays else "")
    for line in version_guard():
        failed += 1
        print(f"  ✗ [sürüm] {line}")
    print(f"\n{passed} geçti, {failed} kaldı, {reported} yalnız raporlandı{note}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
