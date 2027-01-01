import os, sys, html
OUT = sys.argv[1]
DL = "https://github.com/IvanZakharov77/vega/releases/latest/download/Inna-Talk-Setup.exe"
PDF = "https://github.com/IvanZakharov77/vega/releases/latest/download/Inna-Talk-manual.pdf"
MAIL = "craftio.dev@gmail.com"
LANGS = [("ru","Русский",""),("uk","Українська","uk/"),("en","English","en/"),("de","Deutsch","de/"),("it","Italiano","it/")]

T = {}
T["ru"] = dict(
 title="Inna Talk, голосовой помощник для незрячих",
 tagline="Бесплатный голосовой помощник для незрячих, слабовидящих и пожилых людей. Работает на Windows 7, 8, 10 и 11.",
 download="Скачать Inna Talk", dlnote="Один установщик для 32- и 64-разрядной Windows. Инна обновляется сама.",
 what="Что умеет Инна",
 features=["Управляет компьютером голосом: окна, папки, файлы, флешки, диски.","Открывает сайты, YouTube и фильмы, читает страницы вслух.","Читает книги и документы, включает радио, напоминает о таблетках.","Погода и новости вашего города.","Телеграм голосом: читает сообщения, отправляет ответы, звонит.","Основные команды работают без интернета. По желанию можно подключить Gemini."],
 langs_now="Языки: русский, украинский, английский (США и Великобритания). Немецкий и итальянский готовятся.",
 guide="Инструкция", guidetext="Полная инструкция появляется на рабочем столе после установки. Её можно открыть и здесь:", guidelink="Инструкция Инны (PDF)",
 privacy="Политика конфиденциальности", license="Лицензия", contact="Связь с автором",
 author="Автор: Иван Захаров", free="Инна бесплатна для пользователей. Все права на программу принадлежат автору.",
 back="На главную",
 p_title="Политика конфиденциальности Inna Talk", p_date="Редакция от 1 января 2027 года.",
 p=[
  ("Коротко", ["Автор Инны не собирает ваши данные. У Инны нет своих серверов, рекламы и слежки за пользователями. Всё, что Инна запоминает, хранится только на вашем компьютере.","Распознавание речи и голос Инны работают на самом компьютере. В обычном режиме ваш голос никуда не отправляется."]),
  ("Что хранится на компьютере", ["В папке %APPDATA%\\VoiceAssist лежат: настройки и выбранный язык, ваше имя, если вы его назвали, напоминания и закладки книг, список последних распознанных команд (для поиска ошибок), ключ Gemini, если вы его ввели, заметки для разговоров с Gemini (не больше 30 коротких заметок и 6 последних реплик), вход в Телеграм и список контактов, если вы подключили Телеграм.","Отчёт о работе Инны создаётся только по вашей просьбе и сохраняется файлом на рабочем столе. Сам он никуда не отправляется."]),
  ("Что уходит в интернет", ["Только то, что нужно для ваших команд:","Примерное местоположение по интернет-адресу (сервис ipwho.is), чтобы знать ваш город для погоды и новостей.","Погода: название города или координаты отправляются в Open-Meteo.","Новости: запрос новостей для вашей страны в Google Новости.","Радио: список станций из каталога Radio Browser, звук с сайта выбранной станции.","Обновления: раз в день Инна спрашивает GitHub, есть ли новая версия, и скачивает её оттуда. Оттуда же скачиваются голоса других языков.","Сайты, которые вы попросили открыть, открываются в вашем браузере по их правилам.","Если сайт не открывается, Инна спрашивает его адрес у Google DNS или Cloudflare."]),
  ("Режим Gemini", ["Работает только если вы сами включили его и ввели свой ключ Google. Тогда при непонятной команде или в разговоре («хочу поговорить») Инна отправляет в Google Gemini запись вашей фразы, распознанный текст, несколько последних реплик разговора, названия кнопок активного окна (без того, что вы вписали в поля) и, если вы просите пересказать страницу, её текст.","Эти данные обрабатывает Google по своим правилам. В бесплатном тарифе Google может использовать их для улучшения своих сервисов. Не говорите Gemini то, что хотите сохранить в тайне.","Ответы Gemini делает искусственный интеллект, они могут быть неточными."]),
  ("Телеграм", ["Работает только если вы подключили свой аккаунт. Сообщения и звонки идут через серверы Telegram, как в обычном приложении Telegram. Инна хранит вход в аккаунт на вашем компьютере и никому его не передаёт."]),
  ("Как удалить данные", ["Голосом: «Инна, забудь всё обо мне» стирает заметки Gemini, «Инна, забудь моё имя» стирает имя.","При удалении Инны стираются имя, ключ Gemini и вход в Телеграм. Остальные файлы можно удалить вручную вместе с папкой %APPDATA%\\VoiceAssist."]),
  ("Вопросы", ["Если у вас есть вопросы об этой политике, напишите автору: "+MAIL+". При изменениях новая редакция появится на этой странице."]),
 ])
