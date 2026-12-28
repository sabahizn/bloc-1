article = input("donner le nom de l'article : ")
prix = float(input( "saisie le prix : "))
Quantite = int(input("entrer le nombre de fois : "))
remise = float(input("remise en % : "))
total = prix * Quantite
montant_remise = total * remise / 100 
a_payer = total - montant_remise
print ("article :", article)
print ("total :" , round(total, 2), "DH")
print ("remise :" , round(montant_remise , 2), "DH")
print (" a_payer :" , round(a_payer, 2), "DH")
