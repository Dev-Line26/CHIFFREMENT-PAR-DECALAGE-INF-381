"""Outils de chiffrement et de cryptanalyse par décalage (chiffre de César)."""

from collections import Counter


def decaler(texte, k):
    """Décale les lettres ASCII de ``texte`` de ``k`` positions.

    Les majuscules et minuscules conservent leur casse. Les autres caractères,
    notamment les espaces, la ponctuation, les chiffres et les lettres accentuées,
    sont copiés sans modification.
    """
    resultat = []
    for c in texte:
        if c.isascii() and c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            # Le modulo ramène le résultat dans l'alphabet, même pour une clé négative.
            resultat.append(chr((ord(c)-base + k)%26 + base))
        else:
            resultat.append(c)
    return "".join(resultat)


def chiffrer(texte, k):
    """Chiffre ``texte`` en décalant chaque lettre de ``k`` positions."""
    return decaler(texte, k)


def dechiffrer(texte, k):
    """Déchiffre ``texte`` en appliquant le décalage inverse de ``k``."""
    return decaler(texte, -k)


def force_brute(texte):
    """Renvoie les 26 déchiffrements possibles sous la forme ``(clé, texte)``."""
    return [(k, dechiffrer(texte, k)) for k in range(26)]


def cle_par_frequence(texte, lettre_frequente="E"):
    """Estime la clé en supposant que la lettre la plus fréquente vaut ``E``.

    Cette heuristique convient surtout aux textes suffisamment longs en français.
    Renvoie ``None`` si le texte ne contient aucune lettre ASCII.
    """
    lettres=[c.upper() for c in texte if c.isascii() and c.isalpha()]
    if not lettres:
        return None
    plus_frequente= Counter(lettres).most_common(1)[0][0]
    return (ord(plus_frequente) - ord(lettre_frequente.upper()))%26


def menu():
    """Affiche le menu interactif et traite les choix de l'utilisateur."""
    while True:
        print("\n== Chiffrement par décalage ==")
        print("1. Chiffrer\n2. Déchiffrer\n3. Force brute\n4. Analyse de fréquence\n0. Quitter")
        choix= input("choix : ").strip()
        if choix == "0":
            break
        if choix not in{"1", "2", "3", "4"}:
            print("Choix invalide")
            continue
       
        if choix in {"1","2"}:
            try:
                texte = input("Texte : ")
                k=int(input("cle (entier): "))
            except ValueError:
                print("La cle doit etre un entier.")
                continue
            
            print("Resultat:", (chiffrer if choix == "1" else dechiffrer)(texte , k))
        elif choix == "3":
            texte = input("Texte : ")
            for k, t in force_brute(texte):
                print(f"k={k:2d} : {t}")
        else:
            texte = input("Texte : ")
            k= cle_par_frequence(texte)
            if k is None:
                print("Aucune lettre a analyser.")
            else:
                print(f"Cle probable: {k}")
                print("Texte probable :", dechiffrer(texte ,k))
                    

if __name__ == "__main__":
    menu()