T["uk"] = dict(
 title="Inna Talk, голосовий помічник для незрячих",
 tagline="Безкоштовний голосовий помічник для незрячих, слабозорих і літніх людей. Працює на Windows 7, 8, 10 і 11.",
 download="Завантажити Inna Talk", dlnote="Один інсталятор для 32- і 64-розрядної Windows. Інна оновлюється сама.",
 what="Що вміє Інна",
 features=["Керує комп'ютером голосом: вікна, папки, файли, флешки, диски.","Відкриває сайти, YouTube і фільми, читає сторінки вголос.","Читає книжки й документи, вмикає радіо, нагадує про ліки.","Погода й новини вашого міста.","Телеграм голосом: читає повідомлення, надсилає відповіді, телефонує.","Основні команди працюють без інтернету. За бажанням можна підключити Gemini."],
 langs_now="Мови: українська, російська, англійська (США і Велика Британія). Німецька та італійська готуються.",
 guide="Інструкція", guidetext="Повна інструкція мовою, яку ви оберете, з'являється на робочому столі після встановлення.", guidelink="",
 privacy="Політика конфіденційності", license="Ліцензія", contact="Зв'язок з автором",
 author="Автор: Іван Захаров", free="Інна безкоштовна для користувачів. Усі права на програму належать автору.",
 back="На головну",
 p_title="Політика конфіденційності Inna Talk", p_date="Редакція від 1 січня 2027 року.",
 p=[
  ("Коротко", ["Автор Інни не збирає ваші дані. У Інни немає власних серверів, реклами та стеження за користувачами. Усе, що Інна запам'ятовує, зберігається лише на вашому комп'ютері.","Розпізнавання мовлення і голос Інни працюють на самому комп'ютері. У звичайному режимі ваш голос нікуди не надсилається."]),
  ("Що зберігається на комп'ютері", ["У папці %APPDATA%\\VoiceAssist: налаштування й обрана мова, ваше ім'я, якщо ви його назвали, нагадування й закладки книжок, список останніх розпізнаних команд (для пошуку помилок), ключ Gemini, якщо ви його ввели, нотатки для розмов з Gemini (не більше 30 коротких нотаток і 6 останніх реплік), вхід у Телеграм і список контактів, якщо ви підключили Телеграм.","Звіт про роботу Інни створюється лише на ваше прохання і зберігається файлом на робочому столі. Сам він нікуди не надсилається."]),
  ("Що надсилається в інтернет", ["Лише те, що потрібно для ваших команд:","Приблизне місцезнаходження за інтернет-адресою (сервіс ipwho.is), щоб знати ваше місто для погоди й новин.","Погода: назва міста або координати надсилаються в Open-Meteo.","Новини: запит новин для вашої країни в Google Новини.","Радіо: список станцій з каталогу Radio Browser, звук із сайту обраної станції.","Оновлення: раз на день Інна питає GitHub, чи є нова версія, і завантажує її звідти. Звідти ж завантажуються голоси інших мов.","Сайти, які ви попросили відкрити, відкриваються у вашому браузері за їхніми правилами.","Якщо сайт не відкривається, Інна питає його адресу в Google DNS або Cloudflare."]),
  ("Режим Gemini", ["Працює лише якщо ви самі його ввімкнули й ввели свій ключ Google. Тоді при незрозумілій команді або в розмові Інна надсилає в Google Gemini запис вашої фрази, розпізнаний текст, кілька останніх реплік розмови, назви кнопок активного вікна (без того, що ви вписали в поля) і, якщо ви просите переказати сторінку, її текст.","Ці дані обробляє Google за своїми правилами. У безкоштовному тарифі Google може використовувати їх для покращення своїх сервісів. Не кажіть Gemini того, що хочете зберегти в таємниці.","Відповіді Gemini створює штучний інтелект, вони можуть бути неточними."]),
  ("Телеграм", ["Працює лише якщо ви підключили свій акаунт. Повідомлення й дзвінки йдуть через сервери Telegram, як у звичайному застосунку Telegram. Інна зберігає вхід в акаунт на вашому комп'ютері й нікому його не передає."]),
  ("Як видалити дані", ["Голосом: «Інно, забудь усе про мене» стирає нотатки Gemini, «Інно, забудь моє ім'я» стирає ім'я.","Під час видалення Інни стираються ім'я, ключ Gemini і вхід у Телеграм. Інші файли можна видалити вручну разом із папкою %APPDATA%\\VoiceAssist."]),
  ("Питання", ["Якщо у вас є питання щодо цієї політики, напишіть автору: "+MAIL+". У разі змін нова редакція з'явиться на цій сторінці."]),
 ])
