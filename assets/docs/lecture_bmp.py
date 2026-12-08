def calculer_valeur_4_octets(donnees):
    b0 = donnees[0]
    b1 = donnees[1]
    b2 = donnees[2]
    b3 = donnees[3]
    return b0 + (256 * b1) + (256**2 * b2) + (256**3 * b3) 




# Fonction ajoutée après coup car j'ai remarqué que les bits par pixel sont sur 2 octets
def calculer_valeur_2_octets(donnees):
    b0 = donnees[0]
    b1 = donnees[1]
    return b0 + (256 * b1)


import numpy as np
import matplotlib.pyplot as plt


# --- PARTIE 1 : Lecture des infos de base 




nom_fichier = "lac.bmp"




# Ouverture du fichier en mode binaire ("rb") comme demander
with open(nom_fichier, "rb") as f: 
    print("1. Lecture de l'entête du fichier BMP :")
    
    # Magic Number (BM) - Offset 0
    f.seek(0) 
    magic = f.read(2) 
    print(f"Magic number : {magic.decode('ascii')}")
    
    # Taille du fichier - Offset 2
    f.seek(2) 
    data_taille = f.read(4) 
    taille = calculer_valeur_4_octets(data_taille)
    print(f"Taille du fichier : {taille} octets")




    # --- étape 2 : 
    
    # Début des pixels (Offset de l'image) - Offset 10
    f.seek(10) 
    data_pixels = f.read(4)
    debut_pixels = calculer_valeur_4_octets(data_pixels)
    print(f"Les pixels commencent à la position : {debut_pixels}")
    
    # Largeur de l'image - Offset 18
    f.seek(18)
    data_largeur = f.read(4)
    largeur = calculer_valeur_4_octets(data_largeur)
    print(f"Largeur : {largeur} pixels")




    # Hauteur de l'image - Offset 22
    f.seek(22)
    data_hauteur = f.read(4)
    hauteur = calculer_valeur_4_octets(data_hauteur)
    print(f"Hauteur : {hauteur} pixels")




    # Nombre de bits par pixel - Offset 28 
    f.seek(28)
    data_bpp = f.read(2)
    bpp = calculer_valeur_2_octets(data_bpp)
    print(f"Bits par pixel : {bpp}")




    # Étape 3 du TP     
    print("\n2. Lecture du premier pixel en bas à gauche :")
    
    # On va à l'adresse de début calculée juste au-dessus
    f.seek(debut_pixels) 
    
    # Un pixel = 3 octets (car on est en 24 bits)
    pixel = f.read(3) 
    
    # J'ai fait attention de pas faire RGB mais BVR a la place !
    bleu = pixel[0]
    vert = pixel[1]
    rouge = pixel[2]
    
    print(f"Rouge {rouge} Vert {vert} Bleu {bleu}")
    
    # j'ai du l'installer dans les packet




    import numpy as np 


    
    # --- ÉTAPE 3 : Le padding et la deuxième ligne ---
    print("\n3. Lecture du premier pixel de la deuxième ligne :")
    
    # Calcul du padding 
    taille_octets = largeur * 3
    reste = taille_octets % 4
    
    if reste == 0:
        padding = 0
    else:
        padding = 4 - reste
        
    # Le prof appelle la ligne complète "taille_ligne"
    taille_ligne = largeur * 3 + padding
    
    # L'offset de la ligne 2, c'est le début des pixels + la taille d'une ligne complète
    offset_ligne2 = debut_pixels + taille_ligne
    
    f.seek(offset_ligne2)
    pixel2 = f.read(3)
    print(f"Rouge {pixel2[2]} Vert {pixel2[1]} Bleu {pixel2[0]} (Padding de l'image : {padding})")




    # --- ÉTAPE 4 : Chargement dans un tableau Numpy 
    print("\n4. Création de l'image en mémoire ...")


    # Création du tableau vide
    img = np.zeros((hauteur, largeur, 3), dtype=np.uint8)
    
    # On retourne au tout début des pixels
    f.seek(debut_pixels)


    # Boucle de lecture 
    for ligne in range(hauteur):
        # Lire une ligne brute du BMP complète (pixels + padding inclus)
        data = f.read(taille_ligne)
        
        # Remplir la ligne du tableau
        for x in range(largeur):
            bleu = data[3*x + 0]
            vert = data[3*x + 1]
            rouge = data[3*x + 2]
            
            # On range dans l'ordre RGB pour Numpy
            img[ligne, x, 0] = rouge
            img[ligne, x, 1] = vert
            img[ligne, x, 2] = bleu
            
    print("Tableau Numpy rempli avec succès !")
    
    # --- ÉTAPE 5 : Affichage de l'image ---
    
    print("\n5. Affichage de l'image à l'écran...")
    
    plt.imshow(img)
    plt.axis('off')  # enlève les axes avec les numéros autour de l'image
    plt.show()       # Ouvre la fenêtre pour voir le résultat
    
    # --- ÉTAPE 6 : Affichage de l'image du bon coter 
    
    print("\n5. Correction et affichage de l'image...")
    
    # On retourne le tableau de haut en bas avec Numpy
    img_correcte = np.flipud(img)
    
    plt.imshow(img_correcte)
    plt.axis('off')  # enlève les axes [cite: 84]
    plt.show()       # Ouvre la fenêtre pour voir le résultat
    
    # --- BONUS 2 : Effet "Miroir" (Symétrie verticale) ---
    print("\n7. Création de l'effet miroir...")


    # Tout comme np.flipud() retourne de haut en bas (Up-Down),
    # np.fliplr() retourne de gauche à droite (Left-Right) !
    img_miroir = np.fliplr(img_correcte)


    # Affichage de l'image inversée
    plt.imshow(img_miroir)
    plt.title("Bonus 2 : Effet Miroir")
    plt.axis('off')
    plt.show()
    # --- BONUS 1 : Niveaux de gris 
    print("\n6. Application du filtre niveau de gris (moyenne)...")


    # On copie l'image pour ne pas modifier l'originale
    img_gris = np.copy(img_correcte)
    
    # On extrait les couleurs et on les convertit en décimales (float) pour le calcul
    R = img_correcte[:,:,0].astype(float)
    V = img_correcte[:,:,1].astype(float)
    B = img_correcte[:,:,2].astype(float)
    
    # Calcul de la moyenne très simple : (R + V + B) / 3
    gris = (R + V + B) / 3
    
    # On met cette valeur moyenne partout pour faire du gris
    img_gris[:,:,0] = gris
    img_gris[:,:,1] = gris
    img_gris[:,:,2] = gris


    # Affichage de l'image en noir et blanc
    plt.imshow(img_gris)
    plt.title("Bonus 1 : Niveaux de gris ")
    plt.axis('off')
    plt.show()


    # --- BONUS 4 : Flou
    print("\n8. Application du flou par blocs (Méthode 2 boucles du prof)...")


    def flou_blocs(img, hauteur, largeur, N):
        img_flou = np.zeros((hauteur, largeur, 3), dtype=np.uint8)


        # Seulement 2 boucles pour parcourir les "coins en haut à gauche" de chaque bloc
        for by in range(0, hauteur, N):
            for bx in range(0, largeur, N):


                # 1. On extrait le bloc d'un seul coup grâce au slicing NumPy
                # Python gère automatiquement si by+N déborde de l'image
                bloc = img[by:by+N, bx:bx+N]


                # 2. On calcule la moyenne des couleurs pour ce bloc
                # axis=(0, 1) permet de faire la moyenne sur la hauteur et la largeur du bloc
                mR = int(np.mean(bloc[:, :, 0]))
                mV = int(np.mean(bloc[:, :, 1]))
                mB = int(np.mean(bloc[:, :, 2]))


                # 3. On remplit le bloc de la nouvelle image avec ces moyennes
                img_flou[by:by+N, bx:bx+N, 0] = mR
                img_flou[by:by+N, bx:bx+N, 1] = mV
                img_flou[by:by+N, bx:bx+N, 2] = mB


        return img_flou


    # On appelle la fonction avec des blocs 
    taille_bloc = 7
    img_mosaique = flou_blocs(img_correcte, hauteur, largeur, taille_bloc)


    # Affichage de l'image
    plt.imshow(img_mosaique)
    plt.title(f"Bonus 4 : Flou ")
    plt.axis('off')
    plt.show()