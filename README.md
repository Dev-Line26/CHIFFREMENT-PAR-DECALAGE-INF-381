# Chiffrement par décalage (chiffre de César)

Ce projet pédagogique présente le chiffrement par décalage, aussi appelé
chiffre de César. Il permet de chiffrer et déchiffrer un texte, d'essayer
toutes les clés possibles et d'estimer une clé à partir de la fréquence des
lettres.

> **Attention :** le chiffre de César est facile à casser et ne protège pas
> réellement les informations. Il est utilisé ici à des fins d'apprentissage,
> et non pour sécuriser des données.

## Principe

Chaque lettre est remplacée par une lettre située `k` positions plus loin dans
l'alphabet. Le calcul se fait modulo 26 afin de revenir au début de l'alphabet
après `Z` ou `z` :

- Chiffrement : `C = (P + k) mod 26`
- Déchiffrement : `P = (C - k) mod 26`

Par exemple, avec la clé `3`, `ABC` devient `DEF`. Il existe 26 clés possibles
(de `0` à `25`), dont la clé `0` ne change pas le texte.

Le programme décale uniquement les lettres ASCII `A-Z` et `a-z`. Il conserve
la casse et laisse inchangés les espaces, la ponctuation, les chiffres et les
lettres accentuées. Les clés négatives ou supérieures à 25 sont également
acceptées et ramenées automatiquement dans l'intervalle de l'alphabet.

## Prérequis

- Python 3
- Aucune dépendance externe (le code utilise uniquement la bibliothèque standard)

## Lancer le programme

Depuis le dossier du projet, exécutez :

```bash
python cesar.py
```

Le menu propose les opérations suivantes :

1. **Chiffrer** : saisir un texte et une clé entière.
2. **Déchiffrer** : saisir un texte chiffré et la clé utilisée.
3. **Force brute** : afficher les 26 déchiffrements possibles. Repérez celui
   qui forme une phrase lisible.
4. **Analyse de fréquence** : estimer la clé en supposant que la lettre la plus
   fréquente du texte chiffré correspond à `E`.
0. **Quitter**.

L'analyse de fréquence est une heuristique : elle donne de meilleurs résultats
sur un texte français assez long et ne garantit pas de trouver la bonne clé.
Pour un texte court ou d'une autre langue, la force brute peut être plus utile.

## Utiliser les fonctions

Les fonctions peuvent aussi être importées depuis `cesar.py` :

```python
from cesar import chiffrer, dechiffrer, force_brute, cle_par_frequence

message_chiffre = chiffrer("Bonjour !", 3)
print(message_chiffre)  # Erqmrxu !
print(dechiffrer(message_chiffre, 3))  # Bonjour !

possibilites = force_brute("OH FKLIIUHPHQW HV IDFLOH")
cle_probable = cle_par_frequence("OH FKLIIUHPHQW HV IDFLOH")
```

`cle_par_frequence` renvoie `None` si le texte ne contient aucune lettre ASCII.
Sinon, elle renvoie une clé estimée, qui peut être passée à `dechiffrer`.

## Fichiers

- `cesar.py` : fonctions de chiffrement, déchiffrement, force brute, analyse de
  fréquence et menu interactif.
- `test_cesar.py` : tests des opérations principales et de leurs cas limites.

Pour lancer les tests :

```bash
python test_cesar.py
```