T["en"] = dict(
 title="Inna Talk, a voice assistant for blind people",
 tagline="A free voice assistant for blind, visually impaired and elderly people. Works on Windows 7, 8, 10 and 11.",
 download="Download Inna Talk", dlnote="One installer for 32-bit and 64-bit Windows. Inna updates herself.",
 what="What Inna can do",
 features=["Controls the computer by voice: windows, folders, files, USB drives, discs.","Opens websites, YouTube and films, reads pages aloud.","Reads books and documents, plays radio, reminds you about your pills.","Weather and news for your town.","Telegram by voice: reads messages, sends replies, makes calls.","The main commands work offline. Gemini can be added if you wish."],
 langs_now="Languages: English (US and UK), Ukrainian, Russian. German and Italian are on the way.",
 guide="Guide", guidetext="The full guide in the language you choose appears on the desktop after installation.", guidelink="",
 privacy="Privacy policy", license="License", contact="Contact the author",
 author="Author: Ivan Zakharov", free="Inna is free for users. All rights to the program belong to the author.",
 back="Home",
 p_title="Inna Talk privacy policy", p_date="Version of 1 January 2027.",
 p=[
  ("In short", ["The author of Inna does not collect your data. Inna has no servers of its own, no ads and no tracking. Everything Inna remembers stays on your computer.","Speech recognition and Inna's voice run on the computer itself. In the normal mode your voice is not sent anywhere."]),
  ("What is stored on your computer", ["In the folder %APPDATA%\\VoiceAssist: settings and the chosen language, your name if you told it, reminders and book bookmarks, a list of the latest recognized commands (to find mistakes), your Gemini key if you entered one, notes for conversations with Gemini (at most 30 short notes and the last 6 replies), your Telegram login and contact list if you connected Telegram.","A report on how Inna works is created only when you ask for it and is saved as a file on the desktop. It is never sent anywhere by itself."]),
  ("What goes to the internet", ["Only what your commands need:","Your approximate location from your internet address (ipwho.is), to know your town for weather and news.","Weather: the town name or coordinates are sent to Open-Meteo.","News: a news request for your country to Google News.","Radio: the station list from the Radio Browser directory, the sound from the chosen station's site.","Updates: once a day Inna asks GitHub whether there is a new version and downloads it from there. Voices for other languages come from there too.","Websites you ask to open are opened in your browser under their own rules.","If a website does not open, Inna asks Google DNS or Cloudflare for its address."]),
  ("Gemini mode", ["It works only if you turned it on yourself and entered your own Google key. Then, when a command is not understood or in a conversation, Inna sends Google Gemini the recording of your phrase, the recognized text, the last few lines of the conversation, the names of buttons in the active window (not what you typed into fields) and, if you ask for a page summary, the page text.","Google processes this data under its own terms. On the free tier Google may use it to improve its services. Do not tell Gemini anything you want to keep secret.","Gemini's answers are made by artificial intelligence and may be inaccurate."]),
  ("Telegram", ["It works only if you connected your account. Messages and calls go through Telegram's servers, as in the usual Telegram app. Inna keeps your login on your computer and does not share it with anyone."]),
  ("How to delete your data", ["By voice: \"Inna, forget everything about me\" erases the Gemini notes, \"Inna, forget my name\" erases your name.","Uninstalling Inna erases your name, the Gemini key and the Telegram login. Other files can be deleted by hand together with the folder %APPDATA%\\VoiceAssist."]),
  ("Questions", ["If you have questions about this policy, write to the author: "+MAIL+". If it changes, the new version will appear on this page."]),
 ])
