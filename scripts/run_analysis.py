import os, sys, json, csv, time
from pathlib import Path
from openai import OpenAI
import pandas as pd

API_KEY = "YOUR_AITUNNEL_API_KEY"
BASE_URL = "https://api.aitunnel.ru/v1/"
MODEL = "deepseek-chat"

CORPUS_DIR = Path("/Users/andreyshvets/Desktop/Фундаментальные исследования/_ЧИСТЫЙ_КОРПУС")
CSV_PATH = CORPUS_DIR / "реестр_корпуса.csv"
TEXTS_DIR = CORPUS_DIR / "texts"

OUT_DIR = Path("/Users/andreyshvets/Desktop/Фундаментальные исследования/_ПРОЕКТ_v0.2_GIT/results")
PROGRESS_FILE = OUT_DIR / "progress.jsonl"
EXCEL_FILE = OUT_DIR / "MASTER_BASE_v0.2.xlsx"
SUMMARY_FILE = OUT_DIR / "SUMMARY_STATS.md"

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

VARS_SCHEMA = [
    "A01", "A02", "A03", "A04",
    "B01", "B02", "B03", "B04", "B05", "B06",
    "C01", "C02", "C03", "C04", "C05", "C06", "C07",
    "D01", "D02", "D03", "D04",
    "E01", "E02", "E03", "E04", "E05", "E06", "E07", "E08",
    "F01", "F02", "F03", "F04", "F05", "F06", "F07",
    "G01", "G02", "G03", "G08", "G09", "G15", "G16",
    "H01", "H02", "H03", "H04", "H21", "H22",
    "I01", "I02", "I03", "I04", "I05", "I06", "I10", "I11", "I12", "I13", "I14",
    "N01", "N02", "N03", "O01", "R01", "Z01",
    "T01", "T02", "T03", "T04", "T05", "T09", "T10",
    "AB01", "AB02", "AB03", "AB04", "AB13", "AB14", "AB15",
    "AD01", "AD02", "AD03", "AD04"
]

SYSTEM_PROMPT = """Ты — строгий литературовед-аналитик. Проанализируй художественный рассказ по кодекниге v0.2 и верни ТОЛЬКО валидный JSON без пояснений вне JSON.

Правила шкалирования:
- Бинарные (0 или 1): A01..A04, B01..B06, C01..C07, D01..D04, E01..E08, H01..H22, I01..I14, N01..R01, AB01..AB15, AD01..AD04.
- Интенсивность (0, 1, 2 или 3, где 0=нет, 1=эпизод, 2=значимо, 3=доминанта): F01..F07, G01..G16, Z01, T01..T10.

Расшифровка кодов:
A01: заглавие; A02: эпиграф; A03: деление на главы/части; A04: документальные вставки (рапорты, письма, дневники).
B01: современность XXI в; B02: прошлое XX в/СССР; B03: далёкое прошлое до XX в; B04: ближайшее будущее/постапокалипсис; B05: далёкое будущее/космос; B06: вневременное/псевдосредневековье.
C01: мегаполис/город; C02: малый город/посёлок; C03: дикая природа/лес/тайга/море; C04: замкнутое пространство; C05: вторичный фэнтези-мир; C06: космос/другая планета; C07: пограничье миров/иная реальность/сон/виртуальность.
D01: 1-е лицо; D02: 3-е лицо; D03: смена точек зрения/полифония; D04: ненадёжный рассказчик.
E01: ГГ мужчина; E02: ГГ женщина; E03: ГГ ребёнок/подросток; E04: ГГ пожилой; E05: «маленький человек»/обычный специалист/наблюдатель; E06: избранный/герой-спаситель/воин/маг; E07: учёный/врач/инженер; E08: творческий человек.
F01: тревога/страх; F02: одиночество/отчуждение; F03: тоска/память; F04: сострадание/эмпатия; F05: гнев/жестокость; F06: ирония/юмор; F07: надежда/примирение.
G01: экшен/битва; G02: расследование/загадка; G03: выживание; G08: наблюдение за миром/людьми; G09: философское/нравственное размышление; G15: саморефлексия; G16: глубокая интроспекция/проживание травмы.
H01: семья/поколения; H02: любовная линия; H03: дружба/наставничество; H04: антагонист-человек; H21: принцесса/принц/королевская особа; H22: маг/ведьма/колдун как центральный архетип.
I01: ИИ/робот/цифровой двойник; I02: инопланетяне; I03: славянская/северная/локальная мифология (леший, духи); I04: призраки/мир мёртвых; I05: религиозные образы; I06: животные как субъекты/тотемы; I10: дракон/ящер; I11: эльф/фэйри; I12: дварф/гном; I13: орк/гоблин/тролль; I14: вампир/оборотень/нежить.
N01: артефакты/реликвии; N02: оружие/бой; N03: высокие технологии/VR; O01: музыка/звук; R01: книги/искусство внутри сюжета; Z01: детальный быт/повседневность.
T01: героическое/эпическое фэнтези; T02: городское/мистическое фэнтези; T03: научная фантастика; T04: хоррор/триллер; T05: антиутопия/сатира; T09: психологическая проза с фант. допущением; T10: философская притча/магический реализм.
AB01: система магии; AB02: время/альтернативная история; AB03: граница жизни и смерти; AB04: память/подмена личности; AB13: магическая академия/школа магии («Хогвартс»); AB14: попаданчество/перенос в другой мир/тело; AB15: игровая механика/ЛитРПГ/РеалРПГ.
AD01: мрачный/трагический финал; AD02: открытый/философский финал; AD03: светлый/добрый финал; AD04: неожиданный поворот (твист).

Формат JSON ответа:
{
  "scores": { "A01": 1 },
  "summary_1_sentence": "Краткая суть сюжета в 1 предложении",
  "evidence_quote": "1 короткая цитата или ключевой образ из текста"
}"""

