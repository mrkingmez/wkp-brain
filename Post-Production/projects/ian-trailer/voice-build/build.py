"""Ian trailer VO voice files builder (voice-director, 2026-12-04, R2 final lines).
Writes the voice .txt files, the paste md and the settings docx, word-checks every line
against the final script. Nothing is generated and no ElevenLabs tool is called."""
import re, sys, json
from pathlib import Path
import docx

VOICE = Path(r"D:\WKP\Post-Production\projects\ian-trailer\voice")
REPORTS = Path(r"D:\WKP\Post-Production\reports")
DOCX = Path(r"D:\WKP Reports\Ian Book Trailer\2026-12-04 - Ian Trailer ElevenLabs Voice Settings.docx")

FINAL = {  # locked final script, slash = breath
    "M1": "His dad / called him his wrench turner.",
    "M2": "He came back / from the war.",
    "C1": "She had somebody else.",
    "C2": "He had to see / about a buddy.",
    "C3": "The car was / the easy part.",
}
MAIN = {
    "M1": "[happily] His dad... called him his WRENCH turner.",
    "M2": "He came back... from the war.",
    "C1": "[quietly] She had somebody else.",
    "C2": "[softly] He HAD to see... about a buddy.",
    "C3": "[dismissive] The car was the easy part.",
}
VARB = {
    "M1": "His dad called him his WRENCH turner.",
    "M2": "He came back from the war.",
    "C1": "She had somebody else.",
    "C2": "He had to see about a buddy.",
    "C3": "The car was the easy part.",
}
ORDER = ["M1", "M2", "C1", "C2", "C3"]
START = {"M1": "00:00:04:12", "M2": "00:00:15:24", "C1": "00:00:24:17", "C2": "00:00:30:16", "C3": "00:00:36:20"}
LIMIT = {"M1": "none", "M2": "none", "C1": "00:00:26:18 (2.05 s)", "C2": "00:00:34:13 (3.87 s, aim 3.50 s or less)", "C3": "00:00:40:00 (3.17 s)"}
SOUND = {
    "M1": "A shade brighter than M1, a light smile. Hold a beat after dad. A little weight on Wrench, the w and r said plainly.",
    "M2": "Plain and level, even pace, a small breath at the dots. Do not lean on back. It sits on the porch hug.",
    "C1": "Quiet and flat, lower than M2, nothing bright left. One phrase with no stop inside it, the stop comes after else. Keep somebody short.",
    "C2": "Lower and heavier, same pace, not slower. A little weight on had to, a short breath at the dots. See about is plain and caring, never hard. Settle down on buddy, no lift at the end.",
    "C3": "Dry, almost a shrug, one plain easy phrase straight through. The last line.",
}

DESC = ("Southern American English with a mild Texas drawl, long vowels stretched just a little. "
        "A male voice in his late 40s, plain, warm and sincere, mid-range pitch, smooth and clear. "
        "Unhurried, relaxed and matter of fact, a man talking quietly one on one. "
        "Easy even pacing with small natural pauses. Studio-quality recording, close and clean.")
PREVIEW = ("The rain stopped a little after noon, and the field behind the house dried out slowly. "
           "A thermos sat on the fence post, still warm. Nobody was in a hurry that afternoon, so the afternoon took its time. "
           "By supper the light had gone long and gold across the pasture, and the cattle were walking slowly up toward the gate.")
GUIDE = 6

def norm(s):
    s = re.sub(r"\[[^\]]*\]", " ", s).replace("/", " ").replace("...", " ")
    return re.findall(r"[a-z']+", s.lower())