T["de"] = dict(
 title="Inna Talk, ein Sprachassistent für blinde Menschen",
 tagline="Ein kostenloser Sprachassistent für blinde, sehbehinderte und ältere Menschen. Läuft unter Windows 7, 8, 10 und 11.",
 download="Inna Talk herunterladen", dlnote="Ein Installationsprogramm für 32- und 64-Bit-Windows. Inna aktualisiert sich selbst.",
 what="Was Inna kann",
 features=["Steuert den Computer per Sprache: Fenster, Ordner, Dateien, USB-Sticks, CDs.","Öffnet Webseiten, YouTube und Filme, liest Seiten vor.","Liest Bücher und Dokumente vor, spielt Radio, erinnert an Medikamente.","Wetter und Nachrichten für Ihren Ort.","Telegram per Sprache: liest Nachrichten vor, sendet Antworten, ruft an.","Die wichtigsten Befehle funktionieren ohne Internet. Auf Wunsch lässt sich Gemini hinzufügen."],
 langs_now="Inna spricht derzeit Englisch, Ukrainisch und Russisch. Deutsch kommt bald.",
 guide="Anleitung", guidetext="Die vollständige Anleitung erscheint nach der Installation auf dem Desktop.", guidelink="",
 privacy="Datenschutzerklärung", license="Lizenz", contact="Kontakt zum Autor",
 author="Autor: Ivan Zakharov", free="Inna ist für Nutzer kostenlos. Alle Rechte am Programm liegen beim Autor.",
 back="Startseite",
 p_title="Datenschutzerklärung von Inna Talk", p_date="Fassung vom 1. Januar 2027.",
 p=[
  ("Kurz gesagt", ["Der Autor von Inna sammelt keine Daten von Ihnen. Inna hat keine eigenen Server, keine Werbung und kein Tracking. Alles, was Inna sich merkt, bleibt auf Ihrem Computer.","Spracherkennung und Innas Stimme laufen auf dem Computer selbst. Im normalen Modus wird Ihre Stimme nirgendwohin gesendet."]),
  ("Was auf Ihrem Computer gespeichert wird", ["Im Ordner %APPDATA%\\VoiceAssist: Einstellungen und gewählte Sprache, Ihr Name, falls Sie ihn genannt haben, Erinnerungen und Lesezeichen in Büchern, eine Liste der zuletzt erkannten Befehle (zur Fehlersuche), Ihr Gemini-Schlüssel, falls eingegeben, Notizen für Gespräche mit Gemini (höchstens 30 kurze Notizen und die letzten 6 Antworten), Ihre Telegram-Anmeldung und Kontaktliste, falls Sie Telegram verbunden haben.","Ein Bericht über Innas Arbeit wird nur auf Ihren Wunsch erstellt und als Datei auf dem Desktop gespeichert. Er wird nie von selbst versendet."]),
  ("Was ins Internet geht", ["Nur das, was Ihre Befehle brauchen:","Ihr ungefährer Standort anhand Ihrer Internetadresse (ipwho.is), um Ihren Ort für Wetter und Nachrichten zu kennen.","Wetter: Ortsname oder Koordinaten gehen an Open-Meteo.","Nachrichten: eine Nachrichtenanfrage für Ihr Land an Google News.","Radio: die Senderliste aus dem Verzeichnis Radio Browser, der Ton von der Seite des gewählten Senders.","Updates: einmal täglich fragt Inna bei GitHub nach einer neuen Version und lädt sie von dort. Stimmen für andere Sprachen kommen ebenfalls von dort.","Webseiten, die Sie öffnen lassen, werden in Ihrem Browser nach deren eigenen Regeln geöffnet.","Lässt sich eine Seite nicht öffnen, fragt Inna Google DNS oder Cloudflare nach ihrer Adresse."]),
  ("Gemini-Modus", ["Er funktioniert nur, wenn Sie ihn selbst eingeschaltet und Ihren eigenen Google-Schlüssel eingegeben haben. Dann sendet Inna bei einem unverstandenen Befehl oder im Gespräch die Aufnahme Ihres Satzes, den erkannten Text, die letzten Zeilen des Gesprächs, die Namen der Schaltflächen im aktiven Fenster (nicht, was Sie in Felder eingegeben haben) und, wenn Sie eine Zusammenfassung wünschen, den Text der Seite an Google Gemini.","Google verarbeitet diese Daten nach eigenen Bedingungen. Im kostenlosen Tarif darf Google sie zur Verbesserung seiner Dienste nutzen. Sagen Sie Gemini nichts, was geheim bleiben soll.","Die Antworten von Gemini stammen von künstlicher Intelligenz und können ungenau sein."]),
  ("Telegram", ["Funktioniert nur, wenn Sie Ihr Konto verbunden haben. Nachrichten und Anrufe laufen über die Server von Telegram, wie in der normalen Telegram-App. Inna speichert Ihre Anmeldung auf Ihrem Computer und gibt sie an niemanden weiter."]),
  ("Daten löschen", ["Bei der Deinstallation werden Ihr Name, der Gemini-Schlüssel und die Telegram-Anmeldung gelöscht. Andere Dateien können Sie zusammen mit dem Ordner %APPDATA%\\VoiceAssist von Hand löschen. Sprachbefehle zum Löschen gibt es in jeder Sprache, siehe Anleitung."]),
  ("Fragen", ["Bei Fragen zu dieser Erklärung schreiben Sie dem Autor: "+MAIL+". Bei Änderungen erscheint die neue Fassung auf dieser Seite."]),
 ])
