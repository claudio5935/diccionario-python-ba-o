objetos_cotidianos_de_que_estan_hechos = {
    "papel":"esta hecho de madera que se mezcla con agua y químicos " ,
    "jabon":"esta hecho de lejia, aceites vegetales o animales, hidróxido de sodio para jabón en barra e hidróxido de potasio para jabón líquido",  
    "esponja":"suelen estar hechas de materiales sintéticos como la espuma de poliuretano y plástico",
    "cepillos para peinar":" están hechos de una combinación de materiales para el mango como madera, plástico, metal y para las cerdas se usan cerdas naturales como pelo de jabalí o crin de caballo, o sintéticas como nylon y alambre de acero inoxidable"
}
word = input("escribe un objeto de el baño (sin tilde y todo minuscula): ")

if word in objetos_cotidianos_de_que_estan_hechos.keys():
    print("los materiales de" ,word, "son: " ,objetos_cotidianos_de_que_estan_hechos[word])
else:
    print("ese objeto no esta en la lista")