def check():
    for k in ORDER:
        f = norm(FINAL[k])
        assert norm(MAIN[k]) == f, (k, "main", norm(MAIN[k]), f)
        assert norm(VARB[k]) == f, (k, "varB", norm(VARB[k]), f)
    assert 20 <= len(DESC) <= 1000 and 100 <= len(PREVIEW) <= 1000
    allt = (DESC + " " + PREVIEW).lower()
    for bad in ["father", " son", "dad", "weathered", "gravel", "came home", "garage", "war", "buddy", "wrench",
                "easy part", "somebody", "native", "truck", "ranch", "mustang", "friend", "afghan", "oklahoma", "ball"]:
        assert not re.search(r"\b" + bad.strip() + r"\b", allt), bad
    assert "\u2014" not in allt

def w(path, text):
    Path(path).write_text(text, encoding="utf-8", newline="")

def crlf(s):
    return s.replace("\n", "\r\n")

def write_txt():
    for k in ["M1", "M2", "C1", "C2"]:
        w(VOICE / f"Ian-VO-{k}.txt", crlf(MAIN[k] + "\n"))
        w(VOICE / f"Ian-VO-{k}-variant-B.txt", crlf(VARB[k] + "\n"))
    allp = "\n\n".join(MAIN[k] for k in ORDER) + "\n"
    w(VOICE / "Ian-VO-All-Lines-Paste.txt", crlf(allp))
    # M2 and C3 unchanged: verify their content is the final text
    assert (VOICE / "Ian-VO-M2.txt").read_text(encoding="utf-8").strip() == MAIN["M2"]
    assert (VOICE / "Ian-VO-M2-variant-B.txt").read_text(encoding="utf-8").strip() == VARB["M2"]
    assert (VOICE / "Ian-VO-C3.txt").read_text(encoding="utf-8").strip() == MAIN["C3"]
    assert (VOICE / "Ian-VO-C3-variant-B.txt").read_text(encoding="utf-8").strip() == VARB["C3"]
    dp = (f"VOICE DESCRIPTION ({len(DESC)} characters)\n{DESC}\n\n"
          f"PREVIEW TEXT ({len(PREVIEW)} characters)\n{PREVIEW}\n\nGUIDANCE SCALE: {GUIDE} (see sheet)\n")
    w(VOICE / "Ian-VO-Voice-Design-Prompt.txt", crlf(dp))
    for name in ["B1", "B2"]:
        for suf in ["", "-variant-B"]:
            p = VOICE / f"Ian-VO-{name}{suf}.txt"
            t = p.read_text(encoding="utf-8")
            if not t.startswith("RETIRED: do not use"):
                w(p, "RETIRED: do not use\r\n" + t)

def counts():
    m = {k: len(MAIN[k]) for k in ORDER}
    v = {k: len(VARB[k]) for k in ORDER}
    one = sum(m.values())
    retake = 4 * (m["C2"] + m["C3"])
    prev = 2 * len(PREVIEW)
    return m, v, one, retake, prev, one + retake + prev

def write_md():
    m, v, one, retake, prev, tot = counts()
    L = ["# Ian Trailer VO paste text (2026-12-04)", "",
         "Copy of the files in Post-Production/projects/ian-trailer/voice/. Model Eleven v3, Stability Natural. One file per line, retake any line alone. Five lines in play order. All five in one paste: Ian-VO-All-Lines-Paste.txt.", ""]
    for k in ORDER:
        L += [f"## {k}", "```", MAIN[k], "```", "Variant B:", "```", VARB[k], "```"]
    L += ["", "## Voice Design", f"Description ({len(DESC)} characters):", "```", DESC, "```",
          f"Preview text ({len(PREVIEW)} characters):", "```", PREVIEW, "```", f"Guidance scale {GUIDE}.", ""]
    w(REPORTS / "Ian-Trailer-VO-Paste-Text-2026-12-04.md", "\n".join(L))