T["it"] = dict(
 title="Inna Talk, assistente vocale per persone cieche",
 tagline="Un assistente vocale gratuito per persone cieche, ipovedenti e anziane. Funziona su Windows 7, 8, 10 e 11.",
 download="Scarica Inna Talk", dlnote="Un solo programma di installazione per Windows a 32 e 64 bit. Inna si aggiorna da sola.",
 what="Cosa sa fare Inna",
 features=["Controlla il computer con la voce: finestre, cartelle, file, chiavette USB, dischi.","Apre siti, YouTube e film, legge le pagine ad alta voce.","Legge libri e documenti, accende la radio, ricorda le medicine.","Meteo e notizie della tua città.","Telegram con la voce: legge i messaggi, invia risposte, chiama.","I comandi principali funzionano senza internet. Su richiesta si può aggiungere Gemini."],
 langs_now="Per ora Inna parla inglese, ucraino e russo. L'italiano arriverà presto.",
 guide="Guida", guidetext="La guida completa appare sul desktop dopo l'installazione.", guidelink="",
 privacy="Informativa sulla privacy", license="Licenza", contact="Contatta l'autore",
 author="Autore: Ivan Zakharov", free="Inna è gratuita per gli utenti. Tutti i diritti sul programma appartengono all'autore.",
 back="Pagina principale",
 p_title="Informativa sulla privacy di Inna Talk", p_date="Versione del 1 gennaio 2027.",
 p=[
  ("In breve", ["L'autore di Inna non raccoglie i tuoi dati. Inna non ha server propri, pubblicità né tracciamento. Tutto ciò che Inna ricorda resta sul tuo computer.","Il riconoscimento vocale e la voce di Inna funzionano sul computer stesso. In modalità normale la tua voce non viene inviata da nessuna parte."]),
  ("Cosa viene salvato sul computer", ["Nella cartella %APPDATA%\\VoiceAssist: impostazioni e lingua scelta, il tuo nome se l'hai detto, promemoria e segnalibri dei libri, un elenco degli ultimi comandi riconosciuti (per trovare errori), la chiave Gemini se l'hai inserita, note per le conversazioni con Gemini (al massimo 30 brevi note e le ultime 6 risposte), l'accesso a Telegram e l'elenco dei contatti se hai collegato Telegram.","Un rapporto sul funzionamento di Inna viene creato solo su tua richiesta e salvato come file sul desktop. Non viene mai inviato da solo."]),
  ("Cosa va su internet", ["Solo ciò che serve ai tuoi comandi:","La tua posizione approssimativa dal tuo indirizzo internet (ipwho.is), per conoscere la tua città per meteo e notizie.","Meteo: il nome della città o le coordinate vengono inviati a Open-Meteo.","Notizie: una richiesta di notizie per il tuo paese a Google News.","Radio: l'elenco delle stazioni dal catalogo Radio Browser, l'audio dal sito della stazione scelta.","Aggiornamenti: una volta al giorno Inna chiede a GitHub se c'è una nuova versione e la scarica da lì. Anche le voci delle altre lingue arrivano da lì.","I siti che chiedi di aprire si aprono nel tuo browser secondo le loro regole.","Se un sito non si apre, Inna chiede il suo indirizzo a Google DNS o Cloudflare."]),
  ("Modalità Gemini", ["Funziona solo se l'hai attivata tu e hai inserito la tua chiave Google. Allora, quando un comando non è capito o durante una conversazione, Inna invia a Google Gemini la registrazione della tua frase, il testo riconosciuto, le ultime righe della conversazione, i nomi dei pulsanti della finestra attiva (non ciò che hai scritto nei campi) e, se chiedi un riassunto, il testo della pagina.","Google tratta questi dati secondo i propri termini. Nel piano gratuito Google può usarli per migliorare i suoi servizi. Non dire a Gemini ciò che vuoi tenere segreto.","Le risposte di Gemini sono create dall'intelligenza artificiale e possono essere imprecise."]),
  ("Telegram", ["Funziona solo se hai collegato il tuo account. Messaggi e chiamate passano dai server di Telegram, come nella normale app Telegram. Inna conserva l'accesso sul tuo computer e non lo condivide con nessuno."]),
  ("Come cancellare i dati", ["Disinstallando Inna vengono cancellati il tuo nome, la chiave Gemini e l'accesso a Telegram. Gli altri file si possono cancellare a mano insieme alla cartella %APPDATA%\\VoiceAssist. I comandi vocali per cancellare sono nella guida."]),
  ("Domande", ["Per domande su questa informativa scrivi all'autore: "+MAIL+". In caso di modifiche la nuova versione apparirà su questa pagina."]),
 ])

