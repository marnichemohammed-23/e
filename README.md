# TawjihDZ

Application mobile Flutter pour accompagner les étudiants algériens dans les
procédures d'études à l'étranger (authentification, parcours, bourses, budget,
agences, signalement anti-fraude, mode sécurité).

## Équipe

- MARNICHE Mouhammed
- AMROUCI Khaled Yacine
- MESIOUGHI Achref Nassim
- MENDJEL Majdi Iyade
- Encadreur : mdm. HAMISSI Sabra

## Stack

- Flutter (Dart) Android/iOS
- Architecture MVVM + Provider
- Firebase (Auth, Firestore, Storage, Messaging)
- Flutter Local Notifications

## Structure

```text
lib/
├── main.dart
├── firebase_options.dart
├── models/
├── views/
├── viewmodels/
├── services/
├── utils/
└── widgets/
```

## Installation

1. Installer Flutter stable + Android Studio/Xcode.
2. Cloner le projet puis exécuter:

```bash
flutter pub get
```

3. Configurer Firebase:
   - Remplacer les placeholders de `lib/firebase_options.dart`
   - Ajouter les fichiers `google-services.json` (Android) et
     `GoogleService-Info.plist` (iOS)
4. Lancer l'application:

```bash
flutter run
```

## Build Release

```bash
flutter build apk --release
flutter build appbundle --release
```

## Règles Firestore

Le fichier `firestore.rules` est fourni comme base. Adapter selon vos rôles
admin/autorités avant mise en production.

## Notes

- Si Firebase n'est pas encore configuré, l'app démarre en mode local/mock.
- Les modules avancés (maps heatmap, export complet PDF/Excel) sont prévus et
  prêts à connecter au backend réel.
