# Сторонние материалы

Required Notice: Copyright 2026 mivlvi. Шалопуты. https://github.com/mivlvi/shaloputy

Лицензия проекта распространяется на оригинальные материалы, права на которые принадлежат автору. Сторонние материалы сохраняют свои лицензии.

- **Google Creative Lab, [Quick, Draw! Dataset](https://github.com/googlecreativelab/quickdraw-dataset)**. Данные опубликованы под [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Для обучения локального классификатора рисунков использована выборка растров 28 × 28. Файл `brain.npz` содержит обученные веса и метки классов.
- **Carnegie Mellon University, [CMUdict](https://github.com/cmusphinx/cmudict)**. В `songbook.gz` включён обработанный словарь произношений, используемый для проверки ответов на русском. [Условия распространения и уведомление об авторских правах](CMUdict-LICENSE.txt).
- **Голос ведущего**. Русские реплики синтезированы заранее в Piper с помощью модели [ru_RU-denis-medium](https://huggingface.co/rhasspy/piper-voices/blob/main/ru/ru_RU/denis/medium/MODEL_CARD). В карточке модели для речевого набора указана [CC0](https://creativecommons.org/publicdomain/zero/1.0/). В `studio.zip` включены обработанные звуковые реплики. Модель голоса и движок Piper не поставляются.
- Вопросы о фильмах, играх, песнях и других произведениях могут упоминать названия и товарные знаки их владельцев. Ссылки на источники фактов игры с блефом приведены в `oddities.py`.
- Для запуска из исходников нужны пакеты из `src/requirements.txt`. В поставку Windows входят Python и зависимости с собственными условиями использования. Тексты лицензий поставляются в папке `licenses` готового релиза.
