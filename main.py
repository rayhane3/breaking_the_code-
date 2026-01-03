#!/usr/bin/env python3


import string
from collections import Counter



def nettoyer_texte(texte):
    
    return ''.join(c.upper() for c in texte if c.isalpha() or c == ' ')

def calculer_frequences(texte):
    texte = texte.replace(' ', '')
    if not texte:
        return {}
    
    compteur = Counter(texte)
    total = sum(compteur.values())
    return {lettre: count/total for lettre, count in compteur.items()}

def calculer_ic(texte):
    texte = texte.replace(' ', '')
    n = len(texte)
    if n < 2:
        return 0
    
    compteur = Counter(texte)
    somme = sum(f * (f - 1) for f in compteur.values())
    return somme / (n * (n - 1))



def dechiffrer_cesar(texte, decalage):
    alphabet = string.ascii_uppercase
    resultat = []
    
    for char in texte:
        if char in alphabet:
            idx = alphabet.index(char)
            nouvelle_idx = (idx - decalage) % 26
            resultat.append(alphabet[nouvelle_idx])
        else:
            resultat.append(char)
    
    return ''.join(resultat)

def attaquer_cesar(texte_chiffre):
    print("\n🔍 ATTAQUE CÉSAR - Force brute")
    print("-" * 50)
    
    resultats = []
    for decalage in range(26):
        texte_clair = dechiffrer_cesar(texte_chiffre, decalage)
        score = evaluer_texte(texte_clair)
        
        resultats.append({
            'algo': 'César',
            'cle': decalage,
            'texte': texte_clair,
            'score': score
        })
        
     
        if score > 40:
            print(f"Décalage {decalage:2d}: {texte_clair[:30]}... (score: {score})")
    
    return resultats



def analyser_substitution(texte_chiffre):
    
    print("\n🔍 ATTAQUE SUBSTITUTION - Analyse fréquentielle")
    print("-" * 50)
    
    # Fréquences françaises
    freq_fr = ['E', 'A', 'I', 'S', 'N', 'R', 'T', 'O', 'L', 'U',
               'D', 'C', 'M', 'P', 'G', 'B', 'V', 'H', 'F', 'Q',
               'Y', 'X', 'J', 'K', 'W', 'Z']
    
    # Fréquences du texte
    freq_texte = calculer_frequences(texte_chiffre)
    lettres_texte = [lettre for lettre, _ in sorted(freq_texte.items(), 
                                                   key=lambda x: x[1], reverse=True)]
    
    # Créer mapping
    mapping = {}
    for i in range(min(len(lettres_texte), len(freq_fr))):
        mapping[lettres_texte[i]] = freq_fr[i]
    
    # Appliquer
    texte_clair = ''
    for char in texte_chiffre:
        if char in mapping:
            texte_clair += mapping[char]
        else:
            texte_clair += char
    
    score = evaluer_texte(texte_clair)
    
    print(f"Mapping: {mapping}")
    print(f"Texte: {texte_clair[:50]}...")
    print(f"Score: {score}")
    
    return [{
        'algo': 'Substitution',
        'cle': str(mapping),
        'texte': texte_clair,
        'score': score
    }]



def attaquer_vigenere(texte_chiffre):
 
    print("\n🔍 ATTAQUE VIGENÈRE - Clés courantes")
    print("-" * 50)
    
    cles_courantes = ['SECRET', 'KEY', 'PASSWORD', 'CRYPTO', 'CODE']
    resultats = []
    
    for cle in cles_courantes:
        texte_clair = dechiffrer_vigenere(texte_chiffre, cle)
        score = evaluer_texte(texte_clair)
        
        resultats.append({
            'algo': 'Vigenère',
            'cle': cle,
            'texte': texte_clair,
            'score': score
        })
        
        if score > 30:
            print(f"Clé '{cle}': {texte_clair[:30]}... (score: {score})")
    
    return resultats

def dechiffrer_vigenere(texte, cle):
    alphabet = string.ascii_uppercase
    resultat = []
    cle = cle.upper()
    idx_cle = 0
    
    for char in texte:
        if char in alphabet:
            idx_char = alphabet.index(char)
            idx_c = alphabet.index(cle[idx_cle % len(cle)])
            nouvelle_idx = (idx_char - idx_c) % 26
            resultat.append(alphabet[nouvelle_idx])
            idx_cle += 1
        else:
            resultat.append(char)
    
    return ''.join(resultat)



def evaluer_texte(texte):
    
    mots = texte.split()
    if not mots:
        return 0
    
    # Mots français courants
    mots_fr = {'LE', 'LA', 'DE', 'ET', 'UN', 'EST', 'QUE', 'POUR', 
               'AVEC', 'DANS', 'IL', 'ELLE', 'CE', 'NE', 'LES', 'DES'}
    
    score = 0
    mots_valides = 0
    
    for mot in mots:
        if mot in mots_fr:
            score += 20
            mots_valides += 1
    
    
    if mots_valides >= 2:
        score += 30
    

    if len(mots) > 1:
        long_moy = sum(len(m) for m in mots) / len(mots)
        if 3 <= long_moy <= 8:
            score += 20
    
    return min(score, 100)



