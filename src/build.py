"""Erzeugt SoMi_Klasse5.html und SoMi_Q2_LK.html aus template.html."""
import json, pathlib

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent
VERSION = '1.4'
TPL = (HERE / 'template.html').read_text(encoding='utf-8')

TIMES = [{"s": "08:00", "e": "08:45"}, {"s": "08:50", "e": "09:35"}, {"s": "09:55", "e": "10:40"},
         {"s": "10:45", "e": "11:30"}, {"s": "11:50", "e": "12:35"}, {"s": "12:40", "e": "13:25"},
         {"s": "13:35", "e": "14:20"}, {"s": "14:25", "e": "15:10"}]

K5 = {
    "mode": "k5", "short": "Kl5", "title": "Sonstige Mitarbeit · Klasse 5", "printHead": "Rückmeldung zur sonstigen Mitarbeit",
    "areas": [
        {"id": "bet", "name": "Mündliche Beteiligung", "short": "Bet", "ref": "1", "weight": 20},
        {"id": "qua", "name": "Qualität der Beiträge", "short": "Qual", "ref": "2", "weight": 20},
        {"id": "arb", "name": "Arbeitsphasen", "short": "Arb", "ref": "3", "weight": 12},
        {"id": "grp", "name": "Partner- und Gruppenarbeit", "short": "PA/GA", "ref": "4", "weight": 8},
        {"id": "soz", "name": "Sozialverhalten", "short": "Soz", "ref": "5", "weight": 10},
    ],
    "maengel": [
        {"id": "lz", "name": "ohne Lernzeitaufgabe", "short": "LZ", "ref": "6.2"},
        {"id": "mat", "name": "ohne Material", "short": "Mat", "ref": "6.1"},
        {"id": "ush", "name": "ohne Unterschrift", "short": "Unt", "ref": "6"},
        {"id": "ber", "name": "ohne Berichtigung", "short": "Ber", "ref": "6.3"},
        {"id": "heft", "name": "Heft/Hefter unvollständig", "short": "Heft", "ref": "6.3, 6.4"},
    ],
    "colTypes": [
        {"id": "ka", "name": "Klassenarbeit", "group": "schriftlich"},
        {"id": "test", "name": "Test", "group": "test"},
        {"id": "exit", "name": "Exit-Ticket", "group": "test"},
        {"id": "heft", "name": "Heftführung", "group": "zuverl"},
        {"id": "hak", "name": "Lernzeitaufgaben-Kontrolle", "group": "zuverl"},
        {"id": "ber", "name": "Berichtigung", "group": "zuverl"},
        {"id": "somi", "name": "Sonstige Mitarbeitsnote", "group": "somi"},
        {"id": "vortrag", "name": "Vortrag / Präsentation", "group": "somi"},
    ],
    "levels": [
        {"label": "++", "v": 1, "desc": "fast immer, sehr gut"},
        {"label": "+", "v": 2, "desc": "oft, gut"},
        {"label": "o", "v": 3, "desc": "manchmal, befriedigend"},
        {"label": "−", "v": 4, "desc": "selten, ausreichend"},
        {"label": "−−", "v": 5, "desc": "kaum, mangelhaft"},
    ],
    "w": {"schriftlich": 50, "zuverl": 15, "test": 10, "somi": 5},
    "penalty": 0.5,
    "thresholds": [[87, 1], [73, 2], [59, 3], [45, 4], [18, 5], [0, 6]],
    "times": TIMES,
    "profile": None,
    "texts": {
        "open": "{name}, das ist meine Rückmeldung zu deiner sonstigen Mitarbeit in Mathe. Die Nummern in Klammern findest du auf deinem Selbsteinschätzungsbogen.",
        "goodHead": "Das läuft bei dir schon gut:",
        "badHead": "Hier kannst du noch besser werden:",
        "noGood": "• Hier habe ich noch zu wenig eingetragen, um etwas Sicheres zu sagen.",
        "noBad": "• Mach weiter so wie bisher.",
        "noData": "Ich habe für dich noch zu wenige Einträge, um eine Rückmeldung zu schreiben.",
        "trendUp": "In den letzten Wochen hast du dich deutlich gesteigert. Bleib dran!",
        "trendDown": "In den letzten Wochen ist deine Mitarbeit schwächer geworden. Sprich mich an, wenn dir etwas schwerfällt.",
        "gradeLine": "Note für die sonstige Mitarbeit: {g}",
        "reliable": "Du hast dein Material und deine Lernzeitaufgaben zuverlässig dabei (6.1, 6.2).",
        "tests": {
            "top": "In den Tests und Exit-Tickets zeigst du, dass du den Stoff sicher kannst (im Schnitt {g}).",
            "good": "In den Tests und Exit-Tickets kommst du gut zurecht (im Schnitt {g}).",
            "mid": "In den Tests und Exit-Tickets liegst du im Schnitt bei {g}. Rechne die Aufgaben aus dem Unterricht zu Hause noch einmal ohne Hilfe.",
            "low": "In den Tests und Exit-Tickets liegst du im Schnitt bei {g}. Übe regelmäßig und frag nach, wenn du etwas nicht verstehst.",
        },
        "maengel": {
            "lz": "Deine Lernzeitaufgaben fehlten {n} (6.2).",
            "mat": "Dein Material fehlte {n} (6.1).",
            "ush": "Eine Unterschrift fehlte {n} (6).",
            "ber": "Deine Berichtigung fehlte {n} (6.3).",
            "heft": "Dein Heft oder Schnellhefter war {n} unvollständig (6.3, 6.4).",
        },
        "mangelGeneric": "„{name}“ kam {n} vor ({ref}).",
        "mangelTips": {
            "lz": "Schreib die Aufgaben sofort in dein Hausaufgabenheft und erledige sie am selben Tag.",
            "mat": "Pack deine Tasche am Abend nach dem Stundenplan.",
            "ush": "Gib Blätter, die unterschrieben werden müssen, noch am selben Tag deinen Eltern.",
            "ber": "Mach die Berichtigung an dem Tag, an dem du die Arbeit zurückbekommst.",
            "heft": "Heft jedes Arbeitsblatt noch in der Stunde ab.",
        },
        "areas": {
            "bet": {
                "top": "Du meldest dich in fast jeder Stunde mehrmals und bringst eigene Ideen ein (1.1, 1.2).",
                "good": "Du beteiligst dich oft am Unterricht und denkst mit (1.1, 1.3).",
                "mid": "Du meldest dich nur manchmal. Nimm dir vor, dich in jeder Stunde mindestens zweimal zu melden. Auch eine Vermutung oder eine Frage bringt die Klasse weiter (1.1, 1.2).",
                "low": "Du meldest dich selten. Nimm dir für jede Stunde vor, dich mindestens einmal zu melden. Auch eine Frage ist ein guter Beitrag (1.1, 1.3).",
                "next": "Bring noch öfter eigene Ideen ein, zum Beispiel einen anderen Rechenweg (1.2).",
            },
            "qua": {
                "top": "Deine Antworten sind richtig und gut überlegt, auch bei schwierigeren Fragen. Du erklärst so, dass die anderen dich verstehen (2.1 bis 2.3).",
                "good": "Deine Antworten sind meistens richtig und gut überlegt (2.1).",
                "mid": "Deine Antworten sind noch nicht immer richtig. Überlege kurz, bevor du dich meldest, und benutze die Fachbegriffe aus dem Regelheft (2.1, 2.4).",
                "low": "Viele deiner Antworten sind noch ungenau oder falsch. Schau dir vor der Stunde die Regeln der letzten Stunde an und frag nach, wenn du etwas nicht verstanden hast (2.1).",
                "next": "Trau dich auch an schwierigere Fragen und erkläre deinen Rechenweg in ganzen Sätzen mit Fachbegriffen (2.2, 2.4).",
            },
            "arb": {
                "top": "In Arbeitsphasen fängst du sofort an, arbeitest selbstständig und machst danach mit Zusatzaufgaben weiter oder hilfst anderen (3.1, 3.2, 3.4).",
                "good": "In Arbeitsphasen arbeitest du meistens zügig und selbstständig (3.1, 3.2).",
                "mid": "In Arbeitsphasen brauchst du oft lange, bis du anfängst. Lies die Aufgabe und schreib sofort Datum und Aufgabennummer auf (3.1, 3.3).",
                "low": "In Arbeitsphasen schaffst du die Aufgaben oft nicht. Fang sofort an und hol dir Hilfe, wenn du nach zwei Minuten nicht weiterkommst (3.1, 3.3).",
                "next": "Wenn du fertig bist, nimm dir eine Zusatzaufgabe oder hilf einem Mitschüler (3.4).",
            },
            "grp": {
                "top": "In Partner- und Gruppenarbeit bringst du deine Ideen ein und unterstützt die anderen (4.1, 4.2).",
                "good": "In Partner- und Gruppenarbeit arbeitest du gut mit (4.1, 4.3).",
                "mid": "In Partner- und Gruppenarbeit hältst du dich oft zurück. Bring deine Idee ein, auch wenn du dir nicht ganz sicher bist (4.1).",
                "low": "In Partner- und Gruppenarbeit trägst du noch wenig zum Ergebnis bei. Übernimm eine feste Aufgabe in der Gruppe, zum Beispiel das Aufschreiben (4.3).",
                "next": "Unterstütze in der Gruppe auch die anderen, wenn sie nicht weiterkommen (4.2).",
            },
            "soz": {
                "top": "Du bist freundlich und hilfsbereit und kannst mit allen zusammenarbeiten (5.1, 5.2).",
                "good": "Du gehst meistens freundlich mit anderen um und hältst dich an die Gesprächsregeln (5.1, 5.4).",
                "mid": "Manchmal lenkst du andere ab oder rufst herein. Melde dich und warte, bis du drangenommen wirst (5.3, 5.4).",
                "low": "Du lenkst andere häufig ab. Achte darauf, dass alle in Ruhe arbeiten können (5.3).",
                "next": "Arbeite auch mit Mitschüler:innen zusammen, mit denen du sonst wenig zu tun hast (5.2).",
            },
        },
    },
}

