# Chiffrement de Vigenère et Analyse de Kasiski

## 📝 Description

Ce projet implémente le chiffrement de Vigenère ainsi qu'une analyse de Kasiski pour la cryptanalyse. Il propose une interface utilisateur interactive en ligne de commande avec des menus colorés et une gestion intuitive des entrées.

![Capture d'écran du menu principal](imagesREADME/menu.png)

## 🚀 Fonctionnalités

### 1. Chiffrement de Vigenère

- Supporte les lettres majuscules et minuscules, les chiffres et la ponctuation basique
- Saisie directe ou lecture depuis un fichier
- Interface utilisateur colorée et intuitive

![Capture d'écran du chiffrement](imagesREADME/menu_chiffrement.png)

### 2. Déchiffrement de Vigenère

- Déchiffrement avec la même clé
- Préserve la casse et la ponctuation
- Validation des entrées

![Capture d'écran du déchiffrement](imagesREADME/menu_dechiffrement.png)

### 3. Analyse de Kasiski

- Détection automatique de la longueur probable de la clé
- Analyse des répétitions dans le texte
- Affichage des résultats détaillés

![Capture d'écran de l'analyse Kasiski](imagesREADME/menu_kasiski.png)

### 4. Documentation et Aide

- Règles détaillées pour chaque fonction
- Instructions claires et exemples
- Messages d'erreur explicites et colorés

![Capture d'écran du menu des règles](imagesREADME/regles.png)

## 💻 Installation

1. Clonez ce dépôt :
```bash
git clone [URL_DU_REPO](https://github.com/Bessastien/Vigenere_Kasiski_Console)
cd Vigenere_Kasiski_Console
```

2. Installez les dépendances :
```bash
pip install colorama
```

## 🎯 Utilisation

1. Lancez le programme :
```bash
python main.py
```

2. Utilisez les menus numérotés pour naviguer :
   - 1️⃣ Chiffrement de Vigenère
   - 2️⃣ Déchiffrement de Vigenère
   - 3️⃣ Analyse de Kasiski
   - 4️⃣ Règles et aide
   - 5️⃣ Quitter

## 🌟 Exemples

### Exemple de Chiffrement

```
Texte : Hello, World!
Clé : SECRET
Résultat : Zin2sOQ0q8pwK
```
![Capture d'écran de l'exemple de chiffrement](imagesREADME/chiffrement_vigenere.png)

### Exemple d'Analyse Kasiski

```
Texte chiffré : 
    XNRDGQZUDN KOPIZTTMRT LKGXPNRLBA OEDFTRBXZA VRRPKQIMAG FRLBNYHCIY
    SBGZPLPSLA OZRLLDHAZT TSKUGGURHI UEFPGZCECA WBGOZSKHDB JACOKTDZMQ
    IWVANVKEHE JIQBNQRRPP WWMDPPYIFI RSDRZTKUYF WEDSHTBQHB LTLVYFTAUE
    AXRAXTNEDS TQHSVSLVZT TIIIPXRQBE ETDBOACEME QBNAJGYTKM MAPLYAVJKQ
    CTYEVISQIH VMHBNASSRN GBKOWNZQXM YAUCIYSBGZ PLPSLANMKE THDVMQSDIA
    VBOOPLCYWP XAJGYTKMNU HTFRBWLOGY GTROXMEHPA GIVFXNXTRQ TOGERSLVMO
    GYGTROXMEH ZCFWSBAEOI WGXMCGZNJN XABTYESMTM CDGASMXYTT YOGAURIHVP
    DAZFWRFUJP SMRHZNHARU ZEKHHJXUII JHEWSNTSRN GKUXDSJUVK UYEUKEUAGF
    QLVTFPRQNP RRNQTIDRCD ZIXUXTFTKM SMIHVMDBOO PLCYDLBMCC VDFWSBJTVR
    LHKPHCYEPM YAUTYESZKE TNKMHBNASS WOUJXQPKZN JUUPTRECUG VFDSPSWMSE
    DFKEQQTHDL MEVWRHXNXC DZKRJLCYFW TEIRLCWMJB GOSLHUYUCP LRHUGFWEDA
    WQIEIHVBHA ZWCONNEMOZ VIETHOKDUA TTRZOLPTZO Q
Longueurs probables de clé : [7]
```
![Capture d'écran de l'exemple Kasiski](imagesREADME/analyse_kasiski.png)

## 🛠️ Structure du Projet

```
TP1/
├── vigenere/
│   ├── chiffrement.py
│   └── dechiffrement.py
├── kasiski/
│   └── kasiski.py
├── commun/
│   ├── outils.py
│   ├── style.py
│   └── regles.py
└── main.py
```

## ⚙️ Configuration

Le programme utilise plusieurs éléments configurables :

- Caractères acceptés (définis dans `outils.py`)
- Styles et couleurs (définis dans `style.py`)
- Messages et règles (définis dans `regles.py`)

## 🎨 Interface Utilisateur

L'interface utilise un système de couleurs pour une meilleure lisibilité :

- 🔷 Cyan : Titres
- 🟣 Magenta : Options de menu
- 🔴 Rouge : Messages d'erreur
- 🟢 Vert : Messages de succès
- 🟡 Jaune : Informations
- 🔵 Bleu : Invites de saisie

## 📝 Développeurs

Nina FRANCAIS \ Sébastien DABERT