CSS = """:root{--bg:#0b0d12;--card:#151924;--line:#262c3b;--text:#f3f5f8;--muted:#b7bfcc;--accent:#ffd54a;--link:#9fd0ff}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:radial-gradient(1200px 600px at 80% -10%,#1d2540 0,var(--bg) 60%);color:var(--text);font-family:"Segoe UI",Roboto,Arial,sans-serif;font-size:19px;line-height:1.6}
a{color:var(--link)}a:focus-visible,.btn:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
.wrap{max-width:980px;margin:0 auto;padding:0 24px}
header.top{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;padding:20px 0}
.brand{display:flex;align-items:center;gap:12px;font-weight:700;font-size:24px;color:var(--text);text-decoration:none}
.eq{display:inline-flex;align-items:flex-end;gap:4px;height:28px}
.eq i{display:block;width:5px;background:#fff;border-radius:3px;box-shadow:0 1px 3px #000;animation:eq 1.2s ease-in-out infinite}
.eq i:nth-child(1){height:40%;animation-delay:-.2s}.eq i:nth-child(2){height:90%;animation-delay:-.5s}.eq i:nth-child(3){height:60%;animation-delay:-.8s}.eq i:nth-child(4){height:100%;animation-delay:-.1s}.eq i:nth-child(5){height:50%;animation-delay:-.6s}
@keyframes eq{0%,100%{transform:scaleY(.45)}50%{transform:scaleY(1)}}
@media (prefers-reduced-motion:reduce){.eq i{animation:none}}
nav.lang{display:flex;flex-wrap:wrap;gap:6px}
nav.lang a,nav.lang span{padding:6px 12px;border-radius:999px;border:1px solid var(--line);text-decoration:none;font-size:16px;color:var(--muted)}
nav.lang span{background:var(--text);color:var(--bg);border-color:var(--text);font-weight:600}
.hero{padding:56px 0 40px}
.hero h1{font-size:clamp(34px,5vw,54px);line-height:1.1;margin:0 0 18px;letter-spacing:-.5px}
.hero p.lead{font-size:22px;color:var(--muted);max-width:720px;margin:0 0 28px}
.btn{display:inline-block;background:var(--accent);color:#111;font-weight:700;font-size:24px;padding:16px 30px;border-radius:14px;text-decoration:none;box-shadow:0 8px 30px rgba(255,213,74,.25)}
.btn:hover{transform:translateY(-1px)}
.note{color:var(--muted);font-size:17px;margin-top:14px}
section{padding:28px 0}h2{font-size:28px;margin:0 0 18px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;list-style:none;padding:0;margin:0}
.grid li{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px 22px}
.panel{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px 24px}
.doc h2{font-size:24px;margin-top:34px}.doc ul{padding-left:22px}
.tbl{overflow-x:auto}table{border-collapse:collapse;width:100%;margin:12px 0 22px;font-size:17px}th,td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}th{background:var(--card)}code{background:var(--card);padding:1px 6px;border-radius:6px;word-break:break-all}.doc h3{font-size:21px;margin-top:26px}figure{margin:14px 0 24px}figure img{max-width:100%;height:auto;border:1px solid var(--line);border-radius:12px;background:#fff}
footer{margin-top:40px;border-top:1px solid var(--line);padding:22px 0 40px;color:var(--muted);font-size:16px}
footer a{margin-right:16px}"""

