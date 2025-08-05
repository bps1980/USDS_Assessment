import os
import json
import hashlib
from django.core.management.base import BaseCommand
from regulations.models import Agency, Snapshot, Regulation

LOCAL_FILE = "regulations/sample_data/title_1_sample.json"

class Command(BaseCommand):
    help = "Load eCFR data from local JSON"

    def handle(self, *args, **kwargs):
        print(f"📂 Loading local file: {LOCAL_FILE}")
        if not os.path.exists(LOCAL_FILE):
            print("❌ Local file not found.")
            return

        with open(LOCAL_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        title_info = data.get("title", {})
        agency_name = f"{title_info.get('title', 'Unknown')}: {title_info.get('name', 'Untitled')}"
        agency, _ = Agency.objects.get_or_create(name=agency_name)

        full_text = []
        sections = 0
        regulation_data = []

        # Optional: Clear existing regs for this agency
        Regulation.objects.filter(snapshot__agency=agency).delete()

        for chapter in title_info.get("children", []):
            for part in chapter.get("children", []):
                for section in part.get("children", []):
                    text = section.get("text", "").strip()
                    sec_id = section.get("identifier", "N/A")
                    heading = section.get("heading", "N/A")

                    if not text:
                        continue

                    regulation_data.append({
                        "title": title_info.get("title", "N/A"),
                        "part": part.get("identifier", "Part"),
                        "section": sec_id,
                        "text": text,
                    })

                    full_text.append(text)
                    sections += 1

        if not regulation_data:
            print("⚠️ No regulation content found in file.")
            return

        combined_text = " ".join(full_text)
        word_count = len(combined_text.split())
        checksum = hashlib.sha256(combined_text.encode()).hexdigest()
        density_score = round(word_count / max(sections, 1), 2)

        # ✅ Create snapshot
        snapshot = Snapshot.objects.create(
            agency=agency,
            word_count=word_count,
            checksum=checksum,
            density_score=density_score
        )

        # ✅ Now insert the regulations
        for reg in regulation_data:
            Regulation.objects.create(
                snapshot=snapshot,
                title=reg["title"],
                part=reg["part"],
                section=reg["section"],
                text=reg["text"]
            )

        print(f"✅ Loaded {sections} sections")
        print(f"🧾 Word Count: {word_count}")
        print(f"🔢 Checksum: {checksum[:10]}...")
        print(f"📊 Density Score: {density_score}")