def analyser_cryptographique(texte_chiffre):
    
    print("="*70)
    print("🔐 ANALYSE CRYPTOGRAPHIQUE COMPLÈTE")
    print("="*70)
    
    texte = nettoyer_texte(texte_chiffre)
    print(f"\n📨 Message: {texte_chiffre}")
    print(f"📝 Nettoyé: {texte}")
    
    if len(texte) < 5:
        print("❌ Texte trop court pour analyse")
        return
    
    # Analyse statistique
    ic = calculer_ic(texte)
    print(f"\n📊 Analyse statistique:")
    print(f"   • Longueur: {len(texte)} caractères")
    print(f"   • Index de Coïncidence: {ic:.4f}")
    
    # Détection type
    if ic > 0.06:
        print(f"   • Type probable: Mono-alphabétique (César/Substitution)")
        type_algo = "mono"
    else:
        print(f"   • Type probable: Polyalphabétique (Vigenère)")
        type_algo = "poly"
    
    # Lancement des attaques
    tous_resultats = []
    
    print(f"\n⚙️  Lancement des attaques...")
    
    # 1. César (toujours)
    resultats_cesar = attaquer_cesar(texte)
    tous_resultats.extend(resultats_cesar)
    
    # 2. Substitution (si IC élevé)
    if ic > 0.05:
        resultats_sub = analyser_substitution(texte)
        tous_resultats.extend(resultats_sub)
    
    # 3. Vigenère (si IC bas ou pour tester)
    if ic < 0.055 or type_algo == "poly":
        resultats_vig = attaquer_vigenere(texte)
        tous_resultats.extend(resultats_vig)
    
    # Sélection du meilleur
    if tous_resultats:
        meilleur = max(tous_resultats, key=lambda x: x['score'])
        
        print("\n" + "="*70)
        print("🏆 MEILLEUR RÉSULTAT")
        print("="*70)
        print(f"Algorithme: {meilleur['algo']}")
        print(f"Clé: {meilleur['cle']}")
        print(f"Score: {meilleur['score']}/100")
        print(f"\n📝 Texte déchiffré:")
        print(f"{meilleur['texte']}")
        
        return meilleur
    
    print("\n❌ Aucun résultat satisfaisant trouvé")
    return None


def main():
    print("="*70)
    print("PARTIE 1 : CRYPTANALYSE INTELLIGENTE")
    print("="*70)
    
    exemples = {
        '1': ("KHOOR ZRUOG", "César décalage 3"),
        '2': ("QEB NRFZH YOLTK CLU GRJMP", "César décalage 3"),
        '3': ("GSRH RH Z GVIVG TLLW", "Atbash (inversion)"),
        '4': ("LXFOPV EF RNHR", "César décalage 1")
    }
    
    while True:
        print("\n" + "="*50)
        print("MENU")
        print("="*50)
        print("1. 🔍 Analyser un message")
        print("2. 🧪 Exemple: Hello World (César 3)")
        print("3. 🧪 Exemple: The Quick Brown (César 3)")
        print("4. 🧪 Exemple: This Is A Test (Atbash)")
        print("5. 🧪 Exemple: Attack At Dawn (César 1)")
        print("6. 🚪 Quitter")
        print("="*50)
        
        choix = input("\n👉 Choix (1-6): ").strip()
        
        if choix == "1":
            message = input("\nEntrez le message chiffré: ").strip()
            if message:
                resultat = analyser_cryptographique(message)
                if resultat:
                    print(f"\n✅ Analyse terminée avec succès!")
            else:
                print("❌ Message vide!")
        
        elif choix == "2":
            print("\n🧪 Exemple: 'KHOOR ZRUOG' = 'HELLO WORLD' (César 3)")
            analyser_cryptographique("KHOOR ZRUOG")
        
        elif choix == "3":
            print("\n🧪 Exemple: 'QEB NRFZH YOLTK' = 'THE QUICK BROWN' (César 3)")
            analyser_cryptographique("QEB NRFZH YOLTK")
        
        elif choix == "4":
            print("\n🧪 Exemple: 'GSRH RH Z GVIVG' = 'THIS IS A TEST' (Atbash)")
            # Atbash simple
            message = "GSRH RH Z GVIVG"
            texte_clair = ""
            for c in message:
                if 'A' <= c <= 'Z':
                    texte_clair += chr(155 - ord(c))  # A(65) ↔ Z(90)
                else:
                    texte_clair += c
            print(f"Résultat: {texte_clair}")
        
        elif choix == "5":
            print("\n🧪 Exemple: 'LXFOPV EF RNHR' = 'ATTACK AT DAWN' (César 1)")
            analyser_cryptographique("LXFOPV EF RNHR")
        
        elif choix == "6":
            print("\n👋 Au revoir !")
            break
        
        else:
            print("❌ Choix invalide !")
        
        input("\n⏎ Appuyez sur Entrée pour continuer...")


if __name__ == "__main__":
    main()