def page(code, prefix, title, body, t):
    nav = "".join('<a href="{}{}" lang="{}" hreflang="{}">{}</a>'.format(prefix, p, c, c, n) if c != code else '<span lang="{}" aria-current="true">{}</span>'.format(c, n) for c, n, p in LANGS)
    home = "index.html"
    return ('<!DOCTYPE html>\n<html lang="{code}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>{title}</title><meta name="description" content="{desc}"><style>{css}</style></head><body>\n'
            '<div class="wrap"><header class="top"><a class="brand" href="{home}"><span class="eq" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span>Inna Talk</a>'
            '<nav class="lang" aria-label="Language">{nav}</nav></header>\n<main>\n{body}\n</main>\n'
            '<footer>{author} · <a href="mailto:{mail}">{mail}</a><br><a href="{home}">Inna Talk</a><a href="guide.html">{gd}</a><a href="privacy.html">{priv}</a>'
            '<a href="https://github.com/IvanZakharov77/vega/blob/main/LICENSE">{lic}</a></footer></div>\n</body></html>\n').format(
            code=code, title=html.escape(title), desc=html.escape(t["tagline"]), css=CSS, home=home, nav=nav, body=body,
            author=html.escape(t["author"]), mail=MAIL, priv=html.escape(t["privacy"]), lic=html.escape(t["license"]), gd=html.escape(t["guide"]))

e = html.escape
XL = {"ru":("Полная инструкция на сайте","Как подключить Gemini","Как подключить Телеграм"),"uk":("Повна інструкція на сайті","Як підключити Gemini","Як підключити Телеграм"),"en":("Full guide on this site","How to connect Gemini","How to connect Telegram"),"de":("Vollständige Anleitung","Gemini verbinden","Telegram verbinden"),"it":("Guida completa","Come collegare Gemini","Come collegare Telegram")}
for code, name, path in LANGS:
    t = T[code]
    prefix = "../" if path else ""
    d = os.path.join(OUT, path)
    os.makedirs(d, exist_ok=True)
    body = ('<section class="hero"><h1>{h}</h1><p class="lead">{tag}</p><a class="btn" href="{dl}">{dlt}</a><p class="note">{note}</p></section>'
            '<section><h2>{what}</h2><ul class="grid">{feat}</ul><p class="note">{langs}</p></section>'
            '<section><div class="panel"><h2>{guide}</h2><p>{gt}{gl}</p><ul><li><a href="guide.html">{g1}</a></li><li><a href="gemini.html">{g2}</a></li><li><a href="telegram.html">{g3}</a></li></ul></div></section>'
            '<section><div class="panel"><h2>{priv}</h2><p><a href="privacy.html">{priv}</a></p><h2>{lic}</h2><p>{free} <a href="https://github.com/IvanZakharov77/vega/blob/main/LICENSE">LICENSE</a></p>'
            '<h2>{contact}</h2><p><a href="mailto:{mail}">{mail}</a></p></div></section>').format(
        h=e(t["title"]), tag=e(t["tagline"]), dl=DL, dlt=e(t["download"]), note=e(t["dlnote"]), what=e(t["what"]),
        feat="".join("<li>{}</li>".format(e(f)) for f in t["features"]), langs=e(t["langs_now"]), guide=e(t["guide"]),
        gt=e(t["guidetext"]), gl=(' <a href="{}">{}</a>'.format(PDF, e(t["guidelink"])) if t["guidelink"] else ""),
        priv=e(t["privacy"]), lic=e(t["license"]), free=e(t["free"]), contact=e(t["contact"]), mail=MAIL,
        g1=e(XL[code][0]), g2=e(XL[code][1]), g3=e(XL[code][2]))
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(code, prefix, t["title"], body, t))
    pb = '<div class="doc"><p><a href="index.html">{}</a></p>\n<h1>{}</h1>\n<p>{}</p>\n'.format(e(t["back"]), e(t["p_title"]), e(t["p_date"]))
    for h, paras in t["p"]:
        pb += "<h2>{}</h2>\n".format(e(h))
        if len(paras) > 2 and paras[0].endswith(":"):
            pb += "<p>{}</p>\n<ul>{}</ul>\n".format(e(paras[0]), "".join("<li>{}</li>".format(e(x)) for x in paras[1:]))
        else:
            pb += "".join("<p>{}</p>\n".format(e(x)) for x in paras)
    open(os.path.join(d, "privacy.html"), "w", encoding="utf-8").write(page(code, prefix, t["p_title"], pb + "</div>", t))

