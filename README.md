# Мультики

## Последняя электричка — `elektrichka/`
- `video/Elektrichka_chast_1_golos.mp4` — часть 1 с голосом (Prince Nur)
- `video/Elektrichka_chast_1.mp4` — часть 1 без звука
- `art/` — лист героев и 4 фона (вагон, тамбур, кабина, платформа)
- `audio/` — озвучка и текст для неё
- `code/` — скрипты: `rig2.py` герои, `bgs2.py` фоны, `video2.py` сборка ролика

## Свидетель — `svidetel/`
- герои, ролик часть 1, ролик со всеми движениями

## Озвучка автоматически
```
export ELEVENLABS_API_KEY=...
python3 tools/voice.py elektrichka/audio/tekst.txt elektrichka/video/Elektrichka_chast_1.mp4 --out elektrichka/video/new.mp4
```
Нужен доступ к api.elevenlabs.io. Голоса: `prince`, `dmitri`.

## Сборка
Скрипты ждут шрифты из `fonts/` и рабочую папку `/home/claude`. Нужны `rsvg-convert`, `ffmpeg`, `pip install fonttools`.
