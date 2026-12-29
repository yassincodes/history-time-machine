# قرطاج كاملة

رحلة بالزمن من أول المدينة لآخرها: وثيقة لكل معلم، ونفس الأرقام بتنبنى بالـ3D.

- `LIST.md`: القائمة الثابتة، وكم خلص من كم.
- `doc/`: الوثيقة، ملف لكل عصر. كل معلومة معها رابطها والجملة اللي طلعت منها.
- `data/`: الأصل اللي بنكتب فيه. `list.txt` القائمة، `facts-*.txt` المعلومات، `pages.txt` أسماء الصفحات المختصرة.
- `pages/`: نسخة محفوظة من كل صفحة قريناها (ويكيبيديا، CC BY-SA 4.0، ونص المؤلفين الأصليين) وبيانات Wikidata (CC0).
- `pages/web/` و`pages/ohm/`: من تقارير الحفريات والدراسات ومن OpenHistoricalMap محفوظة بس الجمل والأرقام اللي استعملناها، والروابط بـ`pages/web.tsv`. من مقالات Persée قرينا الصفحة الأولى بس، لأن الموقع بيعرض هيك للبرامج.
- `tools/build.py`: بيكتب الوثيقة وبيفحصها. الجملة المقتبسة بياخدها البرنامج من الصفحة نفسها، فما بصير نقتبس جملة مش موجودة.

    python3 carthage/tools/build.py

## الـ3D

ثلاث مشاهد ورا بعض: `scene_punic.py` (814 لـ30 ق.م)، `scene_roman.py` (29 ق.م لـ900)، `scene_modern.py` (901 لـ2026). `tools/shoot.js` بيصوّر، والصور بـ`pictures/`. المتخيَّل من كل معلم مكتوب بـ`data/models.txt` وبيطلع بالوثيقة، والمهم منه بصفحة About.

## القواعد

- المعلومة من الصفحة، مش من الذاكرة. اللي ما لقيناه مكتوب «دوّرت وما لقيت».
- إذا المصادر مختلفة، الرقمين مكتوبين.
- حدود القائمة: مدينة قرطاج، وأسوارها على البرزخ، والقناة اللي بتسقيها، ومقبرة قمرت اليهودية لأن المصدر بيحسبها لأهل قرطاج. سيدي بوسعيد والمرسى وحلق الوادي مدن لحالها، مش بالقائمة.
- `site/atlas` أرشيف قديم. ولا معلومة هون مأخوذة منه.

## In English, for an agent

`data/list.txt` is the fixed list. To finish a landmark add a block to `data/facts-<era>.txt`: `[ID] Q-number done`, then lines `field: value in Arabic ~ page key ~ a few exact words from the page`. Then run the build; it refuses words that are not in the page. `imagined:` says what in the 3D model is a guess.