def analyze_text(text: str):
    clipped = text[:32000]
    for attempt in range(3):
        try:
            resp = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": f"Проанализируй рассказ и заполни все 78 кодов в scores:\n\n{clipped}"}
                ],
                temperature=0.1,
                response_format={"type": "json_object"}
            )
            return json.loads(resp.choices[0].message.content)
        except Exception as e:
            print(f"   [Попытка {attempt+1}/3] Ошибка API: {e}")
            time.sleep(3)
    return None

def build_reports():
    if not PROGRESS_FILE.exists():
        return
    rows = []
    with open(PROGRESS_FILE, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            item = json.loads(line)
            row = {
                "ID": item["ID"],
                "Платформа": item["Платформа"],
                "Файл": item["Файл_в_корпусе"],
                "Символов": item["Символов"],
                "Суть": item.get("summary_1_sentence", ""),
                "Цитата_образ": item.get("evidence_quote", "")
            }
            scores = item.get("scores", {})
            for k in VARS_SCHEMA:
                row[k] = int(scores.get(k, 0))
            row["IDX_Классик_Фэнтези"] = int((row["I10"] + row["I11"] + row["I12"] + row["I13"] + row["H21"] + row["AB13"]) > 0)
            row["IDX_Попаданцы_ЛитРПГ"] = int((row["AB14"] + row["AB15"]) > 0)
            row["IDX_Саморефлексия_Психо"] = int((row["G15"] >= 2) or (row["G16"] >= 2) or (row["T09"] >= 2))
            row["IDX_Наблюдение_Философия"] = int((row["G08"] >= 2) or (row["G09"] >= 2) or (row["T10"] >= 2))
            rows.append(row)

    df = pd.DataFrame(rows)
    df.to_excel(EXCEL_FILE, index=False)

    total = len(df)
    md = [f"# Сводная статистика исследования (обработано рассказов: {total})\n"]
    md.append("## 1. Главные индексы по всему корпусу")
    for col, label in [
        ("IDX_Классик_Фэнтези", "Классический фэнтези-антураж (драконы, эльфы, гномы, орки, принцессы, маг. академии)"),
        ("IDX_Попаданцы_ЛитРПГ", "Попаданчество и ЛитРПГ/РеалРПГ"),
        ("IDX_Саморефлексия_Психо", "Глубокая саморефлексия, интроспекция и психологизм (шкала >= 2)"),
        ("IDX_Наблюдение_Философия", "Наблюдение за миром и философское размышление (шкала >= 2)"),
        ("I10", "Драконы (I10)"),
        ("I11", "Эльфы / фэйри (I11)"),
        ("H21", "Принцессы / королевские особы (H21)"),
        ("AB13", "Магическая академия / Хогвартс (AB13)"),
        ("I03", "Славянская / северная / локальная мифология (I03)"),
        ("I01", "ИИ / роботы / цифровые двойники (I01)"),
        ("AD03", "Светлый / добрый финал (AD03)"),
        ("AD01", "Трагический / мрачный финал (AD01)")
    ]:
        cnt = int(df[col].sum())
        pct = round(cnt / total * 100, 1) if total else 0
        md.append(f"- **{label}:** {cnt} из {total} (**{pct}%**)")

    md.append("\n## 2. Сравнение по площадкам (%)")
    grp = df.groupby("Платформа")[["IDX_Классик_Фэнтези", "IDX_Попаданцы_ЛитРПГ", "IDX_Саморефлексия_Психо", "I03", "I01", "AD03"]].mean() * 100
    md.append(grp.round(1).to_markdown())
    SUMMARY_FILE.write_text("\n".join(md), encoding="utf-8")

def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    done_ids = set()
    if PROGRESS_FILE.exists():
        with open(PROGRESS_FILE, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    done_ids.add(json.loads(line)["ID"])

    with open(CSV_PATH, "r", encoding="utf-8-sig") as f:
        records = list(csv.DictReader(f, delimiter=";"))

    to_process = [r for r in records if r["ID"] not in done_ids]
    if limit > 0:
        to_process = to_process[:limit]

    print(f"Всего в корпусе: {len(records)} | Уже готово: {len(done_ids)} | В очередь сейчас: {len(to_process)}")

    with open(PROGRESS_FILE, "a", encoding="utf-8") as out_f:
        for idx, rec in enumerate(to_process, 1):
            t_path = TEXTS_DIR / rec["Файл_в_корпусе"]
            if not t_path.exists():
                continue
            text = t_path.read_text(encoding="utf-8", errors="ignore")
            print(f"[{idx}/{len(to_process)}] Обработка ID {rec['ID']} ({rec['Платформа']})...")
            res = analyze_text(text)
            if res and "scores" in res:
                record_out = {**rec, **res}
                out_f.write(json.dumps(record_out, ensure_ascii=False) + "\n")
                out_f.flush()
            else:
                print(f"   ! Пропущен ID {rec['ID']} из-за ошибки ответа")

    build_reports()
    print(f"\nГОТОВО! Таблица Excel: {EXCEL_FILE}")
    print(f"Сводка статистики: {SUMMARY_FILE}")

if __name__ == "__main__":
    main()
