# MAX YOU — исходники изменений (база: ru.oneme.app 26.44.1, versionCode 6954)
Оригинал SHA-256: 3673f5f63628725a09d4365099368dc51cf95b62f8512689c3b17555b7a5262e

1. `apktool d orig.apk -o dec`
2. `python3 -I recolor.py dec/smali/gre.smali` — перекраска палитр (класс gre, <clinit>, 20 тем):
   тёмные нейтрали -> фиолетово-чёрные (оттенок 252°), синий акцент (195–240°) -> фиолетовый (258°). 2435 констант.
3. Строка `oneme_app_name` -> "MAX YOU" во всех values*/strings.xml.
4. `res/values-night/colors.xml`: launch_background = #ff090812.
5. В `res/values/attrs.xml` добавить `<attr name="state_dragged" format="boolean" />` (иначе aapt2 не линкует).
6. `apktool b dec -o unsigned.apk`, затем zipalign + подпись v1/v2/v3 своим ключом (uber-apk-signer 1.3.0).
Пакет `ru.oneme.app` и код не менялись, кроме констант цвета.