PROFILE_Q2 = """
<h2>Anforderungsprofil sonstige Mitarbeit · Q2 Leistungskurs</h2>
<p class="mut">Vorschlag auf Grundlage der allgemeinen Notendefinitionen (§ 48 SchulG NRW, APO-GOSt). Bitte mit der Fachschaftsvorgabe abgleichen und bei Bedarf in den Einstellungen (Bewertungsstufen, Gewichte) anpassen.</p>
<p>Die Stundenbewertung nutzt sechs Stufen: <b>★</b> = 15, <b>++</b> = 13, <b>+</b> = 11, <b>o</b> = 8, <b>−</b> = 5, <b>−−</b> = 2 Punkte. Für 15 Punkte in der sonstigen Mitarbeit muss der Schnitt bei mindestens 14,5 liegen. Das heißt: Fast jede Stundenbewertung in jedem Bereich ist ★, ein einzelnes ++ lässt sich nur durch viele ★ ausgleichen, fehlende Hausaufgaben oder fehlendes Material sind praktisch ausgeschlossen.</p>
<table class="prof">
<tr><th>Punkte</th><th>Beteiligung (Kontinuität)</th><th>Qualität der Beiträge und Fachsprache</th><th>Arbeitsphasen und Kooperation</th></tr>
<tr><td><b>15</b><br>★</td><td>In jeder Stunde mehrfach und unaufgefordert beteiligt, auch in schwierigen und offenen Phasen. Trägt den Unterricht mit.</td><td>Fachlich fehlerfrei und präzise. Bringt regelmäßig eigenständige Beiträge im Anforderungsbereich III: Beweise und Begründungen, Verallgemeinerungen, Bewertung und Vergleich von Lösungswegen, Verknüpfung mit früheren Themen. Fachsprache und Notation durchgehend sicher.</td><td>Löst auch komplexe, neue Aufgaben selbstständig und vollständig. Erklärt anderen fachlich korrekt und strukturiert, ohne vorzusagen.</td></tr>
<tr><td><b>13–14</b><br>++</td><td>In nahezu jeder Stunde mehrfach beteiligt.</td><td>Fachlich korrekt, sichere Fachsprache. Häufig Beiträge im Anforderungsbereich II, gelegentlich III. Begründet Aussagen von sich aus.</td><td>Arbeitet zielstrebig und selbstständig, kommt zu vollständigen Ergebnissen, unterstützt die Gruppe fachlich.</td></tr>
<tr><td><b>10–12</b><br>+</td><td>Regelmäßig beteiligt.</td><td>Überwiegend korrekt, meist angemessene Fachsprache. Sicher im Anforderungsbereich I und II, Begründungen auf Nachfrage.</td><td>Arbeitet konzentriert, Ergebnisse weitgehend vollständig.</td></tr>
<tr><td><b>7–9</b><br>o</td><td>Gelegentlich beteiligt, eher auf Ansprache.</td><td>Beiträge vor allem reproduktiv (Anforderungsbereich I), teilweise ungenau.</td><td>Arbeitet mit, braucht aber häufiger Unterstützung.</td></tr>
<tr><td><b>4–6</b><br>−</td><td>Selten beteiligt.</td><td>Beiträge lückenhaft oder fehlerhaft, Fachsprache unsicher.</td><td>Ergebnisse häufig unvollständig.</td></tr>
<tr><td><b>1–3</b><br>−−</td><td>Kaum beteiligt.</td><td>Beiträge überwiegend falsch oder ohne Bezug.</td><td>Kaum verwertbare Ergebnisse.</td></tr>
</table>
<h3>Was das rechnerisch bedeutet</h3>
<p>Ein Beispiel mit 20 erfassten Stunden in „Qualität“: 18 × ★ und 2 × ++ ergeben 14,8, also 15 Punkte. Mit 15 × ★ und 5 × ++ ergibt sich 14,5, das ist die Grenze. Schon 4 × + statt ★ bei sonst ★ ergeben 14,2 und damit 14 Punkte.</p>
<p>In der Schüleransicht unter „Übersicht“ zeigt der Abschnitt „Was fehlt bis zur Zielnote?“ für jede Person, welcher Bereich für 15, 13 oder 10 Punkte noch nicht reicht.</p>
"""

