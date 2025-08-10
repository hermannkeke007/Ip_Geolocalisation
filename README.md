# Géolocalisateur IP

Ce projet contient deux outils de géolocalisation d'adresses IP :

1.  `gui_ip_geolocation_tool.py`: Une application de bureau avec une interface graphique avancée construite avec Tkinter. Elle interroge plusieurs API pour obtenir des informations de géolocalisation détaillées et les consolide pour une meilleure précision.

2.  `ip_geolocation.py`: Un script en ligne de commande simple qui fournit des informations de géolocalisation pour une adresse IP donnée en utilisant diverses API.

## Fonctionnalités

- Interroge plusieurs API pour des données complètes.
- L'outil GUI dispose d'une triangulation pour une précision accrue.
- Affiche le pays, la région, la ville, le FAI, la latitude, la longitude, et plus encore.
- L'outil GUI intègre des liens vers Google Maps, OpenStreetMap et d'autres services.

## Utilisation

### Outil avec Interface Graphique

Pour lancer l'application de bureau :

```bash
python gui_ip_geolocation_tool.py
```

### Script en Ligne de Commande

Pour utiliser le script en ligne de commande :

```bash
python ip_geolocation.py
```
