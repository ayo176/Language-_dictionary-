Igbo_dictionary = {
"eyes": "Anya",
"mouth": "Onu",
"leg": "Ukwu",
"head": "Isi",
"hand": "Aka",
"book": "Akwukwo",
"shoe": "Akpukpo ukwu",
"table": "Tebulu",
"pen": "Mkpisi odee",
"chair": "Oche",
"rice": "Osikapa",
"beans": "Agwa",
"fish": "Azu",
"meat": "Anu",
"vegetable": "Akwukwo nri",
"go": "Gaa",
"come": "Bia",
"sit": "Nodu ala",
"stand": "Guzo oto",
"bring": "Weta"
}

START THE APP
print("Welcome to COS 101 Translation App!")
while True:
choice = input("\nDo you want to translate a word? (yes/no): ").lower()

if choice == "no":
print("Okay thank you, have a nice day!")
break

if choice == "yes":
print("\nChoose language:")
print("1. Yoruba")
print("2. Edo")
print("3. Hausa")
print("4. Igala")
print("5. Igbo")

lang_choice = input("Enter number (1-5): ")

if lang_choice in all_languages:
selected_lang = all_languages[lang_choice]
print(f"\nYou choose {selected_lang['name']}")

word = input("Please enter word: ").lower()

# Check if word is inside
if word in selected_lang["dict"]:
    print(f"Translation: {selected_lang['dict'][word]}")
else:
    print(f"Sorry, we don't have '{word}' in {selected_lang['name']} dictionary.")
    print("Do you wish to translate another word?")
    # Loop go continue automatically
else:
print("please choose from 1 to 5 only!")
else:
print("Please type yes or no only.")