Q2 = {
    "mode": "q2", "short": "Q2LK", "title": "Sonstige Mitarbeit · Q2 LK", "printHead": "Rückmeldung zur sonstigen Mitarbeit (Q2 LK)",
    "areas": [
        {"id": "bet", "name": "Beteiligung (Kontinuität)", "short": "Bet", "ref": "", "weight": 25},
        {"id": "qua", "name": "Qualität der Beiträge und Fachsprache", "short": "Qual", "ref": "", "weight": 35},
        {"id": "arb", "name": "Arbeitsphasen und Kooperation", "short": "Arb", "ref": "", "weight": 15},
    ],
    "maengel": [
        {"id": "ha", "name": "ohne Hausaufgabe", "short": "HA", "ref": ""},
        {"id": "mat", "name": "ohne Material", "short": "Mat", "ref": ""},
    ],
    "colTypes": [
        {"id": "kl", "name": "Klausur", "group": "schriftlich"},
        {"id": "test", "name": "Test", "group": "test"},
        {"id": "exit", "name": "Exit-Ticket", "group": "test"},
        {"id": "prot", "name": "Protokoll", "group": "somi"},
        {"id": "ref", "name": "Referat / Präsentation", "group": "somi"},
        {"id": "hak", "name": "Hausaufgabenkontrolle", "group": "zuverl"},
        {"id": "somi", "name": "Sonstige Mitarbeitsnote", "group": "somi"},
    ],
    "levels": [
        {"label": "★", "v": 15, "desc": "herausragend, AFB III, trägt den Unterricht"},
        {"label": "++", "v": 13, "desc": "sehr gut"},
        {"label": "+", "v": 11, "desc": "gut"},
        {"label": "o", "v": 8, "desc": "befriedigend"},
        {"label": "−", "v": 5, "desc": "ausreichend"},
        {"label": "−−", "v": 2, "desc": "mangelhaft"},
    ],
    "w": {"schriftlich": 50, "zuverl": 10, "test": 10, "somi": 5},
    "penalty": 1.5,
    "thresholds": [[95, 15], [90, 14], [85, 13], [80, 12], [75, 11], [70, 10], [65, 9], [60, 8], [55, 7],
                   [50, 6], [45, 5], [39, 4], [33, 3], [27, 2], [20, 1], [0, 0]],
    "times": TIMES,
    "profile": PROFILE_Q2,
    "texts": {
        "open": "Rückmeldung zur sonstigen Mitarbeit für {name}",
        "goodHead": "Stärken:",
        "badHead": "Entwicklungsfelder:",
        "noGood": "• Dazu liegen noch zu wenige Einträge vor.",
        "noBad": "• Halten Sie Ihr Niveau.",
        "noData": "Es liegen noch zu wenige Einträge für eine Rückmeldung vor.",
        "trendUp": "In den letzten Wochen haben Sie sich deutlich gesteigert.",
        "trendDown": "In den letzten Wochen hat Ihre Mitarbeit nachgelassen.",
        "gradeLine": "Bewertung der sonstigen Mitarbeit: {g} Punkte",
        "reliable": "Hausaufgaben und Material sind bei Ihnen zuverlässig vorhanden.",
        "tests": {
            "top": "In Tests und Exit-Tickets zeigen Sie sichere Kenntnisse (im Schnitt {g} Punkte).",
            "good": "In Tests und Exit-Tickets erreichen Sie gute Ergebnisse (im Schnitt {g} Punkte).",
            "mid": "In Tests und Exit-Tickets liegen Sie im Schnitt bei {g} Punkten. Arbeiten Sie die Inhalte der Stunden regelmäßig nach.",
            "low": "In Tests und Exit-Tickets liegen Sie im Schnitt bei {g} Punkten. Hier besteht deutlicher Nacharbeitungsbedarf.",
        },
        "maengel": {
            "ha": "Ihre Hausaufgaben fehlten {n}.",
            "mat": "Ihr Material fehlte {n}.",
        },
        "mangelGeneric": "„{name}“ kam {n} vor.",
        "mangelTips": {},
        "areas": {
            "bet": {
                "top": "Sie beteiligen sich kontinuierlich und unaufgefordert in nahezu jeder Stunde, auch in anspruchsvollen Phasen.",
                "good": "Sie beteiligen sich regelmäßig am Unterrichtsgespräch.",
                "mid": "Ihre Beteiligung ist unregelmäßig. Für eine Bewertung im oberen Bereich ist eine kontinuierliche Beteiligung in jeder Stunde nötig.",
                "low": "Sie beteiligen sich selten am Unterricht. Bringen Sie sich in jeder Stunde mit Fragen, Lösungsansätzen oder Ergebnissen ein.",
                "next": "Für 14 und 15 Punkte sollten Sie sich in jeder Stunde mehrfach einbringen, gerade in offenen und schwierigen Phasen.",
            },
            "qua": {
                "top": "Ihre Beiträge sind fachlich präzise, nutzen die Fachsprache sicher und bringen den Unterricht durch eigene Lösungsansätze, Begründungen und Verallgemeinerungen voran.",
                "good": "Ihre Beiträge sind überwiegend fachlich korrekt und sprachlich angemessen.",
                "mid": "Ihre Beiträge bleiben häufig reproduktiv. Begründen Sie Ihre Aussagen und stellen Sie Bezüge zu bekannten Verfahren her.",
                "low": "Ihre Beiträge enthalten häufig fachliche Fehler oder Unschärfen. Arbeiten Sie die Inhalte der letzten Stunde nach und klären Sie offene Fragen frühzeitig.",
                "next": "Für 14 und 15 Punkte fehlen noch regelmäßige Beiträge im Anforderungsbereich III: Begründungen und Beweise, Verallgemeinerungen, Bewertung von Lösungswegen.",
            },
            "arb": {
                "top": "In Arbeitsphasen arbeiten Sie zielstrebig und selbstständig, auch an komplexen Aufgaben, und unterstützen andere fachlich.",
                "good": "In Arbeitsphasen arbeiten Sie konzentriert und kommen zu tragfähigen Ergebnissen.",
                "mid": "In Arbeitsphasen nutzen Sie die Zeit nicht immer konsequent. Ihre Ergebnisse sind teilweise unvollständig.",
                "low": "In Arbeitsphasen kommen Sie häufig nicht zu verwertbaren Ergebnissen.",
                "next": "Nutzen Sie Arbeitsphasen stärker für vertiefende Aufgaben und erklären Sie anderen Ihre Lösungswege.",
            },
        },
    },
}

for cfg, name in [(K5, 'SoMi_Klasse5.html'), (Q2, 'SoMi_Q2_LK.html')]:
    html = (TPL.replace('__CONFIG__', json.dumps(cfg, ensure_ascii=False))
               .replace('__VERSION__', VERSION).replace('__TITLE__', cfg['title']).replace('__SHORT__', cfg['short']))
    (OUT / name).write_text(html, encoding='utf-8')
    print('geschrieben:', OUT / name)
