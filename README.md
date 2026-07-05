# UKNC Font Preview Generator / Генератор прев'ю шрифтів УКНЦ

[**English Version**](#english) | [**Українська версія**](#українська)

---

<a name="english"></a>
## English

A simple Python utility that generates PNG previews for font files (`*.fnt`) used by the **UKNC** (PDP-11 compatible Soviet educational computer).

### 🚀 Features
* Scans the directory for UKNC font files.
* Renders characters into a clean, readable PNG image preview.
* Helps to quickly visualize old font assets without loading them into an emulator.

### 🛠 Tech Stack
* **Language:** Python 3.x
* **Libraries:** Pillow (PIL) — for image generation.

### 📁 Demo Fonts Included
To help you get started immediately, this repository already includes a selection of original UKNC font files (`*.fnt`). You can use them to test the script right after cloning or to examine how typical fonts looked on the historical system.

### 📦 How to Use
1.  Place the script file (`main.py` or equivalent) into a folder.
2.  Put your UKNC font files (`*.fnt`) into the **same folder** next to the script *(or use the provided demo fonts)*.
3.  Run the script:
    ```bash
    python main.py
    ```
4.  The script will automatically process the files and output PNG previews in the same directory.

### ⚠️ Limitations
* **One-way only:** This tool **only** converts binary fonts to PNG images for preview purposes. It **cannot** convert images back into the UKNC font format (`*.fnt`).

### ⚖️ License & Copyright Notices
* **Code:** The Python script and repository infrastructure are distributed under the repository's open-source license.
* **Fonts:** The repository's license **does not apply** to the provided `.fnt` font files. These files are historical artifacts included solely for educational, archival, and demonstration purposes. 
* **Note for Authors:** If you are the original author of any of the included fonts, can provide proof of authorship, and wish to be credited or have your files removed from this project, please open an Issue or contact me directly via GitHub.

---

<a name="українська"></a>
## Українська

Проста утиліта на Python, яка створює прев'ю у форматі PNG для файлів шрифтів (`*.fnt`), що використовувалися на **УКНЦ** (радянському навчальному комп'ютері, сумісному з архітектурою PDP-11).

### 🚀 Функціонал
* Сканує директорію на наявність файлів шрифтів УКНЦ.
* Візуалізує символи у вигляді чіткого та зручного зображення PNG.
* Дозволяє швидко переглянути старі шрифти без потреби запускати emulator.

### 🛠 Технологічний стек
* **Мова програмування:** Python 3.x
* **Бібліотеки:** Pillow (PIL) — для генерації зображень.

### 📁 Демонстраційні шрифти в комплекті
Щоб ви могли одразу перевірити роботу утиліти, у репозиторії вже містяться кілька оригінальних файлів шрифтів УКНЦ (`*.fnt`). Ви можете використовувати їх для миттєвого тестування скрипту після клонування або для ознайомлення з тим, як виглядали типові шрифти на цій історичній системі.

### 📦 Спосіб використання
1.  Покладіть файл скрипту у вибрану папку.
2.  Помістіть файли шрифтів УКНЦ (`*.fnt`) в **ту саму теку**, поруч із файлом скрипту *(або скористайтеся доданими демо-шрифтами)*.
3.  Запустіть скрипт:
    ```bash
    python main.py
    ```
4.  Програма автоматично обробить знайдені файли й збереже готові PNG-прев'ю у цій же папці.

### ⚠️ Обмеження
* **Тільки в один бік:** Цей інструмент призначений **виключно** для конвертації бінарних шрифтів у зображення PNG для перегляду. Він **не вміє** робити зворотне — тобто не конвертує зображення назад у формат шрифту УКНЦ (`*.fnt`).

### ⚖️ Ліцензія та авторські права
* **Код:** Python-скрипт та інфраструктура репозиторію розповсюджуються під відкритою ліцензією цього проєкту.
* **Шрифти:** Ліцензія репозиторію **не поширюється** на додані файли шрифтів `.fnt`. Ці файли є історичними артефактами і включені виключно з навчальною, архівною та демонстраційною метою.
* **Правовласникам:** Якщо ви є автором якогось із доданих шрифтів, можете це довести і бажаєте, щоб вас згадали в описі або щоб ваш шрифт було видалено з проєкту, будь ласка, створіть запит (Issue) або зв'яжіться зі мною безпосередньо тут, на GitHub.