def write_docx():
    m, v, one, retake, prev, tot = counts()
    d = docx.Document(str(DOCX))
    body = d.element.body
    for el in list(body):
        if not el.tag.endswith("sectPr"):
            body.remove(el)
    d.add_paragraph("Ian Trailer Voice-Over: Mild Texas Drawl, ElevenLabs Settings", style="Title")
    d.add_paragraph("2026-12-04. Nothing has been generated and no credits were spent. You make the voice and the takes.")
    d.add_paragraph("Step 1. Make the voice (Voice Design)", style="Heading 1")
    d.add_paragraph("Pick the Eleven v3 designer if the Voice Design page offers a model choice. Paste this as the voice description.")
    d.add_paragraph(DESC)
    d.add_paragraph(f"Guidance scale: {GUIDE}. If the preview sounds stiff or robotic, drop to 4 or 5. If the drawl is too weak, go to 7.")
    d.add_paragraph(f"Paste this as the preview text ({len(PREVIEW)} characters). The box shows the exact count before you click.")
    d.add_paragraph(PREVIEW)
    d.add_paragraph("One click makes three previews and charges once for the preview text. Save the best one. Save it as: Ian Texas Drawl.")
    d.add_paragraph("Step 2. Make the lines", style="Heading 1")
    d.add_paragraph("Model: Eleven v3. Stability: Natural. If the tags sound flat, change it to Creative. Those are the only controls v3 has. Paste one file at a time from the voice folder, press Generate, listen, then the next. Every line is its own file so you can retake one line only.")
    t = d.add_table(rows=1, cols=5)
    try:
        t.style = "Table Grid"
    except Exception:
        pass
    for i, h in enumerate(["Line", "Paste this", "Starts at", "Must end by", "Characters"]):
        t.rows[0].cells[i].text = h
    for k in ORDER:
        r = t.add_row().cells
        r[0].text = k; r[1].text = MAIN[k]; r[2].text = START[k]; r[3].text = LIMIT[k]; r[4].text = str(m[k])
    d.add_paragraph("")
    d.add_paragraph("How each line should sound", style="Heading 1")
    for k in ORDER:
        d.add_paragraph(f"{k}: {SOUND[k]}")
    d.add_paragraph("Timing. C1, C2 and C3 have hard stops. Make three or more takes of each, time each from first sound to the end of its sound tail, and keep only takes inside the limit. A drawl runs long, so pick the takes at the brisk end of the voice.")
    d.add_paragraph(f"Tight versions. Every line also has a plain file with no tag and no pause dots (files end in -variant-B.txt, {sum(v.values())} characters for all five). Use it if a tagged take runs over, C2 and C3 first.")
    d.add_paragraph("Take check when you listen: reject a deep chesty announcer voice, and a voice that sounds like a truck commercial. Pick a plain, light, warm voice that stays mid-range.")
    d.add_paragraph("Step 3. Cost", style="Heading 1")
    d.add_paragraph(f"One pass of the five lines is {one} characters, which is {one} credits on the web app (1 per character on v3).")
    d.add_paragraph(f"Budget: one pass ({one}), 4 more takes each of C2 and C3 ({retake}), 2 voice previews at {len(PREVIEW)} ({prev}). About {tot} characters in total.")
    d.add_paragraph("Make every take you keep inside your paid ElevenLabs month.")
    d.add_paragraph("Step 4. Before Ian posts it: commercial use", style="Heading 1")
    d.add_paragraph("Open your ElevenLabs plan page (Profile, Subscription) and read whether your tier lists a commercial license. Then read the Terms and the Prohibited Use Policy on elevenlabs.io for synthetic voices and what a plan covers after you cancel. Do this before the final takes are laid into the cut.")
    d.save(str(DOCX))

if __name__ == "__main__":
    check()
    write_txt(); write_md(); write_docx()
    m, v, one, retake, prev, tot = counts()
    print(json.dumps({"main": m, "varB": v, "varB_total": sum(v.values()), "pass": one, "retake_C2C3x4": retake,
                      "previews2": prev, "total": tot, "desc": len(DESC), "preview": len(PREVIEW)}, indent=1))