import re
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src")
X = {
 "ru": dict(docs="Инструкции", guide_t="Полная инструкция", gem_t="Как подключить Gemini", tg_t="Как подключить Телеграм", note_en=""),
 "uk": dict(docs="Інструкції", guide_t="Повна інструкція", gem_t="Як підключити Gemini", tg_t="Як підключити Телеграм", note_en=""),
 "en": dict(docs="Guides", guide_t="Full guide", gem_t="How to connect Gemini", tg_t="How to connect Telegram", note_en=""),
 "de": dict(docs="Anleitungen", guide_t="Vollständige Anleitung", gem_t="Gemini verbinden", tg_t="Telegram verbinden", note_en="Die deutsche Anleitung erscheint mit der deutschen Version von Inna. Bis dahin steht hier die englische."),
 "it": dict(docs="Guide", guide_t="Guida completa", gem_t="Come collegare Gemini", tg_t="Come collegare Telegram", note_en="La guida in italiano arriverà con la versione italiana di Inna. Fino ad allora qui c'è quella inglese."),
}

def inline(s):
    out, pos = [], 0
    for m in re.finditer(r"`([^`]+)`|\[([^\]]+)\]\(([^)\s]+)\)|(https?://[^\s<>()«»]+[^\s<>()«».,;:!?])", s):
        out.append(html.escape(s[pos:m.start()]))
        if m.group(1): out.append("<code>{}</code>".format(html.escape(m.group(1))))
        elif m.group(2): out.append('<a href="{}">{}</a>'.format(html.escape(m.group(3)), html.escape(m.group(2))))
        else: out.append('<a href="{0}">{0}</a>'.format(html.escape(m.group(4))))
        pos = m.end()
    out.append(html.escape(s[pos:]))
    return "".join(out)

def md(text, prefix=""):
    lines = [l for l in text.replace("\r", "").split("\n") if "{{VERSION}}" not in l]
    h, i, n = [], 0, 0
    while i < len(lines):
        l = lines[i].rstrip()
        if not l.strip(): i += 1; continue
        m = re.match(r"^(#{1,4}) (.+)$", l)
        if m:
            n += 1; lvl = len(m.group(1))
            h.append('<h{0} id="s{1}">{2}</h{0}>'.format(lvl, n, inline(m.group(2)))); i += 1; continue
        mi = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", l)
        if mi:
            h.append('<figure><img src="{}{}" alt="{}" loading="lazy"></figure>'.format(prefix, html.escape(mi.group(2)), html.escape(mi.group(1)))); i += 1; continue
        if l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.match(r"^:?-+:?$", c) for c in cells): rows.append(cells)
                i += 1
            h.append('<div class="tbl"><table><thead><tr>{}</tr></thead><tbody>{}</tbody></table></div>'.format(
                "".join("<th>{}</th>".format(inline(c)) for c in rows[0]),
                "".join("<tr>{}</tr>".format("".join("<td>{}</td>".format(inline(c)) for c in r)) for r in rows[1:])))
            continue
        if re.match(r"^(- |\d+\. )", l):
            tag = "ol" if re.match(r"^\d+\. ", l) else "ul"; items = []
            while i < len(lines) and re.match(r"^(- |\d+\. )", lines[i]):
                items.append(re.sub(r"^(- |\d+\. )", "", lines[i].rstrip())); i += 1
            h.append("<{0}>{1}</{0}>".format(tag, "".join("<li>{}</li>".format(inline(x)) for x in items))); continue
        if l.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i].lstrip("> ").rstrip()); i += 1
            h.append('<div class="panel">{}</div>'.format("".join("<p>{}</p>".format(inline(x)) for x in buf if x))); continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,4} |\||- |\d+\. |>)", lines[i]):
            buf.append(lines[i].strip()); i += 1
        h.append("<p>{}</p>".format("<br>".join(inline(x) for x in buf)))
    return "\n".join(h)

def src(code, name):
    for c in (code, "en"):
        f = os.path.join(SRC, c, name)
        if os.path.exists(f): return open(f, encoding="utf-8-sig").read(), c
    return "", "en"

for code, lname, path in LANGS:
    t, x = T[code], X[code]
    prefix = "../" if path else ""
    d = os.path.join(OUT, path)
    for fname, key, title in (("guide.md", "guide.html", x["guide_t"]), ("gemini.md", "gemini.html", x["gem_t"]), ("telegram.md", "telegram.html", x["tg_t"])):
        text, used = src(code, fname)
        body = '<div class="doc"><p><a href="index.html">{}</a></p>\n'.format(html.escape(t["back"]))
        if used != code and x["note_en"]:
            body += '<p class="note">{}</p>\n'.format(html.escape(x["note_en"]))
        body += '<div lang="{}">{}</div></div>'.format(used, md(text, prefix))
        open(os.path.join(d, key), "w", encoding="utf-8").write(page(code, prefix, title, body, t))

open(os.path.join(OUT, ".nojekyll"), "w").close()
