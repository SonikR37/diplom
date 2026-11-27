# Скиллы для ВКР

Эта папка содержит 27 проектных скиллов. На текущем компьютере Codex обнаруживает их через `.agents/skills` (локальная ссылка Windows Junction на эту папку). Ссылка не хранится в Git: после клонирования на Windows из корня проекта выполните `New-Item -ItemType Directory .agents -Force; New-Item -ItemType Junction -Path .agents/skills -Target (Join-Path (Get-Location).Path skils)`. Для обнаружения скиллов начните новую задачу Codex в этом проекте.

## Состав

| Источник | Установленные скиллы |
| --- | --- |
| [Imbad0202/academic-research-skills](https://github.com/imbad0202/academic-research-skills) | `academic-paper-reviewer`, `academic-paper`, `academic-pipeline`, `deep-research`, `sr-screener` |
| [aniketkrs/research-paper](https://github.com/aniketkrs/research-paper) | `get-research-paper`, `read-research-paper`, `research-paper` |
| [ngtiendong/Academic-Research-Agent-Skill](https://github.com/ngtiendong/Academic-Research-Agent-Skill) | `research-agent` |
| [KalarisLabs/research-agent-skills](https://github.com/kalarislabs/research-agent-skills) | `literature-review`, `paper-lookup`, `fulltext-acquisition`, `database-lookup`, `paper-card`, `citation-management`, `citation-verification`, `reference-manager-interop`, `scientific-writing`, `peer-review`, `statistical-analysis`, `exploratory-data-analysis`, `market-research-reports`, `scientific-critical-thinking`, `hypothesis-generation` |
| [Bbar0n234/gost-report-skill](https://github.com/Bbar0n234/gost-report-skill) | `gost-lab-report` |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills/tree/master/document-skills/docx) | `docx` (вся папка вместе со вспомогательными файлами) |
| [blader/humanizer](https://github.com/blader/humanizer) | `humanizer` (редактирование прозы; для ВКР действуют требования `FINU_VKR.md`) |

Набор KalarisLabs сокращён до модулей, подходящих для ВКР по региональной политике развития туризма. Не установлены 268 специализированных модулей для биомедицины, лабораторных исследований, ML и других несвязанных областей.

## Windows и зависимости

В PowerShell из корня проекта:

```powershell
. ./skils/Use-Skills.ps1
& $env:SKILS_PYTHON ./skils/gost-lab-report/scripts/check_env.py
```

На этой машине подготовлены Pandoc 3.10 в `_tools/`, а также `python-docx`, `docxcompose`, `defusedxml` и `PyYAML` в `_python/`. Эти объёмные зависимости не включены в Git; на другом компьютере их нужно установить отдельно и настроить `Use-Skills.ps1`. Пакет Node.js `docx` доступен в среде Codex и подключается через `NODE_PATH`.

LibreOffice не установлен: для сборки `.docx` он не обязателен. Содержание готового файла в Windows обновляется в Word сочетанием Ctrl+A, затем F9. Для отдельных функций сторонних скиллов могут потребоваться доступ к научным базам, API или дополнительные пакеты; их устанавливают при использовании соответствующей функции.

`gost-lab-report` адаптирован к Положению о ВКР Финансового университета. Для этой работы использовать `profile: finu_vkr`, `title_page: finu_vkr` и инструкцию [FINU_VKR.md](gost-lab-report/FINU_VKR.md). Титульник создан из предоставленного DOCX. После сборки проверять файл скриптами `verify.py` и `verify_finu_vkr.py`, затем открывать в Word для обновления содержания и визуальной сверки.

## Проверенные версии источников

| Репозиторий | Коммит |
| --- | --- |
| Imbad0202/academic-research-skills | `62f5c2a0e66d2f38324d9dbc7313f0d006637fec` |
| aniketkrs/research-paper | `71103a6844384eb5df743ee416c961ec520d806b` |
| ngtiendong/Academic-Research-Agent-Skill | `7be432270686246efd14573426c2ab065e88ccb5` |
| KalarisLabs/research-agent-skills | `a74b0dbe5fa865d73b9f250ba5b0c9f107bd1baa` |
| Bbar0n234/gost-report-skill | `96d4e10ba8542753b041e7d2f1ff3541d759b00d` |
| ComposioHQ/awesome-claude-skills | `be2a406907dbc61b73e6827ded415c96139d13a2` |
| blader/humanizer | `a32f24407364c74c812b43c15926d638bee1e072` |
