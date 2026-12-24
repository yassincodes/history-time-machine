# Translation into English
Each source file work/tr/<file>.json is a JSON array of short Arabic strings (labels, notes, ruler names, events, sources' remarks) from a walkable 3D history site. Write work/tr/en/<file>.json: a JSON array of the same length and order with the English text.
- Natural, plain, short English for the general public, British spelling not needed (use American). Same facts, numbers, years and degree of certainty; add and drop nothing. "سنة 447 ق.م" is "447 BC"; years after Christ without AD unless unclear; centuries as "12th century".
- Names of rulers, places, buildings, peoples: the usual English forms (Harun al-Rashid, Nebuchadnezzar II, Hagia Sophia, Hadrian's Library), never back-transliterations. If unsure of a ruler's usual English form, look it up in the matching English name in the city's JSON sources or search once.
- Titles alone: "الإمبراطور" -> "Emperor", "الخليفة" -> "Caliph", "الملك" -> "King".
- Labels (one to four words) in sentence case: "Great Mosque", "Ishtar Gate". No em dashes, no exclamation marks. "غير معروف" -> "Unknown". Text that speaks of the scene stays first person plural or neutral ("The distances between landmarks are shortened").
- No Arabic letters may remain. Neutral wording on contested subjects.
Check at the end: python3 tests/chk_tr.py <file name> .
