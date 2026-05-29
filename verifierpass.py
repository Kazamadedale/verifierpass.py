#!/usr/bin/env python3
import re
import sys

def check_password_strength(password):
    score = 0
    feedback = []

    # 1. Longueur
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("- Le mot de passe est trop court (minimum 8 caractères, 12 recommandés).")

    # 2. Minuscules
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("- Ajoutez des lettres minuscules.")

    # 3. Majuscules
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("- Ajoutez des lettres majuscules.")

    # 4. Chiffres
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("- Ajoutez des chiffres.")

    # 5. Caractères spéciaux
    if re.search(r"[!@#$%^&*(),.?\":{}|<>_+\-]", password):
        score += 1
    else:
        feedback.append("- Ajoutez des caractères spéciaux (ex: !, @, #, $).")

    # Résultat
    print("\n--- Résultats de l'analyse ---")
    if score >= 6:
        print("Force : TRÈS FORT 💪")
    elif score >= 4:
        print("Force : MOYEN ⚠️")
    else:
        print("Force : FAIBLE ❌")

    if feedback:
        print("\nSuggestions pour améliorer la sécurité :")
        for tip in feedback:
            print(tip)

if __name__ == "__main__":
    print("=== Mini Password Strength Checker ===")
    user_password = input("Entrez un mot de passe à tester : ").strip()

    if not user_password:
        print("[-] Erreur : Le mot de passe ne peut pas être vide.")
        sys.exit(1)

    check_password_strength(user_password)