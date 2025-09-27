import random


class Entrenador:
    def __init__(self, nombre: str):
        self.nombre = nombre

class Pokemon:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.max_ataque = random.randint(20, 100)
        self.vida_max = random.randint(150, 400)
        self.vida_actual = self.vida_max

    def recuperar(self):
        self.vida_actual = self.vida_max



entrenadores = {1: None, 2: None}
pokemons = {1: None, 2: None}
ganadas = 0
perdidas = 0



def crearEntrenadorPokemon(num: int):
    """Crea entrenador y pokemon para el número 1 o 2."""
    nombre_entrenador = input(f"Ingrese nombre del entrenador {num}: ").strip()
    nombre_pokemon = input(f"Ingrese nombre del pokemon {num}: ").strip()

    entrenadores[num] = Entrenador(nombre_entrenador)
    pokemons[num] = Pokemon(nombre_pokemon)

    if num == 2:
        print(f"\n Rival creado: {entrenadores[2].nombre} con {pokemons[2].nombre}")
        print(f"  Ataque máximo: {pokemons[2].max_ataque}")
        print(f"  Vida máxima:   {pokemons[2].vida_max}\n")

def valorDeAtaque(num: int) -> int:
    """Devuelve un entero aleatorio entre 0 y el ataque máximo del pokemon num (1 o 2)."""
    if pokemons[num] is None:
        return 0
    return random.randint(0, pokemons[num].max_ataque)

def defender(num: int, ataque: int) -> int:
    """
    El pokemon 'num' recibe 'ataque'.
    Se tira un dado 1-6; si sale 6 el ataque se anula.
    Retorna la nueva vida actual del pokemon defensor.
    """
    dado = random.randint(1, 6)
    if dado == 6:
        ataque = 0
        print(f"    -> Defensa perfecta (dado = 6). El ataque queda en 0.")
    else:
        print(f"    -> Dado = {dado}. El ataque aplicado es {ataque}.")

    pokemons[num].vida_actual -= ataque
    if pokemons[num].vida_actual < 0:
        pokemons[num].vida_actual = 0
    return pokemons[num].vida_actual

def recuperar():
    """Recupera la vida del pokemon del entrenador 1 al iniciar cada pelea."""
    if pokemons[1] is not None:
        pokemons[1].recuperar()



def main():
    global ganadas, perdidas

    print("===  BATALLA POKEMON ===")
    crearEntrenadorPokemon(1)  

    while True:
        opcion = input("\n¿Desea Pelear (P) o Finalizar (F)? ").strip().upper()
        if opcion == "F":
            
            print("\n=== RESULTADOS FINALES ===")
            print(f"Entrenador: {entrenadores[1].nombre}")
            print(f"Pokemon: {pokemons[1].nombre}")
            print(f"Ataque máximo: {pokemons[1].max_ataque}")
            print(f"Vida máxima: {pokemons[1].vida_max}")
            print(f"Encuentros ganados: {ganadas}")
            print(f"Encuentros perdidos: {perdidas}")
            break


        elif opcion == "P":
            recuperar()               
            crearEntrenadorPokemon(2) 

            
            while pokemons[1].vida_actual > 0 and pokemons[2].vida_actual > 0:
                
                ataque = valorDeAtaque(1)
                print(f"\n{pokemons[1].nombre} (jugador) ataca con potencial {ataque}.")
                vida_rival = defender(2, ataque)
                print(f"    → {pokemons[2].nombre} queda con {vida_rival} de vida.")

                if vida_rival <= 0:
                    print(f"\n ¡{entrenadores[1].nombre} y {pokemons[1].nombre} GANAN la pelea!")
                    ganadas += 1
                    break

                
                ataque = valorDeAtaque(2)
                print(f"\n{pokemons[2].nombre} (rival) ataca con potencial {ataque}.")
                vida_jugador = defender(1, ataque)
                print(f"    → {pokemons[1].nombre} queda con {vida_jugador} de vida.")

                if vida_jugador <= 0:
                    print(f"\n {entrenadores[2].nombre} y {pokemons[2].nombre} GANAN la pelea...")
                    perdidas += 1
                    break

        else:
            print("Opción no válida. Introduce 'P' o 'F'.")

if __name__ == "__main__":
    main()