#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — u-coral-stork-91.

Writes one original short story in Bahasa Indonesia to the output path.
No network, no secrets, fully deterministic.
"""

import os

STORY = (
    "Setiap musim hujan, Bu Laras datang ke lapak Pak Darno di ujung Pasar Senen "
    "dengan payung merah yang rusaknya selalu sama: satu jari-jari patah, kain "
    "sobek di ujung. Darno memperbaikinya tanpa bertanya, dan Laras membayar "
    "dengan koin yang berbeda-beda — rupiah, ringgit, yen — serpihan dari "
    "tempat-tempat yang tak pernah ia ceritakan.\n\n"
    "Tahun ini hujan turun lebih awal, tapi Laras tidak datang. Yang datang "
    "Bimo, anaknya yang dua belas tahun, menggenggam payung merah itu dengan "
    "kedua tangan, kainnya kering dan utuh. \"Ibu sudah pindah ke Surabaya,\" "
    "kata Bimo, \"payung ini sudah tidak perlu diperbaiki lagi.\"\n\n"
    "Darno menatap payung itu lama, lalu meletakkan tang dan obeng di hadapan "
    "Bimo. \"Ibu bilang,\" kata Bimo, \"cuma Bapak yang memperbaiki sesuatu "
    "tanpa bertanya kenapa rusak.\"\n\n"
    "Darno tersenyum dan menggeser bangku kecil ke arah Bimo. \"Kalau begitu, "
    "duduk. Pelajaran pertama: payung tidak rusak karena hujan, tapi karena "
    "tidak pernah dibuka.\""
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
